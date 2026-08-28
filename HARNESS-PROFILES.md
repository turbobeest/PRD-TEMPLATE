# Executor profiles

Tickets, not the PRD, assign the executing **executor**, **model**, **skills**, and **exact prompt**. The PRD stays product-authoritative and provider-neutral. This file is the portable **executor** contract those ticket fields reference.

**Naming.** The HARNESS *product* is the cockpit/control plane. An **executor** is the worker runtime on one ticket (`grok-build`, `claude-code`, `codex`, `cursor`, `pi`, `human`). `HARNESS-001…006` are factory/executor-enablement tickets, not the HARNESS product. `execution.executor` is the ticket field (`harness:` is a deprecated alias the validator still accepts).

An executor is the runtime that reads one approved implementation issue and produces evidenced change. Models, TUIs, IDEs, and app-builder sandboxes are not interchangeable: they see different files, talk to different users, and can prove different kinds of done.

```yaml
profile_ids:
  - grok-build
  - claude-code
  - codex
  - cursor
  - pi
  - human
```

Use `n/a — <reason>` only when a field genuinely does not apply. Do not invent executor capabilities.

---

## Shared assignment rules

1. Every **implementation** and **hardening** ticket MUST name `executor`, `model`, `role`, `skills`, and `exact_prompt`. Parent tickets are planning containers: set `executor: none — delivered by child issues`.
2. **Verifier independence is risk-based, not tier-based.** `standard` requires a fresh `execution_context_id`; `strict` requires a separate execution identity/context and prefers a different model family or vendor, plus an auditor, where policy and availability permit. `capability_tier` is cost/quality, never independence. The implementer may not mark its own work done.
3. Load named **skills before the first edit**. A skill is an executor-local instruction pack (Claude/Codex `SKILL.md`, Grok Build `.grok/skills/<name>/SKILL.md`, Cursor rules). If the named skill does not exist in that executor, stop; do not silently substitute.
4. The **exact prompt** is the literal text given to the executor. It must name the Linear issue, forbid PRD-wide scope expansion, name authorized external writes, and point at this ticket's SDD/TDD/DoD.
5. Verification commands are executed by an **evidence actor**: `agent`, `ci`, or `human`. A check the assigned executor cannot run is `not run`, never `passed`.
6. UI-visible outcomes require **render proof** (desktop and mobile screenshots plus a clean console), not HTTP 200 or unit tests alone.
7. Pick the executor that can actually prove the outcome. Do not assign Grok Build a ticket whose proof lives only on the user's laptop, and do not assign a local TUI a ticket whose user can only see an in-browser preview.
8. **Two-axis authority.** The PRD and approved decisions govern product behavior; the frozen ticket governs the current execution assignment and may narrow, never override, those sources. Do not write TUI-local TODO/PLAN/NOTES/recap files or expand `AGENTS.md`/`CLAUDE.md`. Any executor must continue the same issue from the ticket + revision-pinned linked files.
9. **Retrieval is explicit and optional.** `execution.retrieval_mode: direct-links` uses only the frozen ticket and its revision-pinned linked artifacts; `shared-graph` queries the owner-downselected graph for cited facts only. The graph is retrieval, never authority. Do not treat Claude memory, Codex recap, or Cursor memories as the graph. In shared-graph mode an unreachable graph is a preparation failure — stop; do not invent a private store. A direct-links program must never fail merely because no graph exists.

---

## Profile: `grok-build`

Grok Build is an **isolated Linux app-builder sandbox**. The product user is in the Grok chat UI and can only chat and watch a **live preview**. They have no shell, no local checkout, and no way to run the ticket's commands. The agent is the only operator.

### Fit

| Assign when | Do not assign when |
|-------------|--------------------|
| The outcome is a previewable web/product slice | Proof requires the user's local machine, Docker desktop, or a private VPN |
| Vertical UI + API + tests can ship inside the sandbox | Native iOS/Android toolchains, air-gapped networks, or corp-SSH-only repos |
| Skills, browser QA, and production-build smoke exist for the change | The ticket is a parent/planning container or an unbounded research spike |
| External writes (GitHub PR, Linear) are explicitly authorized | The ticket needs Linear/GitHub writes that are not in `authorized_external_writes` |

