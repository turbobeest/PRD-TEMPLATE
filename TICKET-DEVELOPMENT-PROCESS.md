# Ticket Development Process

This is the factory process that sits **next to** the PRD, not inside it.

- The PRD (`PRD-TEMPLATE.md`) is the product and system specification.
- The factory (`FACTORY.md`, copied from `FACTORY.example.md`) is the user-chosen orchestrator, issue tracker, and owner-authorized resource downselect.
- Harness prep tickets prove that factory before any product ticket runs.
- Development tickets (`LINEAR-TICKET-TEMPLATE.md`) are deterministic execution units.
- The orchestrator keeps the *set* of tickets honest as reality changes. Each currently assigned ticket stays frozen until an explicit replan.

The list of tickets is allowed to be non-deterministic over time. A ticket that is in progress is not.

---

## 0. First-class rule — two-axis authority; graph is shared retrieval

This is the interoperability rule. It applies to every TUI.

### Two-axis authority

| Axis | Order | Ticket may |
|------|-------|------------|
| **Behavior** | decisions → PRD → versioned contracts | Narrow, never override |
| **Execution** | frozen ticket → revision-pinned links and addenda | Govern the current assignment |
| **Retrieval** | shared knowledge graph / index | Never become authority |

Suggested wording everywhere: *The PRD and approved decisions govern product behavior. The frozen ticket governs the current execution assignment and may narrow, but never override, those sources.* The graph is how every TUI minimizes context. It is not a second backlog.

**HARNESS vs executor.** HARNESS (uppercase product) is the cockpit. `execution.executor` is the worker TUI on one ticket. `HARNESS-001…006` are factory/executor-enablement ids. FACTORY.md is the owner-approved **join** of SOFTWARE and the chosen executors — not a fourth company product.

| Layer | Job | Must not |
|-------|-----|----------|
| **Ticket + linked files + addenda** | Frozen execution envelope: assignment, tests, write set, exact prompt, and close | Live in a TUI-only note |
| **Ticket addenda** | Yellow-zone depth (physics, long schemas, eval sets) listed on the ticket, versioned in git, embedded on the tracker | A parallel plan or a dumping ground that should have been a split |
| **Shared knowledge graph** | TUI-neutral index over code, PRD, tickets, contracts, **addenda** — **minimize context** for every TUI | Become a second backlog or a Claude-only / Codex-only memory |
| **`AGENTS.md` / `CLAUDE.md`** | Short working agreement, kept in lockstep | Grow into a plan, TODO list, or TUI-specific diary |

Forbidden during implementation: `TODO.md`, `TASKS.md`, `PLAN.md`, `NOTES.md`, recap dumps, expanding `AGENTS.md`/`CLAUDE.md`, or any other parallel task list a second TUI cannot see.

Required: honor the ticket's `retrieval_mode`. In `shared-graph` mode, query the downselected graph for cited facts instead of pasting the full PRD; if that graph is unreachable from the assigned executor, that is a **preparation failure**, not permission to start a private notebook. In `direct-links` mode, use only the frozen ticket and its revision-pinned linked artifacts — a direct-links program never fails merely because no graph exists. If graph and ticket conflict, **stop** — ticket + linked files win; report the conflict.

Complex slices (physics, safety, money, irreversible migration) name **multiple frontier verifiers** on the same ticket. All must accept. The ticket still holds the context; the extra models do not keep extra notes.

### Context budget and addenda

Keep the ticket body the assignment. When the body would cross into inefficient context (yellow), attach a markdown addendum instead of stuffing the ticket or opening a TUI notebook.

| Budget | Do this |
|--------|---------|
| `green` | Ticket + required links only |
| `yellow` | `source.addenda[]` with `load: on-demand` (or `required` if the implementer cannot start without it). Canonical file in git. Tracker embed = collapsed `<details>` or attachment |
| `red` | Split into two tickets. An addendum is not a novel |

