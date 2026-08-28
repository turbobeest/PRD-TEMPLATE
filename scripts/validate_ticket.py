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

LITE_HEADINGS = (
    "## 1. Focused outcome",
    "## 4. Scope boundary",
    "## 11. Definition of done",
    "## 13. Execution assignment",
)

STRICT_EXTRA_HEADINGS = (
    "## 10. Rollout, rollback, and operational proof",
)

REQUIRED_EXECUTION_KEYS = (
    "intensity",
    "executor",
    "executor_profile",
    "model",
    "capability_tier",
    "role",
    "compute_profile",
    "skills",
    "hooks",
    "memory",
    "catalog_ids",
    "context",
    "tui_local_memory",
    "context_budget",
    "required_capabilities",
    "retrieval_mode",
    "exact_prompt",
    "stop_conditions",
    "authorized_external_writes",
    "user_communication",
    "evidence_actor",
    "verifier_executor",
    "verifier_model",
)

LITE_EXECUTION_KEYS = (
    "intensity",
    "executor",
    "model",
    "role",
    "exact_prompt",
    "authorized_external_writes",
    "evidence_actor",
    "required_capabilities",
)

KEY_ALIASES = {
    "executor": ("executor", "harness"),
    "executor_profile": ("executor_profile", "harness_profile"),
    "verifier_executor": ("verifier_executor", "verifier_harness"),
    "capability_tier": ("capability_tier", "model_class"),
}

# Deprecated YAML aliases are accepted for migration but always warned on.
DEPRECATED_KEY_ALIASES = {
    "harness": "executor",
    "harness_profile": "executor_profile",
    "verifier_harness": "verifier_executor",
    "model_class": "capability_tier",
}

VALIDATION_STAGES = ("draft", "sync", "execute", "close")

INTENSITY_VALUES = ("lite", "standard", "strict")

RETRIEVAL_MODES = ("direct-links", "shared-graph")

# Canonical capability vocabulary (TICKET-DEVELOPMENT-PROCESS.md §4.4).
# Express proof and blast radius, not incidental implementation detail.
KNOWN_CAPABILITIES = (
    "repository.read",
    "repository.write",
    "shell.execute",
    "preview.live",
    "browser.desktop",
    "browser.mobile",
    "production-build-smoke",
    "tracker.read",
    "tracker.write",
    "network.public",
    "network.private",
    "secrets.read",
    "ci.execute",
    "graph.query",
)

# Deprecated capability aliases -> canonical expansion.
DEPRECATED_CAPABILITY_ALIASES = {
    "repository.read-write": ("repository.read", "repository.write"),
}

REQUIRED_FREEZE_PINS = (
    "prd_revision",
    "factory_revision",
    "executor_profile_revision",
    "exact_prompt_digest",
)

CLOSURE_ACTORS = ("owner", "authorized-automation")

REQUIRED_HARNESS_PROFILES = (
    "grok-build",
    "claude-code",
    "codex",
    "cursor",
    "pi",
    "human",
)

KNOWN_EXECUTORS = REQUIRED_HARNESS_PROFILES + ("none", "other")

