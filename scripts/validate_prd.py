#!/usr/bin/env python3
"""Deterministically validate the structural PRD contract.

This checker is intentionally dependency-free. It verifies the contract that can be
established from Markdown structure; it does not replace product, architecture, or
security review.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from dataclasses import asdict, dataclass
from pathlib import Path


SECTION_IDS = (
    ("01", "01-vision"),
    ("02", "02-stakeholders"),
    ("03", "03-glossary"),
    ("04", "04-user-personas"),
    ("05", "05-functional-requirements"),
    ("06", "06-non-functional-requirements"),
    ("07", "07-ui-ux"),
    ("08", "08-system-architecture"),
    ("09", "09-data-model"),
    ("10", "10-integration-surface"),
    ("11", "11-operational-concerns"),
    ("12", "12-acceptance-scenarios"),
    ("13", "13-cost-envelope"),
    ("14", "14-out-of-scope"),
)

REQUIRED_DECLARATIONS = (
    "project_name",
    "prd_version",
    "status",
    "owner",
    "last_updated",
    "direction",
    "deployment_mode",
    "posture",
    "network_posture",
    "stack_signals",
    "language",
    "model_diversity",
    "generator",
    "verifier",
    "auditor",
    "intent_keywords",
)

REQUIRED_DIAGRAMS = ("architecture", "data-flow", "integration-surface")

FR_BLOCKS = (
    "description",
    "acceptance criteria",
    "performance budget",
    "cost budget",
    "security considerations",
    "eval criteria",
    "observability requirements",
)

SECTION_HEADING_RE = re.compile(r"(?m)^## §(?P<number>\d{2})[^\n]*$")


@dataclass(frozen=True)
class Issue:
    code: str
    message: str


@dataclass(frozen=True)
class ValidationResult:
    path: str
    valid: bool
    errors: tuple[Issue, ...]
    warnings: tuple[Issue, ...]


def _section_spans(text: str) -> dict[str, tuple[int, int, str]]:
    matches = list(SECTION_HEADING_RE.finditer(text))
    spans: dict[str, tuple[int, int, str]] = {}
    for index, match in enumerate(matches):
        end = matches[index + 1].start() if index + 1 < len(matches) else len(text)
        spans[match.group("number")] = (match.start(), end, match.group(0))
    return spans


def _contains_yaml_key(block: str, key: str) -> bool:
    return bool(re.search(rf"(?m)^\s*{re.escape(key)}\s*:", block))


def _validate_declarations(text: str, spans: dict[str, tuple[int, int, str]]) -> list[Issue]:
    issues: list[Issue] = []
    span = spans.get("00")
    if not span:
        return [Issue("missing-section-00", "Missing §00 machine-readable declarations.")]

    block = text[span[0] : span[1]]
    yaml_match = re.search(r"(?ms)```yaml\s*\n(?P<yaml>.*?)^```\s*$", block)
    if not yaml_match:
        return [Issue("missing-yaml-declarations", "§00 must contain a fenced yaml declaration block.")]

    yaml_block = yaml_match.group("yaml")
    for key in REQUIRED_DECLARATIONS:
        if not _contains_yaml_key(yaml_block, key):
            issues.append(Issue("missing-declaration", f"§00 is missing YAML key '{key}'."))
    return issues


def _validate_sections(text: str, spans: dict[str, tuple[int, int, str]]) -> list[Issue]:
    issues: list[Issue] = []
    positions: list[int] = []
    heading_counts: dict[str, int] = {}
    for heading in SECTION_HEADING_RE.finditer(text):
        number = heading.group("number")
        heading_counts[number] = heading_counts.get(number, 0) + 1

    for number, section_id in SECTION_IDS:
        if heading_counts.get(number, 0) > 1:
            issues.append(Issue("duplicate-section", f"§{number} appears more than once."))
        span = spans.get(number)
        if not span:
            issues.append(Issue("missing-section", f"Missing §{number} ({section_id})."))
            continue
        positions.append(span[0])
        if f"`{section_id}`" not in span[2]:
            issues.append(
                Issue(
                    "missing-section-id",
                    f"§{number} heading must retain audit section id `{section_id}`.",
                )
            )

    if positions != sorted(positions):
        issues.append(Issue("section-order", "Sections §01–§14 are not in canonical order."))
    return issues


def _validate_diagrams(text: str) -> list[Issue]:
    issues: list[Issue] = []
    render_re = re.compile(r"(?m)^```(?:mermaid|plantuml)\s*$|^!\[[^\]]*\]\([^\)]+\)")

    for diagram_id in REQUIRED_DIAGRAMS:
        subsection = re.search(
            rf"(?ms)^### [^\n]*`{re.escape(diagram_id)}`[^\n]*\n"
            rf"(?P<body>.*?)(?=^### |^## |\Z)",
            text,
        )
        if not subsection:
            issues.append(
                Issue("missing-diagram-subsection", f"Missing required diagram subsection `{diagram_id}`.")
            )
            continue
        if not render_re.search(subsection.group("body")):
            issues.append(
                Issue(
                    "missing-diagram-render",
                    f"Diagram `{diagram_id}` needs Mermaid, PlantUML, or an image link.",
                )
            )
    return issues


def _validate_functional_requirements(
    text: str, spans: dict[str, tuple[int, int, str]]
) -> list[Issue]:
    issues: list[Issue] = []
    span = spans.get("05")
    if not span:
        return issues

    section = text[span[0] : span[1]]
    matches = list(re.finditer(r"(?m)^### (FR-\d{3}) — (?P<title>[^\n]+)$", section))
    substantive = [match for match in matches if "<next fr>" not in match.group("title").lower()]
    if not substantive:
        return [Issue("missing-functional-requirement", "§05 needs at least one FR-### block.")]

    for index, match in enumerate(matches):
        if "<next fr>" in match.group("title").lower():
            continue
        end = matches[index + 1].start() if index + 1 < len(matches) else len(section)
        block = section[match.start() : end].lower()
        for label in FR_BLOCKS:
            if label not in block:
                issues.append(
                    Issue("incomplete-functional-requirement", f"{match.group(1)} is missing '{label}'.")
                )
    return issues


def _validate_acceptance(text: str, spans: dict[str, tuple[int, int, str]]) -> list[Issue]:
    span = spans.get("12")
    if not span:
        return []
    block = text[span[0] : span[1]]
    if not re.search(r"(?m)^```gherkin\s*$", block):
        return [Issue("missing-gherkin", "§12 needs at least one fenced Gherkin feature.")]
    return []


def _strict_placeholder_issues(text: str) -> list[Issue]:
    placeholder_re = re.compile(
        r"<[^>\n]+>|(?<![\w-])(?:unknown|tbd)(?![\w-])|(?<!\S)…(?!\S)",
        re.IGNORECASE,
    )
    matches = list(placeholder_re.finditer(text))
    if not matches:
        return []
    examples = ", ".join(repr(match.group(0)) for match in matches[:5])
    suffix = "" if len(matches) <= 5 else f" (+{len(matches) - 5} more)"
    return [
        Issue(
            "unresolved-placeholder",
            f"Strict mode found {len(matches)} unresolved placeholder(s): {examples}{suffix}.",
        )
    ]


PRODUCT_BRIEF_KEYS = ("path", "revision", "content_hash", "status", "owner", "go_no_go")


def _validate_product_brief(text: str, spans: dict[str, tuple[int, int, str]], *, strict: bool) -> tuple[list[Issue], list[Issue]]:
    """Pin check for the PRODUCT -> SOFTWARE boundary.

    Default mode: missing/partial brief reference is a warning (older PRDs).
    Strict/readiness mode: SOFTWARE must not proceed from a missing, mutable,
    or non-`go` Product Brief, so those become errors.
    """
    errors: list[Issue] = []
    warnings: list[Issue] = []
    span = spans.get("00")
    block = text[span[0] : span[1]] if span else ""
    brief = re.search(r"(?ms)^\s*product_brief:\s*\n(?P<body>(?:[ \t]+.*\n)*)", block)
    sink = errors if strict else warnings
    if not brief:
        sink.append(
            Issue(
                "missing-product-brief",
                "§00 should pin source.product_brief (path, revision, content_hash, status, owner, go_no_go).",
            )
        )
        return errors, warnings

    body = brief.group("body")
    for key in PRODUCT_BRIEF_KEYS:
        if not _contains_yaml_key(body, key):
            sink.append(Issue("incomplete-product-brief", f"product_brief is missing '{key}'."))

    if strict:
        for key in ("revision", "content_hash"):
            match = re.search(rf"(?m)^\s*{key}:\s*(?P<val>.+)$", body)
            value = match.group("val").strip().strip("\"'") if match else ""
            if not value or "<" in value or value.lower() in {"tbd", "unknown", "mutable", "n/a"}:
                errors.append(
                    Issue(
                        "mutable-product-brief",
                        f"Strict mode requires an immutable product_brief.{key}; found '{value or 'unset'}'.",
                    )
                )
        decision = re.search(r"(?m)^\s*go_no_go:\s*(?P<val>.+)$", body)
        raw_decision = decision.group("val").strip().strip("\"'") if decision else ""
        token = "" if ("|" in raw_decision or "<" in raw_decision) else raw_decision.split()[0].lower() if raw_decision else ""
        if token != "go":
            errors.append(
                Issue(
                    "product-brief-not-go",
                    f"Strict mode requires product_brief.go_no_go: go; found '{token or 'unset'}'. SOFTWARE must not proceed.",
                )
            )
        status = re.search(r"(?m)^\s*status:\s*(?P<val>.+)$", body)
        raw_status = status.group("val").strip().strip("\"'") if status else ""
        status_token = "" if ("|" in raw_status or "<" in raw_status) else raw_status.split()[0].lower() if raw_status else ""
        if token == "go" and status_token and status_token != "go":
            errors.append(
                Issue(
                    "contradictory-product-brief",
                    f"product_brief.status '{status_token}' contradicts go_no_go: go.",
                )
            )
    return errors, warnings


def validate(path: Path, *, strict: bool = False) -> ValidationResult:
    try:
        text = path.read_text(encoding="utf-8")
    except (OSError, UnicodeError) as exc:
        issue = Issue("read-error", str(exc))
        return ValidationResult(str(path), False, (issue,), ())

    spans = _section_spans(text)
    errors = []
    errors.extend(_validate_declarations(text, spans))
    errors.extend(_validate_sections(text, spans))
    errors.extend(_validate_diagrams(text))
    errors.extend(_validate_functional_requirements(text, spans))
    errors.extend(_validate_acceptance(text, spans))
    if strict:
        errors.extend(_strict_placeholder_issues(text))

    warnings: list[Issue] = []
    brief_errors, brief_warnings = _validate_product_brief(text, spans, strict=strict)
    errors.extend(brief_errors)
    warnings.extend(brief_warnings)
    if "## Appendix B — Linear ticket decomposition contract" not in text:
        warnings.append(
            Issue(
                "missing-linear-decomposition",
                "Appendix B Linear ticket decomposition is recommended before ticket generation.",
            )
        )
    if "## Appendix C — Executor and execution assignment" not in text:
        warnings.append(
            Issue(
                "missing-executor-assignment",
                "Appendix C executor/model/skill/prompt assignment is recommended before ticket generation.",
            )
        )
    if "## Appendix D — Orchestrator, harness prep, and living tickets" not in text:
        warnings.append(
            Issue(
                "missing-ticket-process",
                "Appendix D orchestrator/harness-prep/living-backlog process is recommended before factory start.",
            )
        )
    if "### 12.1 Requirement traceability" not in text:
        warnings.append(
            Issue(
                "missing-traceability",
                "A requirement-to-test/evidence traceability table is recommended.",
            )
        )

    return ValidationResult(str(path), not errors, tuple(errors), tuple(warnings))


def _print_human(result: ValidationResult) -> None:
    status = "PASS" if result.valid else "FAIL"
    print(f"{status}: {result.path}")
    for issue in result.errors:
        print(f"  ERROR [{issue.code}] {issue.message}")
    for issue in result.warnings:
        print(f"  WARN  [{issue.code}] {issue.message}")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("paths", nargs="+", type=Path, help="PRD Markdown file(s) to validate")
    parser.add_argument(
        "--strict",
        action="store_true",
        help="also fail unresolved <placeholders>, unknown/tbd values, and ellipses",
    )
    parser.add_argument("--json", action="store_true", help="emit machine-readable JSON")
    args = parser.parse_args(argv)

    results = [validate(path, strict=args.strict) for path in args.paths]
    if args.json:
        print(json.dumps([asdict(result) for result in results], indent=2))
    else:
        for result in results:
            _print_human(result)
    return 0 if all(result.valid for result in results) else 1


if __name__ == "__main__":
    sys.exit(main())