Load order for an implementer: ticket body → `load: required` addenda → graph retrieval for cited IDs → `load: on-demand` addenda only when the ticket cites them. Never ingest sibling tickets or the full PRD.

```mermaid
flowchart TD
  prd[Approved PRD] --> orch[User selects orchestrator]
  orch --> catalog[Refresh resource catalog]
  catalog --> down[Owner downselect]
  down --> prep[Harness-prep tickets]
  prep --> wave[Prep evidence accepted]
  wave --> author[Orchestrator authors development tickets]
  author --> review[Human review of ticket pack]
  review --> track[Sync to Linear / Jira / GitHub / markdown]
  track --> impl[Implementer runs one ticket]
  impl --> verify[Independent verifier]
  verify --> replan[Orchestrator replans backlog]
  replan --> author
  replan --> impl
```

Do not start product implementation tickets until harness-prep tickets in §4 have passed.

---

## 1. What this process is for

Use it when a coding TUI will drive delivery from an approved PRD: Claude Code, Codex, Grok Build, Cursor, Pi, or a human orchestrator.

It answers questions the PRD must not answer:

| Question | Lives in |
|----------|----------|
| What are we building? | PRD |
| Who is the driving TUI/model for the program? | `FACTORY.md` orchestrator |
| What resources *could* we use? | `RESOURCE-CATALOG.md` |
| What is this codebase owner allowing *this* program to use? | `FACTORY.md` downselect |
| Is the factory actually ready? | Harness-prep tickets |
| How does *this* outcome get built and proven? | One development ticket + linked files |
| How do TUIs share facts without stuffing prompts? | Shared knowledge graph (retrieval) |
| Is yesterday's backlog still true? | Replan protocol in §7 |

---

## 2. Roles

Keep these distinct. Collapsing them is how factories start rubber-stamping themselves.

| Role | Who | Authority | Must not |
|------|-----|-----------|----------|
| **Owner** | Human accountable for the product | Chooses orchestrator, approves downselect, **closes tickets** (or authorizes automation), accepts scope changes | Delegate irreversible calls to a model |
| **Orchestrator** | One TUI + model, user-defined | Decompose, assign executor/model/skills, schedule parallel vs sequential, replan backlog | Implement every ticket; silently rewrite in-progress work; **mark done** |
| **Implementer** | Ticket-assigned executor + model | Execute one approved issue inside its write set | Close the issue; expand from the full PRD |
| **Verifier** | Fresh context; risk-based identity (see §6.1) | Accept or reject the evidence pack | Implement the same ticket; close it |
| **Auditor** | Optional independent pass | Sample tickets, factory drift, cost, security | Be the orchestrator of record |

The orchestrator is the driving force of development. It is not automatically the implementer. Same-TUI orchestrator+implementer is allowed for calibration and `lite` work **if** the verifier is a fresh independent context. `strict` work requires a separate execution identity/context.

---

## 3. Orchestrator selection

This is a **user decision**, recorded once per program in `FACTORY.md`. It can change, but changing it is a harness-prep ticket, not a comment.

```yaml
orchestrator:
  tui: grok-build | claude-code | codex | cursor | pi | human
  model: "<vendor.model>"
  chosen_by: "<owner>"
  chosen_on: YYYY-MM-DD
  rationale: "<why this TUI can drive this program>"
  issue_tracker: linear | jira | github-issues | markdown
  authorized_external_writes: ["none"]
```

Choose the orchestrator that can **see the work and write the graph**, not the one that is best at a single coding slice.

| Orchestrator | Good driving force when | Poor driving force when |
|--------------|-------------------------|-------------------------|
| `grok-build` | Previewable web product; owner lives in Grok chat; GitHub is the write channel | Need Linear/Jira API, local Docker, air-gap, or native toolchains |
| `claude-code` | Local checkout, Claude skills/hooks, broad repo surgery | The only user is a chat+preview viewer with no terminal |
| `codex` | Codex CLI over a repo; strong single-issue implementation | Treating Codex as the issue tracker |
| `cursor` | Human pair-operating in the IDE | Unattended factory; silent extra edits |
| `pi` | Lightweight TUI in the downselect | It is not installed or not owner-approved |
| `human` | Judgment-heavy, regulated, or first factory on a new stack | You want unattended throughput |

