# PRD-TEMPLATE

An audit-conformant Product Requirements Document template plus an execution-handoff layer for agent-driven software delivery. The Markdown contract is provider-neutral and can be used with Claude Code, Codex, GPT-5.6, Grok Build, Cursor, or a human engineering team.

Version 3.1 preserves the upstream v3 architect-audit contract—14 numbered sections and three named diagrams—while adding the context coding agents need to implement safely: repository evidence, traceability, exact verification commands, approval boundaries, rollout/rollback criteria, and explicit completion evidence.

## What's here

| File | Purpose |
|------|---------|
| [`PRD-TEMPLATE.md`](PRD-TEMPLATE.md) | Canonical v3.1 authoring and audit template |
| [`PRD-EXECUTION-HANDOFF.md`](PRD-EXECUTION-HANDOFF.md) | Lean, bounded implementation brief compiled from an approved PRD |
| [`AGENTS.example.md`](AGENTS.example.md) | Ready-to-customize repository guidance for Codex and compatible agents |
| [`scripts/validate_prd.py`](scripts/validate_prd.py) | Dependency-free structural validator with human and JSON output |
| [`tests/test_validate_prd.py`](tests/test_validate_prd.py) | Regression tests protecting the machine-read contract |

## Two distinct gates

An audit-clean PRD is structurally complete. An implementation-ready handoff is executable and verifiable. They are related, but they are not the same gate.

1. **PRD audit gate**: all 14 exact section IDs, all three diagram IDs, machine-readable declarations, and complete per-FR requirement blocks are present.
2. **Agent execution gate**: the approved requirements have been narrowed to a reviewable slice with repository evidence, an allowed write set, locked decisions, exact checks, traceability, rollout/rollback, and a definition of done.

Keeping the two gates separate prevents the full authoring manual from becoming a large repeated implementation prompt. The execution handoff contains only the approved facts relevant to the current slice.

## Recommended workflow

1. Copy `PRD-TEMPLATE.md`, `PRD-EXECUTION-HANDOFF.md`, and `scripts/validate_prd.py` into the product repository, preserving their relative paths, then draft the PRD.
2. Resolve blocking decisions and replace placeholders with evidence-backed values.
3. Validate the document:

   ```bash
   python scripts/validate_prd.py docs/prd/my-product.md
   python scripts/validate_prd.py --strict docs/prd/my-product.md
   ```

4. Obtain product, architecture, security, operations, and cost-owner approval as applicable.
5. Copy `PRD-EXECUTION-HANDOFF.md` for the next bounded work slice. Preserve the approved FR/NFR/acceptance IDs and include only relevant context.
6. Copy `AGENTS.example.md` to the target repository root as `AGENTS.md`, then replace every placeholder with real paths and commands.
7. Ask the coding agent to implement the approved handoff and return the completion report defined there.

The validator checks deterministic Markdown structure. It does not replace substantive product, architecture, security, or human approval.

## The audit contract

`PRD-TEMPLATE.md` defines:

- **14 numbered sections** — `§01 Vision` through `§14 Out of Scope`. The audit IDs (`01-vision`, `02-stakeholders`, …, `14-out-of-scope`) are exact strings. Do not rename them.
- **3 required diagrams** — `architecture`, `data-flow`, and `integration-surface`. These IDs are also exact strings.
- **Per-FR blocks** — every functional requirement carries acceptance criteria, performance and cost budgets, security notes, eval criteria, and observability requirements.
- **§00 declarations** — lifecycle, deployment, stack, and model-diversity signals are kept in the fenced `yaml` block for deterministic intake.
- **Additive execution readiness** — Appendix B does not create a fifteenth audit section and therefore remains compatible with the v3 contract.

In the upstream architect workflow, a conforming PRD returns `clean`; an incomplete draft returns `guided` with gaps; and an input that is not recognizably a PRD returns `pause`.

## Codex and GPT-5.6

Codex automatically loads applicable `AGENTS.md` instructions from the repository hierarchy. Keep `AGENTS.md` practical and concise, and point it to the approved PRD and active handoff instead of copying the full documents into it. The included example covers repository layout, exact build/test commands, approval boundaries, verification, and review rules.

