# Grok Build overlay for coding agents

Copy this file next to `AGENTS.md` in a product repository that Grok Build will implement from approved Linear issues. Keep it short. The approved PRD remains the product corpus; the Linear ticket is the execution contract.

This overlay does not replace `AGENTS.md`. It binds that working agreement to the Grok Build sandbox: chat + live preview user, agent-run QA, named skills, no unauthorized external writes.

## Sources of truth

- Approved product requirements: `<path to approved PRD>`
- Approved Linear ticket: one implementation issue + linked contracts
- Ticket authoring standard: `LINEAR-TICKET-TEMPLATE.md`
- Harness contract: `HARNESS-PROFILES.md#grok-build`
- Public contracts / ADRs: `<paths>`

Do not load the full PRD to broaden a ticket. If sources conflict, stop and report the conflict to `<decision owner>`.

## Sandbox working agreement

- The product user can only chat and watch the live preview. Never ask them to run commands, open localhost, paste logs, or QA a blank screen.
- Bind the preview on `0.0.0.0:8080`. Keep `startup.sh` in sync. Start the app with `npm run dev`, never Vite directly.
- Auth and database are OFF unless the ticket's SHALL source IDs explicitly require accounts, per-user data, or durable shared state.
- Do not create `.env` files. Do not edit `public/__grok/**` or `server/**`. Do not strip platform branding.
- `authorized_external_writes` defaults to none. Do not open GitHub PRs, mutate Linear, or deploy unless the ticket lists that write.

## Skills

Open named skills **before the first edit**. Common routing:

- DOM / overlay UI → `design-ui`
- Game / canvas / 3D → `building-games` (plus `design-ui` for chrome)
- WASD / vehicle / flight → `controls` first
- Accounts → `auth`; durable Postgres → `neon`
- xAI API calls → `xai-api` (owner quota; user-initiated; never mock)
- Share cards → `og` as a subagent, not on the critical path

If a named skill is missing, stop. If image-generation tools are not listed, ship CSS/SVG/canvas/WebGL art; do not invent `imagine_*` calls.

## Verification this harness must run

The agent is the evidence actor. A check that cannot run is `not run`, never `passed`. HTTP 200 is not done.

1. TDD RED for the intended reason, then focused GREEN
2. `npm run typecheck` and `npm run build`
3. Desktop + mobile browser smoke; visually inspect both screenshots
4. Interactive flow for named Gherkin steps
5. Production-build smoke against the dev baseline
6. Diff ⊆ allowed write set

Do not close the Linear issue. Return the completion report and §14 results-proven analysis for the named verifier.

## User-visible language

Describe the product and what to try in the preview. Keep ports, paths, container names, and tool names out of the user-facing summary unless they asked.
