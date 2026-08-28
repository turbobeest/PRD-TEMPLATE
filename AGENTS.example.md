# AGENTS.md

Keep this file **short**. It is a working agreement, not a notebook, not a backlog, not a plan.

Copy to the repository root. Keep `CLAUDE.md` in lockstep (same rules; no Claude-only extra). Replace placeholders.

## First-class rule

1. **Two-axis ground truth.** Behavior: decisions → PRD → versioned contracts. Execution: the frozen ticket + pinned addenda. The graph is retrieval, never authority. The ticket may narrow, never override, the PRD. Any TUI continues the same issue with no private notes.
2. **The shared knowledge graph (when `retrieval_mode: shared-graph`) is how every TUI minimizes context.** Query it for code facts, prior tickets, and the PRD excerpts the ticket cites; in `direct-links` mode the frozen ticket and its pinned links are the entire context. Do not paste the full PRD. Do not keep a TUI-only memory, `TODO.md`, `PLAN.md`, `NOTES.md`, recap file, or session dump. If graph and ticket conflict, **stop** — PRD/decisions win on behavior; frozen ticket wins on assignment; report the conflict.
3. **Do not invent a parallel task list.** Orchestrator updates the tracker. Implementer runs one ticket. `closure.actor` (owner) closes. Multi-model inspection is a named `verifiers` panel on that ticket.

## Sources of truth (this order)

1. The approved ticket in hand
2. Files it links, including listed addenda (`load: required` first; `on-demand` only when cited)
3. Shared knowledge graph (retrieval only)
4. Approved PRD — only the FR/NFR/AC/DEC IDs the ticket cites

Approved product requirements: `<path>`
Ticket pack / tracker: `<path or project>`
Shared graph: `<system from FACTORY.md downselect, or n/a — reason>`
Harness profiles: `HARNESS-PROFILES.md`

## Working agreement

- Inspect/plan requests: report. Do not implement unless asked.
- Build/fix requests: in-scope edits + non-destructive verification without asking.
- Confirm before external writes, deploys, destruction, production data, new cost, public-contract breaks, or scope expansion.
- Load named skills before the first edit. Honor the ticket's `retrieval_mode`: in shared-graph, query the graph instead of stuffing context; in direct-links, the pinned links are the context. Stop if a named skill — or, in shared-graph mode, the downselected graph — is unreachable.
- Follow the ticket SDD + TDD RED → GREEN → REFACTOR. Do not weaken tests.
- Never mark a skipped check `passed`. Do not close the issue. Fill §14 for the named verifier panel.
- Do not expand `AGENTS.md` / `CLAUDE.md` during a ticket. Do not write TUI-local notes into the repo.
- Grok Build users are chat + preview only. See `AGENTS.grok-build.example.md`. Never ask that user to run commands.

## Setup and verification

Run from `<repository root>`. Tickets may add stricter checks; they may not weaken these.

| Purpose | Command | Expected |
|---------|---------|----------|
| Bootstrap | `<command>` | `<result>` |
| Lint / types | `<command>` | Exit 0 |
| Unit tests | `<command>` | Pass |
| Build | `<command>` | Reproducible artifact |
