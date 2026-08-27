#!/usr/bin/env python3
"""Deterministically validate the Linear ticket execution contract.

This checker is dependency-free. It verifies headings and machine-readable
execution fields; it does not replace product, architecture, or security review.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from dataclasses import asdict, dataclass
from pathlib import Path

REQUIRED_HEADINGS = (
    "## 1. Focused outcome",
    "## 3. Verified current-state evidence",
    "## 5. SDD contract — specification-driven development",
    "## 6. TDD contract — test-driven development",
    "### 6.2 Red → green → refactor sequence",
    "### 6.4 Exact verification commands",
    "## 8. Acceptance scenarios",
    "## 9. Dependencies and parallel safety",
    "## 11. Definition of done",
    "## 12. Required completion report",
    "## 13. Execution assignment",
    "## 14. Results-proven analysis",
)

REQUIRED_EXECUTION_KEYS = (
    "intensity",
    "harness",
    "harness_profile",
    "model",
    "model_class",
    "role",
    "compute_profile",
    "skills",
    "hooks",
    "memory",
    "catalog_ids",
    "context",
    "tui_local_memory",
    "context_budget",
    "exact_prompt",
    "stop_conditions",
    "authorized_external_writes",
    "user_communication",
    "evidence_actor",
    "verifier_harness",
    "verifier_model",
)

REQUIRED_HARNESS_PROFILES = (
    "grok-build",
    "claude-code",
    "codex",
    "cursor",
    "pi",
    "human",
)

KNOWN_HARNESSES = REQUIRED_HARNESS_PROFILES + ("none", "other")

PROCESS_HEADINGS = (
    "## 0. First-class rule",
    "### Context budget and addenda",
    "## 3. Orchestrator selection",
    "## 4. Three resource layers",
    "## 5. Harness-prep tickets",
    "## 6. Authoring development tickets",
    "### 6.1 Intensity bands",
    "## 7. Living backlog — replan protocol",
    "## 8. Close qualifications",
    "## 9. Overkill test",
    "## 10. Semantic pack validator",
)

AGENTS_TOKENS = (
    "ground truth",
    "shared knowledge graph",
    "TODO.md",
    "CLAUDE.md",
)

CLAUDE_TOKENS = (
    "ground truth",
    "shared knowledge graph",
    "AGENTS.md",
)

MAX_AGENTS_LINES = 80
MAX_CLAUDE_LINES = 40

FACTORY_TOKENS = (
    "orchestrator:",
    "downselect:",
    "issue_tracker:",
    "replanning:",
)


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


def _contains_yaml_key(block: str, key: str) -> bool:
    return bool(re.search(rf"(?m)^\s*{re.escape(key)}\s*:", block))


def _execution_block(text: str) -> str | None:
    match = re.search(
        r"(?ms)^execution:\n(?P<body>.*?)(?=^[a-zA-Z0-9_]+:|\Z)",
        text,
    )
    if not match:
        return None
    return match.group(0)


def _validate_headings(text: str) -> list[Issue]:
    issues: list[Issue] = []
    for heading in REQUIRED_HEADINGS:
        if heading not in text:
            issues.append(Issue("missing-heading", f"Missing required heading '{heading}'."))
    return issues


def _validate_execution(text: str) -> tuple[list[Issue], list[Issue]]:
    errors: list[Issue] = []
    warnings: list[Issue] = []
    block = _execution_block(text)
    if not block:
        return [Issue("missing-execution-block", "Ticket is missing a machine-readable `execution:` YAML block.")], []

    for key in REQUIRED_EXECUTION_KEYS:
        if not _contains_yaml_key(block, key):
            errors.append(Issue("missing-execution-key", f"execution block is missing '{key}'."))

    harness_match = re.search(r"(?m)^\s*harness:\s*(?P<value>.+)$", block)
    if harness_match:
        raw = harness_match.group("value").strip().strip("\"'")
        token = raw.split()[0].split("|")[0].strip() if raw else ""
        if token and token not in KNOWN_HARNESSES and "<" not in raw:
            errors.append(
                Issue(
                    "unknown-harness",
                    f"Unknown harness '{token}'. Use one of: {', '.join(KNOWN_HARNESSES)}.",
                )
            )

    if "exact_prompt:" in block and re.search(r"(?ms)exact_prompt:\s*\|\s*\n\s*$", block):
        errors.append(Issue("empty-exact-prompt", "execution.exact_prompt must contain the literal harness prompt."))

    if "grok-build" in block and "user_communication:" in block:
        if re.search(r"(?m)^\s*user_communication:\s*local-tui\b", block):
            warnings.append(
                Issue(
                    "grok-build-communication",
                    "Grok Build tickets should use user_communication: chat-preview, not local-tui.",
                )
            )
    return errors, warnings


def _validate_evidence_actor_table(text: str) -> list[Issue]:
    section = re.search(
        r"(?ms)^### 6\.4 Exact verification commands\n(?P<body>.*?)(?=^## |\Z)",
        text,
    )
    if not section:
        return []
    body = section.group("body").lower()
    if "evidence actor" not in body and "actor" not in body:
        return [
            Issue(
                "missing-evidence-actor-column",
                "§6.4 should name an evidence actor (agent, ci, or human) per check.",
            )
        ]
    return []


def validate(path: Path) -> ValidationResult:
    try:
        text = path.read_text(encoding="utf-8")
    except (OSError, UnicodeError) as exc:
        issue = Issue("read-error", str(exc))
        return ValidationResult(str(path), False, (issue,), ())

    errors: list[Issue] = []
    warnings: list[Issue] = []
    errors.extend(_validate_headings(text))
    exec_errors, exec_warnings = _validate_execution(text)
    errors.extend(exec_errors)
    warnings.extend(exec_warnings)
    errors.extend(_validate_evidence_actor_table(text))
    return ValidationResult(str(path), not errors, tuple(errors), tuple(warnings))


def validate_harness_profiles(path: Path) -> ValidationResult:
    try:
        text = path.read_text(encoding="utf-8")
    except (OSError, UnicodeError) as exc:
        issue = Issue("read-error", str(exc))
        return ValidationResult(str(path), False, (issue,), ())

    errors = []
    for profile_id in REQUIRED_HARNESS_PROFILES:
        heading = f"## Profile: `{profile_id}`"
        if heading not in text:
            errors.append(Issue("missing-harness-profile", f"HARNESS-PROFILES.md is missing {heading}."))
    for token in ("exact prompt skeleton", "Shared assignment rules", "Choosing a harness"):
        if token.lower() not in text.lower():
            errors.append(Issue("missing-harness-section", f"HARNESS-PROFILES.md is missing '{token}'."))
    return ValidationResult(str(path), not errors, tuple(errors), ())


def validate_process_doc(path: Path) -> ValidationResult:
    try:
        text = path.read_text(encoding="utf-8")
    except (OSError, UnicodeError) as exc:
        issue = Issue("read-error", str(exc))
        return ValidationResult(str(path), False, (issue,), ())

    errors = [
        Issue("missing-process-heading", f"Process doc is missing '{heading}'.")
        for heading in PROCESS_HEADINGS
        if heading not in text
    ]
    return ValidationResult(str(path), not errors, tuple(errors), ())


def validate_factory_record(path: Path) -> ValidationResult:
    try:
        text = path.read_text(encoding="utf-8")
    except (OSError, UnicodeError) as exc:
        issue = Issue("read-error", str(exc))
        return ValidationResult(str(path), False, (issue,), ())

    errors = [
        Issue("missing-factory-token", f"Factory record is missing '{token}'.")
        for token in FACTORY_TOKENS
        if token not in text
    ]
    return ValidationResult(str(path), not errors, tuple(errors), ())


def validate_overlay(path: Path, *, tokens: tuple[str, ...], max_lines: int, kind: str) -> ValidationResult:
    try:
        text = path.read_text(encoding="utf-8")
    except (OSError, UnicodeError) as exc:
        issue = Issue("read-error", str(exc))
        return ValidationResult(str(path), False, (issue,), ())

    errors: list[Issue] = []
    line_count = len(text.splitlines())
    if line_count > max_lines:
        errors.append(
            Issue(
                f"{kind}-too-long",
                f"{path.name} has {line_count} lines; keep overlays ≤ {max_lines} so they are not a second backlog.",
            )
        )
    lower = text.lower()
    for token in tokens:
        if token.lower() not in lower:
            errors.append(Issue(f"missing-{kind}-token", f"{path.name} is missing '{token}'."))
    return ValidationResult(str(path), not errors, tuple(errors), ())


def _print_human(result: ValidationResult) -> None:
    status = "PASS" if result.valid else "FAIL"
    print(f"{status}: {result.path}")
    for issue in result.errors:
        print(f"  ERROR [{issue.code}] {issue.message}")
    for issue in result.warnings:
        print(f"  WARN  [{issue.code}] {issue.message}")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("paths", nargs="*", type=Path, help="Ticket Markdown file(s) to validate")
    parser.add_argument("--json", action="store_true", help="emit machine-readable JSON")
    parser.add_argument(
        "--profiles",
        type=Path,
        default=None,
        help="Optional HARNESS-PROFILES.md path to validate alongside tickets",
    )
    parser.add_argument(
        "--process",
        type=Path,
        default=None,
        help="Optional TICKET-DEVELOPMENT-PROCESS.md path",
    )
    parser.add_argument(
        "--factory",
        type=Path,
        default=None,
        help="Optional FACTORY.example.md or FACTORY.md path",
    )
    parser.add_argument(
        "--agents",
        type=Path,
        default=None,
        help="Optional AGENTS.example.md path (must stay short)",
    )
    parser.add_argument(
        "--claude",
        type=Path,
        default=None,
        help="Optional CLAUDE.example.md path (must stay short)",
    )
    args = parser.parse_args(argv)

    results = [validate(path) for path in args.paths]
    if args.profiles:
        results.append(validate_harness_profiles(args.profiles))
    if args.process:
        results.append(validate_process_doc(args.process))
    if args.factory:
        results.append(validate_factory_record(args.factory))
    if args.agents:
        results.append(
            validate_overlay(args.agents, tokens=AGENTS_TOKENS, max_lines=MAX_AGENTS_LINES, kind="agents")
        )
    if args.claude:
        results.append(
            validate_overlay(args.claude, tokens=CLAUDE_TOKENS, max_lines=MAX_CLAUDE_LINES, kind="claude")
        )
    if not results:
        parser.error("provide ticket paths and/or --profiles/--process/--factory/--agents/--claude")

    if args.json:
        print(json.dumps([asdict(result) for result in results], indent=2))
    else:
        for result in results:
            _print_human(result)
    return 0 if all(result.valid for result in results) else 1


if __name__ == "__main__":
    sys.exit(main())
