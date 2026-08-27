# Grok Build overlay

Keep this file **short**. It binds `AGENTS.md` to the Grok Build sandbox. It is not a second backlog.

## First-class rule

Tickets + linked files are ground truth. The shared knowledge graph (if downselected and reachable from this sandbox) is how context is minimized. Do not write TUI-local `TODO.md`, `PLAN.md`, notes, or expand `AGENTS.md` / `CLAUDE.md`. If the graph is in the factory downselect but unreachable here, stop — that is a harness-prep failure, not permission to start a private notebook.

## Sandbox

- User: chat + live preview only. Never ask them to run commands, open localhost, or paste logs.
- Preview: `0.0.0.0:8080`. `startup.sh` in sync. `npm run dev`, not Vite directly.
- Auth/DB off unless the ticket SHALL requires them. No `.env`. No `public/__grok/**` or `server/**` edits.
- `authorized_external_writes` defaults to none.

## Skills and graph

Open named skills **before the first edit**. Query the shared graph for cited FR/contract paths instead of loading the full PRD. Stop if a named skill or required graph is missing. No invented `imagine_*` tools.

## Proof this TUI must run

Agent is the evidence actor. HTTP 200 is not done. `not run` ≠ `passed`.

1. TDD RED then focused GREEN
2. `npm run typecheck` and `npm run build`
3. Desktop + mobile smoke; inspect both screenshots
4. Named Gherkin interaction
5. Production-build smoke vs dev
6. Diff ⊆ write set

Do not close the issue. Return §14 for the named verifier panel.
