# Repository guidance for coding agents

Copy this file to `AGENTS.md` at the target repository root and replace every placeholder. Keep it short: the approved PRD is the specification corpus, while approved Linear tickets carry the focused SDD/TDD delivery contract.

## Sources of truth

- Approved product requirements: `<path to approved PRD>`
- Approved Linear ticket artifacts: `<directory, Linear project, or integration>`
- Linear ticket authoring standard: `<path to LINEAR-TICKET-TEMPLATE.md>`
- Public API, event, data, and design contracts: `<paths>`
- Architecture decisions: `<path>`
- Harness profiles: `HARNESS-PROFILES.md`

The PRD governs product behavior and out-of-scope boundaries. An approved Linear issue narrows that specification to one delivery outcome but must not silently override it. The issue's `execution` block names the harness, model, skills, exact prompt, and verifier; do not substitute a different runtime or dump the full PRD into the prompt. When implementing a ticket, do not expand scope to other PRD requirements. If authoritative sources conflict, stop and report the exact conflict to `<decision owner>`.

## Repository map

- Application / packages: `<paths and purpose>`
- Tests / evals: `<paths>`
- Contracts / migrations: `<paths>`
- Generated files: `<paths and generator commands>`
- Protected paths: `<paths or none>`

## Working agreement

- For requests to review, explain, diagnose, or plan, inspect the relevant materials and report the result. Do not implement unless the request also asks for a change.
- For requests to build, change, or fix, make in-scope local edits and run relevant non-destructive verification without asking first.
- Require confirmation for external writes, deployments, destructive or irreversible actions, production data or infrastructure changes, new recurring cost, public-contract breaks, or material scope expansion.
- Preserve existing behavior unless the approved requirement explicitly changes it. Verify brownfield facts against code, tests, fixtures, traces, or screenshots before relying on them.
- Prefer the smallest reversible change that satisfies the requirement. Keep unrelated cleanup and dependency upgrades out of the diff.
- Follow the ticket's SDD constraints and TDD red → green → refactor contract. Tests are part of the implementation ticket, not deferred follow-up work.
- Load the ticket's named skills before the first edit. Stop if a named skill is missing.
- Never represent an unavailable or skipped check as passed. Report the command, status, and reason.
- For UI-visible outcomes, attach desktop and mobile render proof plus a clean console. HTTP 200 is not done.
- Do not close the issue. Fill the completion report and results-proven analysis for the named verifier.
- Grok Build users are chat + preview only. If the assigned harness is `grok-build`, use `AGENTS.grok-build.example.md` and never ask that user to run commands.

## Setup and verification

Run commands from `<repository root>`.

| Purpose | Command | Expected result |
|---------|---------|-----------------|
| Install / bootstrap | `<command>` | `<result>` |
| Format / lint | `<command>` | Exit 0 |
| Type check | `<command>` | Exit 0 |
| Unit tests | `<command>` | All relevant tests pass |
| Acceptance / eval | `<command>` | PRD thresholds pass |
| Build | `<command>` | Reproducible artifact |

Approved Linear tickets may add stricter checks. They may not weaken these checks without an approved decision.

## Implementation and review

- Map every code change and test to the Linear issue ID and its stable FR/NFR/acceptance/decision IDs.
- Add or update tests when behavior changes; cover the named failure and degraded states, not only the happy path.
- Treat authentication, authorization, secrets, personal data, migrations, compatibility, observability, performance, and cost budgets as acceptance concerns.
- Review the final diff for regressions, unrelated edits, weakened tests, generated artifacts, and missing documentation.
- In the final report, include the delivered outcome, changed files/contracts, verification evidence, checks not run, rollout/rollback notes, and residual risks.

## Code Review Rules

- Flag any change that weakens an approved acceptance criterion, protected scenario, authorization boundary, compatibility promise, or required verification gate without a linked decision ID.
- Flag new dependencies, external calls, data flows, or persistent fields that are absent from the PRD integration/data surfaces.
- Flag success claims that lack the RED/GREEN/regression evidence required by the ticket's traceability and verification tables.