PROCESS_HEADINGS = (
    "## 0. First-class rule",
    "### Two-axis authority",
    "### Context budget and addenda",
    "## 3. Orchestrator selection",
    "## 4. Three resource layers",
    "### 4.4 Capability vocabulary and resolution",
    "## 5. Harness-prep tickets",
    "## 6. Authoring development tickets",
    "### 6.1 Intensity bands",
    "## 7. Living backlog — replan protocol",
    "### 7.1 Drift by ticket state",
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
    "product_brief:",
    "capability_resolution:",
    "retrieval:",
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


def _top_block(text: str, name: str) -> str | None:
    match = re.search(
        rf"(?ms)^{re.escape(name)}:\n(?P<body>.*?)(?=^[a-zA-Z0-9_]+:|^```|\Z)",
        text,
    )
    if not match:
        return None
    return match.group(0)


def _execution_block(text: str) -> str | None:
    return _top_block(text, "execution")


def _list_values(block: str, key: str) -> list[str]:
    inline = re.search(rf"(?m)^\s*{re.escape(key)}:\s*\[(?P<body>[^\]]*)\]", block)
    if inline:
        return [part.strip().strip("\"'") for part in inline.group("body").split(",") if part.strip()]
    multiline = re.search(
        rf"(?m)^\s*{re.escape(key)}:\s*\n(?P<body>(?:[ \t]+-[ \t]+.+\n)+)",
        block + ("\n" if not block.endswith("\n") else ""),
    )
    if not multiline:
        return []
    values = []
    for line in multiline.group("body").splitlines():
        match = re.match(r"\s*-\s+(?P<val>.+)", line)
        if match:
            token = match.group("val").strip().strip("\"'")
            if token:
                values.append(token)
    return values


def _is_placeholder(raw: str | None) -> bool:
    return raw is None or "|" in raw or "<" in raw


def _has_key(block: str, key: str) -> bool:
    for name in KEY_ALIASES.get(key, (key,)):
        if _contains_yaml_key(block, name):
            return True
    return False


def _key_value(block: str, key: str) -> str | None:
    for name in KEY_ALIASES.get(key, (key,)):
        match = re.search(rf"(?m)^\s*{re.escape(name)}:\s*(?P<value>.+)$", block)
        if match:
            return match.group("value").strip().strip("\"'")
    return None


def _intensity_raw(block: str | None) -> str | None:
    return _key_value(block or "", "intensity") if block else None


def _intensity(text: str, block: str | None) -> str:
    """Resolve the intensity band used for structural branching.

    Placeholder/pipe forms fall back to `standard` for branching purposes;
    _intensity_issues() decides whether the raw value is itself an error.
    """
    raw = _intensity_raw(block)
    if not raw or _is_placeholder(raw):
        return "standard"
    token = raw.split()[0].strip().lower()
    if token in INTENSITY_VALUES:
        return token
    return "standard"


def _intensity_issues(block: str | None, stage: str) -> list[Issue]:
    raw = _intensity_raw(block)
    if raw is None:
        return []  # missing-execution-key covers the absent field
    if _is_placeholder(raw):
        if stage != "draft":
            return [
                Issue(
                    "unresolved-intensity",
                    f"execution.intensity is still a placeholder at stage={stage}; pick one of {', '.join(INTENSITY_VALUES)}.",
                )
            ]
        return []
    token = raw.split()[0].strip().lower()
    if token not in INTENSITY_VALUES:
        return [
            Issue(
                "invalid-intensity",
                f"execution.intensity '{token}' is not one of {', '.join(INTENSITY_VALUES)}; refusing to default to standard.",
            )
        ]
    return []


def _validate_headings(text: str, intensity: str) -> list[Issue]:
    required = LITE_HEADINGS if intensity == "lite" else REQUIRED_HEADINGS
    issues = [
        Issue("missing-heading", f"Missing required heading '{heading}' for intensity={intensity}.")
        for heading in required
        if heading not in text
    ]
    if intensity == "strict":
        for heading in STRICT_EXTRA_HEADINGS:
            if heading not in text:
                issues.append(
                    Issue("missing-heading", f"Missing required heading '{heading}' for intensity=strict.")
                )
    return issues


def _validate_execution(text: str) -> tuple[list[Issue], list[Issue]]:
    errors: list[Issue] = []
    warnings: list[Issue] = []
    block = _execution_block(text)
    if not block:
        return [Issue("missing-execution-block", "Ticket is missing a machine-readable `execution:` YAML block.")], []

    intensity = _intensity(text, block)
    keys = LITE_EXECUTION_KEYS if intensity == "lite" else REQUIRED_EXECUTION_KEYS
    for key in keys:
        if not _has_key(block, key):
            errors.append(Issue("missing-execution-key", f"execution block is missing '{key}' (intensity={intensity})."))

    if intensity in {"standard", "strict"}:
        for extra in ("closure", "freeze"):
            if extra not in text:
                warnings.append(
                    Issue(
                        "missing-envelope-block",
                        f"Ticket intensity={intensity} should declare a `{extra}:` block (actor/revision).",
                    )
                )

    for alias, canonical in DEPRECATED_KEY_ALIASES.items():
        if _contains_yaml_key(block, alias) and not _contains_yaml_key(block, canonical):
            warnings.append(
                Issue(
                    "deprecated-alias",
                    f"execution.{alias} is a deprecated alias; migrate to execution.{canonical}.",
                )
            )

    retrieval_raw = _key_value(block, "retrieval_mode")
    if retrieval_raw and not _is_placeholder(retrieval_raw):
        token = retrieval_raw.split()[0].strip().lower()
        if token not in RETRIEVAL_MODES:
            errors.append(
                Issue(
                    "invalid-retrieval-mode",
                    f"execution.retrieval_mode '{token}' must be one of {', '.join(RETRIEVAL_MODES)}.",
                )
            )
        else:
            memory_raw = _key_value(block, "memory")
            if token == "shared-graph" and memory_raw and not _is_placeholder(memory_raw):
                if memory_raw.split()[0].strip().lower() == "none":
                    errors.append(
                        Issue(
                            "retrieval-mode-contradiction",
                            "retrieval_mode: shared-graph contradicts memory: none; downselect a graph or use direct-links.",
                        )
                    )

    for capability in _list_values(block, "required_capabilities"):
        if _is_placeholder(capability):
            continue
        if capability in DEPRECATED_CAPABILITY_ALIASES:
            expansion = " + ".join(DEPRECATED_CAPABILITY_ALIASES[capability])
            warnings.append(
                Issue(
                    "deprecated-capability-alias",
                    f"required_capabilities '{capability}' is deprecated; use {expansion}.",
                )
            )
        elif capability not in KNOWN_CAPABILITIES:
            warnings.append(
                Issue(
                    "unknown-capability",
                    f"required_capabilities '{capability}' is outside the canonical vocabulary "
                    "(TICKET-DEVELOPMENT-PROCESS.md §4.4); FACTORY.md must still resolve it.",
                )
            )

    executor_raw = _key_value(block, "executor") or ""
    token = executor_raw.split()[0].split("|")[0].strip() if executor_raw else ""
    if token and token not in KNOWN_EXECUTORS and "<" not in executor_raw:
        errors.append(
            Issue(
                "unknown-executor",
                f"Unknown executor '{token}'. Use one of: {', '.join(KNOWN_EXECUTORS)}.",
            )
        )

    if "exact_prompt:" in block and re.search(r"(?ms)exact_prompt:\s*\|\s*\n\s*$", block):
        errors.append(Issue("empty-exact-prompt", "execution.exact_prompt must contain the literal executor prompt."))

    if "grok-build" in block and "user_communication:" in block:
        if re.search(r"(?m)^\s*user_communication:\s*local-tui\b", block):
            warnings.append(
                Issue(
                    "grok-build-communication",
                    "Grok Build tickets should use user_communication: chat-preview, not local-tui.",
                )
            )
    return errors, warnings


def _validate_stage(text: str, block: str | None, intensity: str, stage: str) -> list[Issue]:
    """Stage-aware envelope checks.

    draft   -> permissive: unresolved values and missing freeze/closure stay warnings.
    sync    -> approved-source shape: freeze + closure blocks exist; intensity,
               executor, and retrieval_mode are concrete.
    execute -> frozen envelope: freeze.status=frozen, required pins present,
               non-empty exact prompt.
    close   -> execute + valid closure.actor and intensity-appropriate
               closure.requires entries.
    """
    errors: list[Issue] = []
    if stage == "draft":
        return errors

    freeze_block = _top_block(text, "freeze")
    closure_block = _top_block(text, "closure")
    if freeze_block is None:
        errors.append(Issue("missing-freeze-block", f"stage={stage} requires a `freeze:` block."))
    if closure_block is None:
        errors.append(Issue("missing-closure-block", f"stage={stage} requires a `closure:` block."))

    if block:
        executor_raw = _key_value(block, "executor")
        if _is_placeholder(executor_raw):
            errors.append(
                Issue("unresolved-executor", f"execution.executor must be concrete at stage={stage}.")
            )
        retrieval_raw = _key_value(block, "retrieval_mode")
        if intensity != "lite" and _is_placeholder(retrieval_raw):
            errors.append(
                Issue(
                    "unresolved-retrieval-mode",
                    f"execution.retrieval_mode must be direct-links or shared-graph at stage={stage}.",
                )
            )

    if stage in {"execute", "close"}:
        if freeze_block is not None:
            status = _key_value(freeze_block, "status")
            if status is None or _is_placeholder(status) or status.split()[0].lower() != "frozen":
                errors.append(
                    Issue(
                        "not-frozen",
                        f"stage={stage} requires freeze.status: frozen (found {status or 'unset'}).",
                    )
                )
            pins_block = re.search(
                r"(?ms)^[ \t]+pins:\s*\n(?P<body>(?:[ \t]{2,}.*\n)*)", freeze_block
            )
            pins = pins_block.group("body") if pins_block else ""
            for pin in REQUIRED_FREEZE_PINS:
                value = _key_value(pins, pin) if pins else None
                if value is None or _is_placeholder(value):
                    errors.append(
                        Issue(
                            "missing-freeze-pin",
                            f"freeze.pins.{pin} must be a concrete revision/digest at stage={stage}.",
                        )
                    )
        if block and re.search(r"(?ms)exact_prompt:\s*\|\s*\n(?![ \t]+\S)", block):
            errors.append(
                Issue("empty-exact-prompt", f"stage={stage} requires a literal execution.exact_prompt.")
            )

    if stage == "close" and closure_block is not None:
        actor = _key_value(closure_block, "actor")
        if actor is None or _is_placeholder(actor) or actor.split()[0].lower() not in CLOSURE_ACTORS:
            errors.append(
                Issue(
                    "invalid-closure-actor",
                    f"closure.actor must be one of {', '.join(CLOSURE_ACTORS)} at stage=close (found {actor or 'unset'}).",
                )
            )
        requires = {item.lower() for item in _list_values(closure_block, "requires")}
        needed = {"evidence-complete"} if intensity == "lite" else {
            "verifier-accepted",
            "evidence-complete",
            "replan-recorded",
        }
        missing = sorted(needed - requires)
        if missing:
            errors.append(
                Issue(
                    "incomplete-closure-requires",
                    f"closure.requires is missing {', '.join(missing)} for intensity={intensity}.",
                )
            )
    return errors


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


def validate(path: Path, stage: str = "draft") -> ValidationResult:
    if stage not in VALIDATION_STAGES:
        issue = Issue("invalid-stage", f"Unknown stage '{stage}'. Use one of: {', '.join(VALIDATION_STAGES)}.")
        return ValidationResult(str(path), False, (issue,), ())
    try:
        text = path.read_text(encoding="utf-8")
    except (OSError, UnicodeError) as exc:
        issue = Issue("read-error", str(exc))
        return ValidationResult(str(path), False, (issue,), ())

    errors: list[Issue] = []
    warnings: list[Issue] = []
    block = _execution_block(text)
    intensity = _intensity(text, block)
    errors.extend(_intensity_issues(block, stage))
    errors.extend(_validate_headings(text, intensity))
    exec_errors, exec_warnings = _validate_execution(text)
    errors.extend(exec_errors)
    warnings.extend(exec_warnings)
    errors.extend(_validate_stage(text, block, intensity, stage))
    if intensity != "lite":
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
    for token in ("exact prompt skeleton", "Shared assignment rules", "Choosing an executor"):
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
        "--stage",
        choices=VALIDATION_STAGES,
        default="draft",
        help="Validation stage: draft (permissive), sync (approved sources, resolved fields), "
        "execute (frozen envelope + pins), close (closure actor + requirements)",
    )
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

    results = [validate(path, stage=args.stage) for path in args.paths]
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