Record rejected orchestrators and why. Do not let the implementer of the first ticket become the orchestrator by accident.

---

## 4. Three resource layers

This is the anti-overkill rule. Do not paste the universe into every ticket.

```text
RESOURCE-CATALOG.md     universe of known SOTA capabilities (living)
        ↓ owner downselect
FACTORY.md              what this program is allowed to use
        ↓ orchestrator assignment
one ticket              what THIS outcome actually uses
```

### 4.1 Catalog — universe

`RESOURCE-CATALOG.md` is researched, dated, and constantly updated. It is **not** permission to use a thing.

Every entry has: `id`, `class`, `name`, `provider`, `capability`, `cost_class`, `works_in_tuis`, `last_verified`, `status` (`available` / `deprecated` / `blocked`), `notes`.

Classes:

| Class | Examples |
|-------|----------|
| `tui` | claude-code, codex, grok-build, cursor, pi |
| `model` | frontier / balanced / economy / local-oss |
| `skill` | design-ui, security-review, a SKILL.md pack |
| `hook` | SessionStart, PreToolUse, Stop — Claude-native; others may have no equivalent |
| `memory` | repo knowledge graph, session memory, none |
| `compute` | Grok sandbox, local GPU, CI runners, cloud VM |
| `network` | cloud-default, commercial-mixed, local-llm-primary, strict-airgap |
| `tracker` | linear, jira, github-issues, markdown pack |
| `third_party` | browser QA, scanners, eval hosts, design tools |

If `last_verified` is older than 90 days, the orchestrator must refresh that row before downselecting it. Stale catalog rows are not assignable.

### 4.2 Downselect — owner permission

The owner marks a subset `approved` for this program. Everything else is `blocked` or simply absent.

Downselect is how a codebase owner limits blast radius: no production deploys, no Linear writes, no paid frontier models, no network, no memory system, etc.

A ticket MAY only assign resources that are approved in `FACTORY.md`. Assigning a catalog entry that was not downselected is a stop condition.

### 4.3 Assignment — ticket subset

The ticket names the mix it needs. Most tickets need a TUI, a model, a prompt, tests, and a DoD. Many do not need hooks, memory, GPU, or a third-party eval host. **Omit with `n/a — <reason>`.** Do not fill fields for theater.

---

### 4.4 Capability vocabulary and resolution

Tickets declare **what proof requires** with `execution.required_capabilities`; the owner proves **who provides it** in `FACTORY.md` `capability_resolution`. The vocabulary is small on purpose — it expresses proof and blast radius, not incidental implementation detail:

```text
repository.read   repository.write   shell.execute      preview.live
browser.desktop   browser.mobile     production-build-smoke
tracker.read      tracker.write      network.public     network.private
secrets.read      ci.execute         graph.query
```

(`repository.read-write` is a deprecated alias for `repository.read` + `repository.write`; validators warn on it.)

Catalog rows MAY advertise `provides: [<capability ids>]` as research. Advertisement is not permission and not proof. The owner-approved resolution in `FACTORY.md` maps each capability to a downselected resource id, the executor(s) that can use it, the harness-prep evidence that proved it, and any restriction:

```yaml
capability_resolution:
  - capability: preview.live
    resource: RES-compute-grok-sandbox
    executor: [grok-build]
    proof: HARNESS-004
    restriction: none
```

`validate_ticket_pack.py` fails an executable ticket when a required capability is unresolved, its provider is not downselected (or blocked), the assigned executor is not listed for it, or its preparation evidence is missing or failed.

## 5. Harness-prep tickets

