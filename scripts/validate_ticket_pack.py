#!/usr/bin/env python3
"""Semantic validator for a ticket pack + factory downselect.

Structural ticket shape is validate_ticket.py. This checker is the first
semantic gate:

1. Factory harness-prep is accepted and every executable product ticket
   reaches a harness-prep ticket through blocked_by.
2. Every ticket catalog_id is in the factory downselect (and not blocked).
3. Write sets inside a wave are disjoint.
4. blocked_by graph is acyclic.

Dependency-free. Does not replace human review of vertical slicing.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from dataclasses import asdict, dataclass, field
from pathlib import Path

PRODUCT_TYPES = {"implementation", "discovery", "migration", "hardening"}
PREP_TYPES = {"harness-prep"}
PARENT_TYPES = {"parent"}
SKIP_NAMES = {"readme.md", "factory.md"}

YAML_FENCE_RE = re.compile(r"(?ms)^```ya?ml\s*\n(?P<body>.*?)^```\s*$")


@dataclass(frozen=True)
class Issue:
    code: str
    message: str


@dataclass
class Ticket:
    path: str
    temp_id: str
    ticket_type: str
    blocked_by: list[str] = field(default_factory=list)
    wave: str | None = None
    write_set: list[str] = field(default_factory=list)
    catalog_ids: list[str] = field(default_factory=list)
    prep_status: str | None = None


@dataclass
class Factory:
    path: str
    catalog_ids: list[str]
    blocked_ids: list[str]
    prep_tickets: list[str]
    prep_status: str


@dataclass
class PackResult:
    path: str
    valid: bool
    errors: list[Issue]
    warnings: list[Issue]
    ticket_count: int
    waves: dict[str, list[str]]


def _parse_yaml_fences(text: str) -> str:
    return "\n".join(match.group("body") for match in YAML_FENCE_RE.finditer(text))


def _scalar(block: str, key: str) -> str | None:
    match = re.search(rf"(?m)^\s*{re.escape(key)}:\s*(?P<val>.+?)\s*$", block)
    if not match:
        return None
    raw = match.group("val").strip().strip("\"'")
    if not raw or raw.startswith("|"):
        return None
    return raw.split("#", 1)[0].strip().strip("\"'")


def _list(block: str, key: str) -> list[str]:
    inline = re.search(rf"(?m)^\s*{re.escape(key)}:\s*\[(?P<body>[^\]]*)\]", block)
    if inline:
        items = []
        for part in inline.group("body").split(","):
            token = part.strip().strip("\"'")
            if token:
                items.append(token)
        return items
    multiline = re.search(
        rf"(?m)^\s*{re.escape(key)}:\s*\n(?P<body>(?:[ \t]+-[ \t]+.+\n)+)",
        block + ("\n" if not block.endswith("\n") else ""),
    )
    if not multiline:
        return []
    items = []
    for line in multiline.group("body").splitlines():
        match = re.match(r"\s*-\s+(?P<val>.+)", line)
        if not match:
            continue
        token = match.group("val").strip().strip("\"'")
        if token:
            items.append(token)
    return items


def _clean_ids(values: list[str]) -> list[str]:
    skip_prefixes = ("<", "n/a", "none")
    cleaned = []
    for value in values:
        token = value.strip()
        if not token:
            continue
        lower = token.lower()
        if any(lower.startswith(prefix) for prefix in skip_prefixes):
            continue
        cleaned.append(token)
    return cleaned


def _nested(block: str, key: str) -> str:
    match = re.search(
        rf"(?m)^[ \t]*{re.escape(key)}:\s*\n(?P<body>(?:[ \t]+.*\n)*)",
        block + ("\n" if not block.endswith("\n") else ""),
    )
    return match.group("body") if match else ""


def parse_ticket(path: Path) -> Ticket | None:
    text = path.read_text(encoding="utf-8")
    block = _parse_yaml_fences(text)
    if not block:
        return None
    temp_id = _scalar(block, "temp_id")
    ticket_type = _scalar(block, "ticket_type") or ""
    if ticket_type:
        ticket_type = ticket_type.split("|", 1)[0].strip()
    if not temp_id or "<" in temp_id:
        return None
    wave = _scalar(block, "wave")
    if wave:
        number = re.search(r"\d+", wave)
        wave = number.group(0) if number else wave
    prep_status = _scalar(block, "prep_status")
    if prep_status and ("|" in prep_status or "<" in prep_status):
        prep_status = None
    return Ticket(
        path=str(path),
        temp_id=temp_id,
        ticket_type=ticket_type,
        blocked_by=_clean_ids(_list(block, "blocked_by")),
        wave=wave,
        write_set=_clean_ids(_list(block, "expected_write_set")),
        catalog_ids=_clean_ids(_list(block, "catalog_ids")),
        prep_status=prep_status.lower() if prep_status else None,
    )


def parse_factory(path: Path) -> Factory:
    text = path.read_text(encoding="utf-8")
    block = _parse_yaml_fences(text)
    downselect = _nested(block, "downselect")
    prep = _nested(block, "prep")
    blocked_ids = []
    for match in re.finditer(r"(?m)^\s+id:\s*(?P<id>\S+)", downselect or block):
        token = match.group("id").strip().strip("\"'")
        if token.startswith("RES-"):
            blocked_ids.append(token)
    return Factory(
        path=str(path),
        catalog_ids=_clean_ids(_list(downselect or block, "catalog_ids")),
        blocked_ids=_clean_ids(blocked_ids),
        prep_tickets=_clean_ids(_list(prep or block, "tickets")),
        prep_status=(_scalar(prep, "status") or "").split("|", 1)[0].strip().lower(),
    )


def glob_prefix(pattern: str) -> str:
    cleaned = pattern.replace("\\", "/").rstrip("/")
    cleaned = re.sub(r"/\*\*$", "", cleaned)
    cleaned = re.sub(r"/\*$", "", cleaned)
    cleaned = cleaned.replace("**", "").replace("*", "")
    return cleaned.rstrip("/")


def write_sets_overlap(left: str, right: str) -> bool:
    a, b = glob_prefix(left), glob_prefix(right)
    if not a or not b:
        return False
    return a == b or a.startswith(b + "/") or b.startswith(a + "/")


def _load_tickets(pack_dir: Path) -> list[Ticket]:
    tickets: list[Ticket] = []
    for path in sorted(pack_dir.glob("*.md")):
        if path.name.lower() in SKIP_NAMES:
            continue
        ticket = parse_ticket(path)
        if ticket:
            tickets.append(ticket)
    return tickets


def _reaches_prep(ticket: Ticket, by_id: dict[str, Ticket], seen: set[str] | None = None) -> bool:
    seen = seen or set()
    if ticket.temp_id in seen:
        return False
    seen.add(ticket.temp_id)
    if ticket.ticket_type in PREP_TYPES or ticket.temp_id.startswith("HARNESS-"):
        return True
    for dep in ticket.blocked_by:
        child = by_id.get(dep)
        if child and _reaches_prep(child, by_id, seen):
            return True
        if dep.startswith("HARNESS-"):
            return True
    return False


def _cycles(by_id: dict[str, Ticket]) -> list[str]:
    visiting: set[str] = set()
    visited: set[str] = set()
    found: list[str] = []

    def dfs(node: str, stack: list[str]) -> None:
        if node in visited or node not in by_id:
            return
        if node in visiting:
            cycle = stack[stack.index(node) :] + [node]
            found.append(" -> ".join(cycle))
            return
        visiting.add(node)
        for dep in by_id[node].blocked_by:
            dfs(dep, stack + [dep])
        visiting.remove(node)
        visited.add(node)

    for temp_id in by_id:
        dfs(temp_id, [temp_id])
    return found


def validate_pack(pack_dir: Path, factory_path: Path) -> PackResult:
    errors: list[Issue] = []
    warnings: list[Issue] = []
    tickets = _load_tickets(pack_dir)
    if not tickets:
        errors.append(Issue("empty-pack", f"No ticket markdown found in {pack_dir}."))
        return PackResult(str(pack_dir), False, errors, warnings, 0, {})

    try:
        factory = parse_factory(factory_path)
    except (OSError, UnicodeError) as exc:
        errors.append(Issue("factory-read-error", str(exc)))
        return PackResult(str(pack_dir), False, errors, warnings, len(tickets), {})

    by_id = {ticket.temp_id: ticket for ticket in tickets}
    allowed = set(factory.catalog_ids)
    blocked = set(factory.blocked_ids)

    if factory.prep_status and factory.prep_status not in {"accepted", "complete", "green"}:
        if factory.prep_status in {"not-started", "in-progress", "failed", "draft"}:
            errors.append(
                Issue(
                    "prep-not-accepted",
                    f"Factory prep.status is '{factory.prep_status}'; product tickets are blocked until harness-prep is accepted.",
                )
            )

    if factory.prep_status in {"accepted", "complete", "green"}:
        for temp_id in factory.prep_tickets:
            ticket = by_id.get(temp_id)
            if ticket is None:
                continue
            status = (ticket.prep_status or "").lower()
            if status not in {"accepted", "complete", "green"}:
                errors.append(
                    Issue(
                        "prep-status-contradiction",
                        f"FACTORY prep.status is '{factory.prep_status}' but {temp_id} has prep_status={ticket.prep_status or 'unset'}.",
                    )
                )

    missing_prep = [temp_id for temp_id in factory.prep_tickets if temp_id not in by_id]
    for temp_id in missing_prep:
        errors.append(Issue("missing-prep-ticket", f"Factory lists {temp_id} but the pack has no matching file."))

    for ticket in tickets:
        if ticket.ticket_type in PREP_TYPES or ticket.temp_id.startswith("HARNESS-"):
            status = ticket.prep_status or factory.prep_status
            if factory.prep_status in {"accepted", "complete", "green"}:
                continue
            if status not in {"accepted", "complete", "green"}:
                warnings.append(
                    Issue(
                        "prep-ticket-unproven",
                        f"{ticket.temp_id} has prep_status={ticket.prep_status or 'unset'}.",
                    )
                )

    for ticket in tickets:
        if ticket.ticket_type in PARENT_TYPES:
            continue
        if ticket.ticket_type in PREP_TYPES or ticket.temp_id.startswith("HARNESS-"):
            continue
        if ticket.ticket_type in PRODUCT_TYPES or ticket.ticket_type == "":
            if not _reaches_prep(ticket, by_id):
                errors.append(
                    Issue(
                        "unblocked-by-prep",
                        f"{ticket.temp_id} is an executable product ticket that does not reach a HARNESS-* prep ticket via blocked_by.",
                    )
                )
        for catalog_id in ticket.catalog_ids:
            if catalog_id in blocked:
                errors.append(
                    Issue(
                        "blocked-catalog-id",
                        f"{ticket.temp_id} assigns blocked catalog id {catalog_id}.",
                    )
                )
            elif allowed and catalog_id not in allowed:
                errors.append(
                    Issue(
                        "catalog-id-not-downselected",
                        f"{ticket.temp_id} assigns {catalog_id} which is not in FACTORY.md downselect.catalog_ids.",
                    )
                )

    if not allowed:
        warnings.append(
            Issue(
                "empty-downselect",
                "Factory downselect.catalog_ids is empty; catalog assignment cannot be proven.",
            )
        )

    for cycle in _cycles(by_id):
        errors.append(Issue("dependency-cycle", f"blocked_by cycle: {cycle}"))

    waves: dict[str, list[str]] = {}
    for ticket in tickets:
        if ticket.wave is None:
            if ticket.ticket_type in PRODUCT_TYPES:
                warnings.append(Issue("missing-wave", f"{ticket.temp_id} has no tracker.wave; skipped in disjoint-write-set check."))
            continue
        waves.setdefault(ticket.wave, []).append(ticket.temp_id)

    for wave, ids in waves.items():
        product = [
            by_id[temp_id]
            for temp_id in ids
            if by_id[temp_id].ticket_type in PRODUCT_TYPES or by_id[temp_id].ticket_type == ""
        ]
        for index, left in enumerate(product):
            for right in product[index + 1 :]:
                for left_path in left.write_set:
                    for right_path in right.write_set:
                        if write_sets_overlap(left_path, right_path):
                            errors.append(
                                Issue(
                                    "wave-write-set-overlap",
                                    f"Wave {wave}: {left.temp_id} `{left_path}` overlaps {right.temp_id} `{right_path}`.",
                                )
                            )

    readme = pack_dir / "README.md"
    if not readme.exists():
        warnings.append(Issue("missing-pack-readme", "Pack README.md is missing (wave schedule / coverage)."))
    elif "wave" not in readme.read_text(encoding="utf-8").lower():
        warnings.append(Issue("missing-wave-schedule", "Pack README.md should publish a wave schedule."))

    return PackResult(str(pack_dir), not errors, errors, warnings, len(tickets), waves)


def _print_human(result: PackResult) -> None:
    status = "PASS" if result.valid else "FAIL"
    print(f"{status}: {result.path} ({result.ticket_count} tickets)")
    for issue in result.errors:
        print(f"  ERROR [{issue.code}] {issue.message}")
    for issue in result.warnings:
        print(f"  WARN  [{issue.code}] {issue.message}")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("pack", type=Path, help="Directory of ticket markdown files")
    parser.add_argument(
        "--factory",
        type=Path,
        required=True,
        help="FACTORY.md (or FACTORY.example.md) with downselect.catalog_ids and prep.status",
    )
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)
    result = validate_pack(args.pack, args.factory)
    if args.json:
        payload = asdict(result)
        payload["errors"] = [asdict(issue) for issue in result.errors]
        payload["warnings"] = [asdict(issue) for issue in result.warnings]
        print(json.dumps(payload, indent=2))
    else:
        _print_human(result)
    return 0 if result.valid else 1


if __name__ == "__main__":
    sys.exit(main())