### Runtime contract

- **User**: chat + live preview only. Never ask them to open localhost, run a command, paste logs, or QA a blank screen.
- **Workspace**: isolated Linux, Node 22. Bind the preview on `0.0.0.0:8080`. Own `startup.sh` as the revive contract.
- **Default stack** (App Builder): TanStack Start, React 19, Tailwind v4, Radix/shadcn, zustand, zod. Postgres and Better Auth are **opt-in**.
- **Auth/database**: OFF unless the ticket's approved source IDs explicitly require accounts, per-user data, or durable shared data. A high score in `localStorage` is not a reason to add auth.
- **Deploy target**: Vercel. No runtime filesystem writes, no server-only Node APIs at import time, no `.env` files, no secrets in the workspace snapshot.
- **Language to the user**: product terms. Ports, paths, container names, and tool names are noise unless they asked.

### Skills (load before first edit)

Grok Build skills live under `.grok/skills/<name>/SKILL.md`. Name them in load order on the ticket. Common routing:

| Ticket surface | Skills |
|----------------|--------|
| Any DOM / overlay UI | `design-ui` |
| Game / canvas / 3D | `building-games` (plus `design-ui` for chrome) |
| WASD / vehicle / flight | `controls` before any movement code |
| Accounts / per-user data | `auth` |
| Durable shared Postgres | `neon` |
| Viewer Google/Microsoft/Notion data | `app-data` |
| Share card / brand assets | `og` (subagent, not on the critical path) |
| xAI API calls | `xai-api` |
| Generated sprites / maps | `generate2dsprite` / `generate2dmap` only when those tools are listed |

If image-generation tools are not listed, ship CSS/SVG/canvas/WebGL art. Do not invent missing `imagine_*` calls.

### Verification this harness can prove

The agent MUST run these itself before claiming done:

| Check | How | Fail if |
|-------|-----|---------|
| Types / build | `npm run typecheck` and `npm run build` | Either non-zero |
| Dev render | Browser smoke on the live preview, desktop **and** mobile (~390×844) | Blank/white page, overflow, uncaught console errors |
| Visual inspect | Agent reads both screenshots | Unreadable contrast, overlap, missing chrome |
| Interaction | `agent-browser` (or equivalent) for click/type/key flows | Scenario not observed |
| Production render | Built output smoke vs the dev baseline | MIME/`text/html` module failure, visual divergence |
| Movement games | A = left, D = right while moving forward | Inverted steering |

A 200 from curl is not render proof. Dev can pass while the production build is blank — both are required.

### Parallelism

Establish the shared contract (routes, data types, tokens, layout shell) **before** parallel writes. Child agents get disjoint write sets. They must not invent a competing schema, API, folder layout, or visual system.

### Communication and external writes

- Do not tell the user to verify anything they cannot see in the preview.
- Do not create GitHub PRs, Linear issues, deploys, or other external writes unless `authorized_external_writes` lists them.
- Completion language is user-facing product behavior plus what to try in the preview. Keep sandbox plumbing out of the user-visible summary.

### Default model roles

```yaml
grok-build:
  implementer: xai.grok-4.5        # Grok Build coding agent
  verifier: fresh-context          # independence per risk policy, not a weaker tier
  auditor: independent-vendor      # strict only, when policy requires
```

Grok Build may implement and self-check locally, but a ticket with `role: implementer` is not done until the named verifier accepts the evidence pack in §14.

---

## Profile: `claude-code`

Local or cloud TUI over a checkout the operator can see. The user is typically a developer with a terminal.

- **Assign when** the work needs broad repo surgery, local toolchains, or Claude-native skills/hooks the sandbox does not have.
- **Skills**: Claude `SKILL.md` packs named on the ticket, loaded before first edit.
- **Proof**: ticket commands from the declared repository root. Render proof still required for UI.
- **Do not** assume a live product preview the product user can see. If the only consumer is a Grok chat viewer, prefer `grok-build`.
- **External writes**: still gated by `authorized_external_writes`.

---

## Profile: `codex`

OpenAI Codex CLI (or Codex-in-IDE) over a checkout.