Harness prep is a **blocking wave** before product tickets. Use `HARNESS-PREP-TICKET-TEMPLATE.md`. These tickets produce evidence that the factory works, not product behavior.

Default set. Delete any that are truly n/a; do not invent extra ones.

| Temp ID | Outcome | Evidence |
|---------|---------|----------|
| HARNESS-001 | Orchestrator chosen and recorded in `FACTORY.md` | YAML filled; rejected alternatives listed |
| HARNESS-002 | Catalog refreshed; downselect approved by owner | Catalog dates current; blocked list explicit |
| HARNESS-003 | Approved skills/hooks load; **shared graph reachable** from each downselected TUI | Each named skill opened; graph query succeeds or `none` is justified; missing = fail |
| HARNESS-004 | Compute + network proven for the downselect | Command that ran where it will run |
| HARNESS-005 | Issue tracker project/board exists or markdown pack path agreed | Tracker id or `work/ticket-pack/` |
| HARNESS-006 | Calibration executed end-to-end | **Stage A:** synthetic plumbing (`examples/TKT-EXAMPLE.md`). **Stage B:** first representative *real* product slice. Both through implementer + verifier |

HARNESS-006 prevents a beautiful YAML factory that cannot ship a note to a list. Stage A may be synthetic. **Do not scale the product ticket pack until Stage B passes.** If either stage fails, fix the factory.

`validate_ticket_pack.py` fails when `FACTORY.md` `prep.status` is `accepted` but any listed HARNESS ticket is missing, failed, or unaccepted.

All product implementation tickets are `blocked by` the prep wave. Parent FR tickets may exist as planning containers; they are not executable until prep is green.

---

## 6. Authoring development tickets

The orchestrator authors the pack. A human reviews it. Tracker writes stay external and authorized.

### 6.1 Intensity bands

Not every ticket needs the full SDD/TDD/execution cathedral. Pick a band. Escalate; do not start at max.

| Band | Use for | Required | Verifier |
|------|---------|----------|----------|
| `lite` | Docs, copy, obvious bug, mechanical rename | Outcome, write set, one verification command, DoD, executor assignment | Optional by policy |
| `standard` | Default vertical slice | Full `LINEAR-TICKET-TEMPLATE.md` minus unused `n/a` fields | Fresh `execution_context_id`; same family permitted |
| `strict` | Auth, data lifecycle, payments, secrets, public contract, irreversible migration, eval/LLM | Standard + independent auditor + rollout/rollback proof | Separate executor identity/context; prefer different family/vendor + auditor |

`validate_ticket.py` **branches by intensity**. A lite ticket must not be failed for missing the SDD cathedral. `capability_tier` is cost/quality, not independence. If the orchestrator cannot justify `strict`, it is `standard`; if it cannot justify `standard`, it is `lite`.

### 6.2 Prescription mix

Each development ticket is strategically prescribed from the downselect. Fields the orchestrator must consider, and may mark `n/a`:

| Field | Always? | Notes |
|-------|---------|-------|
| Issue tracker + id | yes | linear / jira / github-issues / markdown |
| Intensity | yes | lite / standard / strict |
| Executor | yes (except parents) | Must be able to *prove* the outcome |
| Model + capability tier | yes | Pin `vendor.model` at assignment time; tier is cost/quality, not independence |
| Effort / latency / token budget | if the TUI has the knob | Codex/Claude effort; Grok Build often `n/a` |
| Skills, in load order | if the surface has a skill | Stop if missing |
| Hooks | only if that TUI has them | Do not assign a Claude Stop hook to Codex |
| Retrieval mode | yes | `direct-links` or `shared-graph`. Shared graph must be owner-downselected and prep-proven. **Never** a TUI-local notebook |
| Exact prompt | yes | Literal; do not paraphrase at runtime |
| Tests + exact commands + evidence actor | yes for standard/strict | lite: at least one command |
| Parallel vs sequential placement | yes | Write-set disjointness, not vibes |
| Definition of done + close qualifications | yes | Implementer cannot self-close |
| Verifier | standard/strict | Risk-based independence: fresh context (standard); separate identity, prefer different family/vendor (strict) |