From the repository root, a one-off Codex session can start with:

```bash
codex "Read docs/prd/PRD-EXECUTION-HANDOFF.md and the approved PRD it references. Implement the handoff, run its verification contract, and return its completion report."
```

For a complex or ambiguous product concept, use Plan mode to refine the PRD before implementation. For longer work, turn the approved handoff's outcome, constraints, and verification into the goal and definition of done.

This structure follows current OpenAI guidance for GPT-5.6 and Codex:

- State the goal, relevant context, constraints, approval boundaries, success criteria, and required evidence once.
- Prefer a lean execution prompt over repeated instructions and duplicated background.
- Give exact verification commands and distinguish passed, failed, and not-run checks.
- Let the model choose reversible implementation details while escalating ambiguities that change product behavior, safety, public contracts, cost, or scope.

References: [GPT-5.6 model guidance](https://developers.openai.com/api/docs/guides/latest-model), [Codex best practices](https://learn.chatgpt.com/guides/best-practices), [Codex `AGENTS.md` guidance](https://learn.chatgpt.com/docs/agent-configuration/agents-md), and [long-running work](https://learn.chatgpt.com/docs/long-running-work).

## Using the authoring template in other tools

The authoring template is a context document, not a magic prompt. Give the agent the template, identify the product evidence it should use, and ask it to draft or audit a PRD without inventing unknown facts.

### Claude Code

Reference the file inline:

```text
@PRD-TEMPLATE.md Draft a PRD for <project>. Preserve all section and diagram IDs, cite the supplied evidence, and list blocking questions instead of guessing.
```

For durable project use, point to the template from `CLAUDE.md`.

### Codex

Point to the template from the repository's `AGENTS.md`:

```markdown
## PRDs

PRDs follow `PRD-TEMPLATE.md`. Read it before drafting or editing a PRD. Preserve all 14 audit section IDs and all three diagram IDs; do not invent values for unresolved product decisions.
```

Or ask Codex from the repository root:

```bash
codex "Read PRD-TEMPLATE.md and draft a PRD for <project> from the evidence in <paths>. Report blocking questions instead of guessing."
```

### Grok Build

Attach or paste `PRD-TEMPLATE.md` as context. If the environment supports repository guidance files, point that guidance to the template and approved handoff. Otherwise request conformance explicitly and require unresolved fields to be reported.

### Cursor

Use `@PRD-TEMPLATE.md` ad hoc, or add a scoped rule at `.cursor/rules/prd.mdc`:

```markdown
---
description: PRD authoring standard
globs: ["**/PRD*.md", "docs/prd/**"]
---

Conform to PRD-TEMPLATE.md: preserve all 14 numbered section IDs, all 3 diagram IDs, and complete per-FR acceptance and budget blocks. Report unknown product facts instead of inventing them.
```

Tool conventions change. The template and handoff contracts remain portable; only the loading mechanism should need adjustment.

## Validator and CI

The validator uses only the Python standard library:

```bash
# Structural check; appropriate for the canonical template and work-in-progress PRDs
python scripts/validate_prd.py PRD-TEMPLATE.md

# Release-readiness check; unresolved placeholders, unknown/tbd values, and ellipses fail
python scripts/validate_prd.py --strict docs/prd/approved.md

# Machine-readable output for automation
python scripts/validate_prd.py --json docs/prd/approved.md

# Validator regression suite
python -m unittest discover -s tests -v
```

The included GitHub Actions workflow protects the canonical section/diagram contract and the validator itself on pushes and pull requests.

## Provenance and compatibility

The v3 base was sourced from `corpus/knowledge/PRD-TEMPLATE.md` in [`turbobeest/dark-software-factories`](https://github.com/turbobeest/dark-software-factories), whose architect audit remains the source of truth for the 14 section IDs, three diagram IDs, and audit verdicts.

This standalone repository's v3.1 additions are intentionally additive. Do not overwrite `PRD-TEMPLATE.md` blindly when refreshing from upstream. Compare the upstream v3 contract, preserve the exact audit IDs, and reapply or reconcile the execution-readiness additions. The template's `last_verified_against` metadata records the verification dates.