- **Assign when** the operator wants Codex to implement one approved issue with GPT-5.6-class coding models.
- **Prompt shape**: goal, linked contracts, SDD/TDD, exact verification, DoD. Do not dump the full PRD.
- **Proof**: ticket commands from the repository root; CI evidence when a check cannot run locally.
- **AGENTS.md**: keep repository-wide rules short; keep the ticket specific.
- **Do not** treat Codex as Linear-sync. Generation of the ticket pack is a different stage from implementation.

---

## Profile: `cursor`

IDE agent over a local workspace.

- **Assign when** a human is pair-operating in the editor and can accept diffs interactively.
- **Skills**: Cursor rules / project instructions named on the ticket.
- **Proof**: same TDD/verification contract. Interactive acceptance is not a substitute for RED/GREEN evidence.
- **Risk**: silent extra edits. The write set on the ticket is binding.

---

## Profile: `pi`

Lightweight TUI over a local checkout, only if the owner downselected and installed it.

- **Assign when** Pi is in `FACTORY.md` and the proof is local-command based.
- **Do not** assume Grok preview, Claude hooks, or Codex effort knobs.
- **Proof**: the ticket's exact commands. Render proof still required for UI.
- **Skills/hooks/memory**: only those listed in the downselect and actually present.

---

## Profile: `human`

A person executes the ticket.

- **Assign when** the work is judgment, access-gated, irreversible, or outside every agent harness (vendor console, legal, production data, hardware).
- **exact_prompt** becomes the operator checklist.
- **Proof**: the same evidence pack. "I did it" is not evidence.

---

## Choosing an executor

```text
Is the outcome a previewable web slice for a chat-only user?
  yes -> grok-build
Does proof require the operator's local toolchain or private network?
  yes -> claude-code | codex | cursor
Is the work irreversible, access-gated, or judgment-only?
  yes -> human
Is the owner-approved TUI Pi, and is it installed?
  yes -> pi
Is this a parent/planning issue?
  yes -> executor: none
```

If two executors could work, pick the one that can produce the **strongest evidence** for the acceptance scenarios. Record the choice and the rejected alternative in the ticket's execution notes.

---

## Exact prompt skeleton

Copy this into `execution.exact_prompt` and replace the brackets. Delete unused sentences.

```text
Implement approved Linear issue <TEAM-123> using only its stated scope and linked contracts.
Executor: <grok-build|claude-code|codex|cursor|pi|human>. Model: <vendor.model>. Role: implementer.
Load skills in this order before any edit: <skill-1>, <skill-2>.
Retrieval mode: <direct-links|shared-graph>. direct-links: use only this frozen ticket and its revision-pinned linked artifacts. shared-graph: query the owner-downselected graph for cited facts only; unreachable graph = stop (preparation failure). Do not paste the full PRD in either mode.
Load ticket addenda only when listed (`required` first; `on-demand` when cited).
Do not create TUI-local TODO/PLAN/NOTES files or expand AGENTS.md/CLAUDE.md. The PRD and approved decisions govern behavior; this frozen ticket governs the execution assignment; retrieval is never authority.
Follow the ticket SDD contract and TDD RED → GREEN → REFACTOR sequence.
Run the exact verification commands as the agent evidence actor.
For UI-visible behavior, capture desktop and mobile render proof and inspect both screenshots.
Do not expand scope from the PRD. Do not edit protected paths. Do not weaken acceptance criteria.
Authorized external writes: <none|github-pr|linear-comment>.
Stop and report if a blocking decision, missing skill, unreachable shared graph (shared-graph mode only), unresolved required capability, conflicting source, or failed invariant appears.
Return the required completion report and §14 results-proven analysis. Do not close the issue yourself.
```

Verifier prompt skeleton:

```text
Verify approved Linear issue <TEAM-123> as an independent <verifier>.
Use only the ticket, linked contracts, diff, evidence pack, and (in shared-graph mode) the graph facts the ticket cites.
Confirm RED was for the intended reason, GREEN/regression/NFR passed, render proof matches the scenarios, and the diff stays inside the write set.
Do not implement. Do not write TUI-local notes. Accept or reject with the exact failing gate.
```