Some tickets will need something **beyond** this list (device farm, licensed dataset, human legal review). Add a named extra resource from the catalog. Do not invent an unofficial side channel.

### 6.3 Parallel vs sequential

The orchestrator must publish a **wave schedule**, not only blocked-by links.

1. Shared contract first: schema, routes, tokens, layout shell, public interfaces.
2. A wave is a set of tickets whose write sets do not overlap and whose shared interfaces are already versioned.
3. Two tickets that touch the same file are sequential, even if they feel independent.
4. Parent/sub-issue is containment, not ordering. Ordering is `blocked by`.
5. Grok Build subagents follow the same rule: disjoint surfaces after the contract exists.

Put the wave map in the ticket-pack README:

```text
Wave 0  HARNESS-001..006
Wave 1  TKT-FR001-01          # shared notes schema + home route
Wave 2  TKT-FR001-02 || TKT-FR002-01   # parallel-safe
Wave 3  TKT-FR001-03          # blocked by 02
```

### 6.4 Tracker adapters

The contract is tracker-neutral. Linear is the default in the templates because of hierarchy + blocking relations. Substitutions:

| Tracker | Containment | Sequencing | External write |
|---------|-------------|------------|----------------|
| Linear | parent/sub-issue | blocked by / blocks | Linear API / UI |
| Jira | epic / parent | issue links / "is blocked by" | Jira API / UI |
| GitHub Issues | issue + task list or sub-issues | blocking text in body until native links exist | GitHub API |
| Markdown pack | directory + README graph | `blocked_by` in YAML | none (pack is the tracker) |

Generation and review happen in markdown first. Creating issues is an authorized external write. Corp-SSH / air-gap programs stay on the markdown pack.

---

## 7. Living backlog — replan protocol

This is the part that makes the strategy true instead of waterfall-with-YAML.

After each merged implementation ticket, and on any finding that invalidates an assumption, the **orchestrator re-reads the backlog**.

Allowed:

- Rewrite **backlog** tickets (not started) when code, tests, or decisions made a prescription wrong
- Split or drop backlog tickets that are now redundant
- Add discovery tickets when a new unknown blocks safe work
- Propose intensity changes (`lite` ↔ `standard` ↔ `strict`) with a reason
- Reassign executor/model/skills when the downselect or a failed calibration says the original mix cannot prove the outcome

Forbidden without owner approval:

- Rewrite an **in-progress** ticket's outcome, write set, or acceptance criteria
- Reopen **done** work except via a new ticket (regression / follow-up)
- Expand product scope that is not in the PRD (that is a PRD amendment)
- Spend new recurring cost, touch secrets/production data, or break a public contract
- Tracker writes not in `authorized_external_writes`

In-progress freeze: the implementer keeps executing the frozen ticket. If the ticket is now wrong, the orchestrator **cancels** it (status: cancelled, reason, replacement id) rather than editing it underfoot.

Replan output, every cycle:

```text
work/replan/<date>-<ticket-id>.md
  finding: <what changed>
  tickets_rewritten: [ids]
  tickets_cancelled: [ids]
  tickets_added: [ids]
  in_progress_untouched: [ids]
  owner_approvals_needed: [items or none]
```

If the orchestrator notices a backlog ticket is still authored for a world that no longer exists and does nothing, that is a process defect.

### 7.1 Drift by ticket state

A digest or revision mismatch between the canonical Markdown, the tracker copy, or a pinned artifact is **drift**. The response depends on the ticket's lifecycle state — silent edits are never one of the options:

| State at drift detection | Response |
|--------------------------|----------|
| `draft` / backlog | Revise the ticket, record the change in its history, re-synchronize |
| `frozen` / in-progress | **Cancel-and-replace**: status `cancelled`, reason, `replaced_by` id; never edit the envelope underfoot |
| `verifier-accepted` / `closed` | Immutable. Create a follow-up or regression ticket |
| `cancelled` | Retain the cancellation reason and replacement id permanently |

Use `examples/replan/TEMPLATE.md` for the record.

---

## 8. Close qualifications

A ticket may be closed only when **all** of these are true:

1. Intensity-appropriate DoD checkboxes are checked from artifacts, not memory
2. Every required check is `passed` or `not run` with owner + disposition
3. Diff ⊆ allowed write set
4. Named verifier(s) accepted (lite: policy may skip an independent model)
5. No unauthorized external writes
6. Orchestrator has run the replan step for this close (or recorded `n/a — last ticket in wave`)
7. `closure.actor` (`owner` or `authorized-automation`) performs the close

The implementer never closes. The verifier never implements and never closes. The orchestrator never treats "the model said it was done" as close. The orchestrator must not mark done.

---

## 9. Overkill test

Before authoring a field onto a ticket, ask:

1. Does this change *behavior, proof, or blast radius*? If no, omit.
2. Is this resource in the downselect? If no, stop or add a prep ticket.
3. Can the assigned TUI actually use this knob? If no, `n/a`.
4. Would a competent implementer do the same thing without the field? If yes, it is ceremony — omit unless strict.

A 40-ticket pack where every ticket has the same 30-line execution block is a failed downselect, not a rigorous factory.

---

## 10. Semantic pack validator

Structural shape (`validate_ticket.py`) is not enough. Before tracker sync, run:

```bash
python scripts/validate_ticket_pack.py work/ticket-pack --factory FACTORY.md
```

It fails the pack when:

1. Factory `prep.status` is not accepted, a listed HARNESS ticket is missing, or an executable product ticket cannot reach a `HARNESS-*` node through `blocked_by`
2. A ticket `catalog_ids` entry is missing from `FACTORY.md` `downselect.catalog_ids`, or is listed as blocked
3. Two product tickets in the same **wave** have overlapping write-set globs
4. `blocked_by` contains a cycle
5. A `required_capabilities` entry is unresolved in `capability_resolution`, resolved to a resource outside the downselect, resolved only for a different executor, or backed by missing/failed preparation evidence
6. A `retrieval_mode: shared-graph` ticket exists but the factory downselects no graph

Per-ticket envelope depth is stage-aware in `validate_ticket.py` (`--stage draft|sync|execute|close`): draft is permissive and reports; sync requires freeze/closure blocks and concrete intensity/executor/retrieval values; execute requires `freeze.status: frozen` plus the revision pins and a literal exact prompt; close additionally requires a valid `closure.actor` and intensity-appropriate `closure.requires`. Invalid intensity values fail at every stage instead of silently defaulting to `standard`.

Calibration pack: `examples/ticket-pack`. Replan record: `examples/replan/TEMPLATE.md`.

This still will not catch a vague outcome or a horizontal “build the API” slice. Humans review those.

---

## 11. Process checklist

### Before any product ticket

- [ ] PRD approved (architect audit + Appendix B)
- [ ] Owner chose orchestrator; `FACTORY.md` recorded
- [ ] Catalog refreshed; downselect approved
- [ ] HARNESS-001..006 evidence accepted
- [ ] Calibration slice proved the factory can implement + verify

### Each development ticket

- [ ] Intensity chosen and justified
- [ ] Mix is a subset of the downselect
- [ ] Parallel/sequential placement is explicit
- [ ] Exact prompt is literal and scoped to one issue
- [ ] Unused prescription fields are `n/a — reason`, not copied theater
- [ ] Verifier independence matches the intensity policy (fresh context / separate identity), not a weaker tier

### Each close

- [ ] Evidence pack filled
- [ ] Verifier accepted
- [ ] Orchestrator replanned the backlog
- [ ] In-progress tickets left frozen
