# Resource catalog (example)

Living universe of **known** tools an orchestrator might downselect from. This is not permission to use anything. Owner downselect happens in `FACTORY.md`. Ticket assignment is a subset of that downselect.

Refresh rows before they go stale (90 days). Add newly researched SOTA capabilities as new ids; never silently retcon an id's meaning. Deprecated rows stay in the file with `status: deprecated` so old tickets still resolve.

Copy to `RESOURCE-CATALOG.md` in the product or factory repository and keep researching. The rows below are **illustrative**, not a complete market survey.

## Schema

```yaml
# id: RES-<class>-<slug>
# class: tui | model | skill | hook | memory | compute | network | tracker | third_party
# name: human label
# provider: vendor or project
# capability: one sentence
# cost_class: free | included | metered | license | local-hw
# works_in_tuis: [grok-build, claude-code, codex, cursor, pi, human]
# last_verified: YYYY-MM-DD
# status: available | deprecated | blocked
# provides: [<capability ids from TICKET-DEVELOPMENT-PROCESS.md §4.4>]
# notes: knobs, limits, "do not invent if missing"
```

`provides` is machine-readable research: which capabilities this resource can offer (e.g. `preview.live`, `browser.desktop`, `ci.execute`). It is **not** permission and **not** proof — the owner-approved `capability_resolution` in `FACTORY.md`, backed by harness-prep evidence, is what a ticket's `required_capabilities` resolve against.

```yaml
# Examples of provides on three rows above:
RES-compute-grok-sandbox:
  provides: [repository.read, repository.write, shell.execute, preview.live, network.public]
RES-qa-browser-smoke:
  provides: [browser.desktop, browser.mobile, production-build-smoke]
RES-compute-ci:
  provides: [ci.execute, shell.execute]
```

## Catalog

| ID | Class | Name | Provider | Cost | TUIs | Last verified | Status |
|----|-------|------|----------|------|------|---------------|--------|
| RES-tui-grok-build | tui | Grok Build | xAI | included | grok-build | 2026-08-26 | available |
| RES-tui-claude-code | tui | Claude Code | Anthropic | metered | claude-code | 2026-08-26 | available |
| RES-tui-codex | tui | Codex CLI | OpenAI | metered | codex | 2026-08-26 | available |
| RES-tui-cursor | tui | Cursor agent | Anysphere | license | cursor | 2026-08-26 | available |
| RES-tui-pi | tui | Pi | open TUI | local-hw | pi | 2026-08-26 | available |
| RES-model-grok-45 | model | grok-4.5 | xAI | metered | grok-build | 2026-08-26 | available |
| RES-model-claude-opus | model | Claude Opus class | Anthropic | metered | claude-code, cursor | 2026-08-26 | available |
| RES-model-gpt-56 | model | GPT-5.6 class | OpenAI | metered | codex, cursor | 2026-08-26 | available |
| RES-model-local-oss | model | Local OSS (owner-pinned) | varies | local-hw | claude-code, pi, human | 2026-08-26 | available |
| RES-skill-design-ui | skill | design-ui | grok-build skill pack | included | grok-build | 2026-08-26 | available |
| RES-skill-building-games | skill | building-games | grok-build skill pack | included | grok-build | 2026-08-26 | available |
| RES-skill-controls | skill | controls | grok-build skill pack | included | grok-build | 2026-08-26 | available |
| RES-skill-auth | skill | auth | grok-build skill pack | included | grok-build | 2026-08-26 | available |
| RES-skill-xai-api | skill | xai-api | grok-build skill pack | metered | grok-build | 2026-08-26 | available |
| RES-hook-claudecode-stop | hook | Stop hook | Claude Code | included | claude-code | 2026-08-26 | available |
| RES-hook-claudecode-pretool | hook | PreToolUse hook | Claude Code | included | claude-code | 2026-08-26 | available |
| RES-memory-none | memory | No graph (exception: air-gap / unreachable) | n/a | free | all | 2026-08-26 | available |
| RES-memory-repo-graph | memory | Shared repo knowledge graph (TUI-neutral) | owner-chosen | metered | all | 2026-08-26 | available |
| RES-compute-grok-sandbox | compute | Grok Build Linux sandbox | xAI | included | grok-build | 2026-08-26 | available |
| RES-compute-local | compute | Operator laptop | owner | local-hw | claude-code, codex, cursor, pi | 2026-08-26 | available |
| RES-compute-ci | compute | GitHub Actions | GitHub | metered | all | 2026-08-26 | available |
| RES-network-cloud | network | cloud-default | owner | metered | all | 2026-08-26 | available |
| RES-network-airgap | network | strict-airgap | owner | local-hw | human, pi | 2026-08-26 | available |
| RES-tracker-linear | tracker | Linear | Linear | license | claude-code, codex, cursor, human | 2026-08-26 | available |
| RES-tracker-jira | tracker | Jira | Atlassian | license | claude-code, cursor, human | 2026-08-26 | available |
| RES-tracker-github | tracker | GitHub Issues | GitHub | included | grok-build, claude-code, codex, cursor | 2026-08-26 | available |
| RES-tracker-markdown | tracker | Markdown ticket pack | repo | free | all | 2026-08-26 | available |
| RES-qa-browser-smoke | third_party | browser-smoke + agent-browser | grok-build scripts | included | grok-build | 2026-08-26 | available |
| RES-qa-playwright | third_party | Playwright | Microsoft | free | claude-code, codex, cursor | 2026-08-26 | available |

### Knobs that are TUI-local (not separate catalog rows)

Record these on the ticket's `compute_profile` when the assigned TUI actually exposes them.

| TUI | Effort | Latency / speed | Notes |
|-----|--------|-----------------|-------|
| claude-code | yes (model/effort) | yes | Hooks are first-class |
| codex | yes | yes | Do not dump the full PRD |
| grok-build | n/a unless exposed | n/a | Agent is the only operator; preview proof required |
| cursor | editor-dependent | editor-dependent | Write set is binding; pair-operated |
| pi | owner-defined | owner-defined | Only if downselected and installed |
| human | n/a | n/a | Checklist is the prompt |

## Maintenance

1. Research a capability, then add a row with `last_verified` today.
2. When a vendor ships a breaking change, update the row; bump `last_verified`.
3. When the owner forbids a capability for all programs, set `status: blocked` here **and** in each factory downselect.
4. Orchestrators must not assign `deprecated` or `blocked` ids. Rewrite the ticket onto a living replacement.
