# PRD-TEMPLATE

Canonical Product Requirements Document template for agent-driven software factories —
portable across the major agentic coding TUIs: **Claude Code**, **Codex CLI**,
**Grok Build**, and **Cursor**.

The template is plain Markdown with a YAML front-matter block. It carries no
provider-specific syntax, so the same file drives a PRD session in any of the four
tools. Only the *loading mechanism* differs per provider — see
[Using it in each TUI](#using-it-in-each-tui).

---

## What's here

| File | Purpose |
|---|---|
| [`PRD-TEMPLATE.md`](PRD-TEMPLATE.md) | The template. v3, architect-audit conformant. |

## The contract

`PRD-TEMPLATE.md` is **v3 (architect-audit conformant)**. It defines:

- **14 numbered sections** — `§01 Vision` through `§14 Out of Scope`. The section IDs
  (`01-vision`, `02-stakeholders`, … `14-out-of-scope`) are exact strings; an auditing
  agent emits them verbatim when reporting gaps. Do not rename them.
- **3 required diagrams** — `architecture`, `data-flow`, `integration-surface`.
  Also exact strings.
- **Per-FR blocks** — every functional requirement carries its own acceptance criteria,
  performance budget, security notes, observability hooks, and eval gates.
- **§00 front matter** — machine-read declarations (`direction`, `deployment_mode`,
  `posture`, `network_posture`, `stack_signals`, `model_diversity`) that an intake step
  parses deterministically. Keep them in the fenced `yaml` block; don't bury them in prose.

A PRD that conforms returns audit verdict `clean`. One that omits sections returns
`guided` with a `gaps` list. Something that isn't recognisably a PRD returns `pause`.

## Using it in each TUI

The template is a context document, not a prompt. In every tool the pattern is the same:
**give the agent the template, then ask it to draft or audit a PRD against it.**

### Claude Code

Reference the file inline in your prompt:

```
> @PRD-TEMPLATE.md draft a PRD for <project> conforming to every section and diagram
```

To make it load automatically in a project, add a pointer to that repo's `CLAUDE.md`:

```markdown
When writing or reviewing a PRD, conform to @PRD-TEMPLATE.md — all 14 sections,
all 3 diagrams, per-FR acceptance criteria and budgets.
```

### Codex CLI

Codex reads `AGENTS.md` from the repo root. Add a pointer there:

```markdown
## PRDs
PRDs in this repo follow PRD-TEMPLATE.md. Read it before drafting or editing any PRD.
```

Or pass the file directly on the command line:

```bash
codex "Draft a PRD for <project> following the template" PRD-TEMPLATE.md
```

### Grok Build

Grok Build also honours the `AGENTS.md` convention, so the Codex pointer above works
unchanged. For a one-off session, paste or attach `PRD-TEMPLATE.md` as context and
instruct: *"conform to this template exactly; report any section you cannot fill."*

### Cursor

Two options:

1. **Ad-hoc** — `@PRD-TEMPLATE.md` in the chat input to pull it into context.
2. **Always-on** — add a rule at `.cursor/rules/prd.mdc`:

   ```markdown
   ---
   description: PRD authoring standard
   globs: ["**/PRD*.md", "docs/prd/**"]
   ---
   Conform to PRD-TEMPLATE.md: 14 numbered sections, 3 required diagrams,
   per-FR acceptance criteria and budgets. Section IDs are exact — do not rename.
   ```

> Conventions for these tools move quickly. If a tool's context-file path has changed
> since you read this, the template itself is unaffected — only the pointer needs updating.

## Provenance

Sourced from `corpus/knowledge/PRD-TEMPLATE.md` in **`turbobeest/dark-software-factories`**,
which remains the upstream source of truth. This repo is a standalone, portable copy for
use outside that codebase.

To refresh from upstream:

```bash
gh api repos/turbobeest/dark-software-factories/contents/corpus/knowledge/PRD-TEMPLATE.md \
  --jq '.content' | base64 -d > PRD-TEMPLATE.md
```

The template's own `last_verified_against` front matter records the dates it was last
checked against the tooling it targets.
