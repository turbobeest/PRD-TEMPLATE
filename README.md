# PRD → Factory → Tickets

A portable architecture for specifying a product once, then driving implementation with an owner-chosen **orchestrator**, an authorized **harness**, and **deterministic tickets** that stay honest as the code changes.

This repository is not an app. It is the contract between:

1. a comprehensive Product Requirements Document
2. the factory that will build from it (TUI, models, skills, compute, tracker)
3. the Linear / Jira / GitHub / markdown tickets a coding agent actually receives

It is designed so Claude Code, Codex, Grok Build, Cursor, Pi, or a human can all play **orchestrator** or **implementer** without the PRD becoming a vendor prompt dump.

**Status.** v3.2.2 is on `main` (`v3.2.2`). The 14-section PRD audit is frozen. Factory process is additive. Next: Codex and Claude Code adjudication of this architecture.

---

## Thesis

The PRD is the product. The factory is a user choice. A ticket is one frozen, provable outcome.

- Handing the full PRD to an implementation model is how scope explodes.
- Naming a TUI without proving it can produce evidence is how factories fake rigor.
- Writing forty identical max-prescription tickets is ceremony, not control.
- Never replanning the backlog is waterfall with extra YAML.
- Rewriting in-progress tickets underfoot is chaos.

The list of tickets may change. **The ticket currently being executed may not**, except by cancel-and-replace.

### First-class rule

**The ticket is ground truth. The shared knowledge graph is shared retrieval. TUI-local notes are forbidden.**

- Linear / Jira / GitHub / markdown issue **plus the files it links** hold the assignment, tests, prompt, and close. Any TUI can continue the same issue.
- **Yellow-zone depth** (physics, long schemas, eval sets) goes in versioned **addenda** listed on the ticket, embedded as collapsed details/attachments on the tracker — not stuffed into the body, not a TUI notebook. Red zone: split the ticket.
- A TUI-neutral knowledge graph indexes code, PRD, tickets, contracts, and addenda so every TUI **minimizes context** instead of pasting the full PRD.
- `AGENTS.md` and `CLAUDE.md` stay short and in lockstep. They are not notebooks.
- Do not create `TODO.md`, `PLAN.md`, `NOTES.md`, recap dumps, or TUI-only memory. If graph and ticket conflict, stop — ticket wins.
- Hard slices may name **multiple frontier verifiers** on that same ticket. They inspect the ticket + diff + evidence, not a private chat.

```text
Approved PRD
    │
    ▼
Owner picks ORCHESTRATOR          ← driving TUI + model (user-defined)
    │
    ▼
Refresh RESOURCE CATALOG          ← living SOTA universe (not permission)
    │
    ▼
Owner DOWNSELECT                  ← FACTORY.md, blast-radius limit
    │
    ▼
Harness-prep tickets              ← prove the factory, including calibration
    │
    ▼
Orchestrator authors ticket pack  ← intensity + waves + exact prompts
    │
    ▼
Human review + semantic pack gate
    │
    ▼
Sync to Linear / Jira / GitHub / markdown
    │
    ▼
Implementer runs ONE frozen ticket
    │
    ▼
Independent verifier accepts evidence
    │
    ▼
Orchestrator REPLANS the backlog  ← living tickets
```

---

## Who this is for

| You | Use this |
|-----|----------|
| Product / tech lead writing a serious PRD | `PRD-TEMPLATE.md` |
| Owner choosing “what drives development” | `FACTORY.example.md` + process §3 |
| Orchestrator TUI decomposing work | `TICKET-DEVELOPMENT-PROCESS.md` |
| Implementer TUI executing one issue | `LINEAR-TICKET-TEMPLATE.md` + `HARNESS-PROFILES.md` |
| Someone closing a ticket | §14 results-proven analysis + independent verifier |
| CI / another agent checking the pack | `scripts/validate_*.py` |

If you want a weekend clone of a toy app, this is too much. If you want multiple TUIs to build the same product without drifting, this is the point.

---

## Where this sits (PRODUCT, SOFTWARE, HARNESS)

This repository is the **SOFTWARE** contract. That is the impetus for how the PRD is authored: comprehensive enough to be the product, decomposed enough that any TUI can execute one frozen ticket, portable enough that the driving TUI can change.

It is one of three layers. They are separate products. **This repo is not the other two.**

| Layer | Question it answers | Lives here? |
|-------|---------------------|-------------|
| **PRODUCT** | What should exist, and is it worth building? Discovery, idea validation, BMC, operational views, pitch, finances | No. Its output is an approved problem/scope that *feeds* the PRD |
| **SOFTWARE** | What exactly will we build, with which factory, and which tickets? 14-section PRD + downselect + harness prep + living tickets | **Yes. This repository.** |
| **HARNESS** | Which TUI/model is the cockpit that drives the others on a given program? | No. It *consumes* `FACTORY.md` and the ticket pack |

Why the PRD is written this way, given that split:

1. **PRODUCT must not leak into tickets.** Discovery artifacts are not execution units. Building the wrong thing with SDD/TDD is still the wrong thing.
2. **SOFTWARE must not choose a vendor.** If the PRD named Claude vs Codex vs Grok Build, it would stop being a product spec and become a prompt dump. Orchestrator and harness are factory choices, recorded after the PRD is approved.
3. **HARNESS must not own the spec.** If each TUI kept its own notes, TODO lists, and memory, tickets would not be interoperable. The ticket + linked files + listed addenda are ground truth; a TUI-neutral graph minimizes context; `AGENTS.md` / `CLAUDE.md` stay short.
4. **The factory sits between SOFTWARE and HARNESS.** Owner picks the orchestrator, downselects resources, proves the harness (HARNESS-001…006), then the orchestrator authors tickets. Swap the cockpit later without rewriting the PRD.

Words in this repo mean the layers above, not a company brand. Company products, if any, live in their own repositories.

---

## Artifact map

| File | Layer | Job |
|------|-------|-----|
| [`PRD-TEMPLATE.md`](PRD-TEMPLATE.md) | SOFTWARE spec | 14-section architect-audit PRD + appendices B–D |
| [`TICKET-DEVELOPMENT-PROCESS.md`](TICKET-DEVELOPMENT-PROCESS.md) | Factory process | Orchestrator, catalog, prep, intensity, replan |
| [`FACTORY.example.md`](FACTORY.example.md) | Program record | Copy to `FACTORY.md`: driving TUI + downselect |
| [`RESOURCE-CATALOG.example.md`](RESOURCE-CATALOG.example.md) | Universe | Dated SOTA capabilities. Not permission. |
| [`HARNESS-PROFILES.md`](HARNESS-PROFILES.md) | TUI runtime | What Grok Build / Claude / Codex / Cursor / Pi / human can *prove* |
| [`HARNESS-PREP-TICKET-TEMPLATE.md`](HARNESS-PREP-TICKET-TEMPLATE.md) | Prep tickets | Factory-enabling work that blocks product tickets |
| [`LINEAR-TICKET-TEMPLATE.md`](LINEAR-TICKET-TEMPLATE.md) | Dev tickets | SDD + TDD + execution assignment + results-proven close |
| [`AGENTS.example.md`](AGENTS.example.md) | Repo overlay | Short: tickets are ground truth; graph is shared retrieval |
| [`CLAUDE.example.md`](CLAUDE.example.md) | Repo overlay | Lockstep with AGENTS.md; no Claude-only notes |
| [`AGENTS.grok-build.example.md`](AGENTS.grok-build.example.md) | Repo overlay | Chat + preview user; agent-run QA |
| [`examples/TKT-EXAMPLE.md`](examples/TKT-EXAMPLE.md) | Calibration | Density target for one Grok Build implementation ticket |
| [`examples/ticket-pack/`](examples/ticket-pack) | Calibration | Full mini-pack the semantic validator must pass |
| [`examples/addenda/TEMPLATE.md`](examples/addenda/TEMPLATE.md) | Yellow-zone depth | Markdown addendum linked from a ticket, embedded on tracker sync |
| [`scripts/validate_prd.py`](scripts/validate_prd.py) | Gate 1 | PRD structure (14 IDs, diagrams, FR blocks) |
| [`scripts/validate_ticket.py`](scripts/validate_ticket.py) | Gate 2–4 | Ticket headings, execution YAML, process doc |
| [`scripts/validate_ticket_pack.py`](scripts/validate_ticket_pack.py) | Gate 5 | Prep wave, catalog subset, disjoint waves, acyclic graph |

---

## Five gates

Passing an earlier gate never implies a later one.

| # | Gate | Passes when |
|---|------|-------------|
| 1 | **PRD audit** | All 14 section IDs, 3 diagrams, FR/NFR/acceptance/cost/out-of-scope |
| 2 | **Decomposition** | Every SHALL maps to a vertical ticket; graph is acyclic; no §14 leakage |
| 3 | **Factory** | Owner chose orchestrator; catalog downselected; HARNESS-001…006 accepted, including calibration |
| 4 | **Execution** | Each implementation ticket names harness, model, skills, prompt, verifier; unused fields are `n/a` |
| 5 | **Delivery** | RED→GREEN evidence, render/interaction/production-build proof for UI, write set honored, **verifier accepted**, orchestrator replanned backlog |

HTTP 200 is not done. “Tests passed” from the implementer is not close. A skipped check is `not run`.

---

## Roles (do not collapse)

| Role | Authority | Must not |
|------|-----------|----------|
| **Owner** (human) | Chooses orchestrator, approves downselect and tracker writes | Let a model take irreversible calls |
| **Orchestrator** (one TUI + model) | Decompose, assign, schedule waves, replan backlog | Implement every ticket; edit in-progress work; mark done |
| **Implementer** | Execute one approved ticket | Close the issue; dump the full PRD into context |
| **Verifier** | Accept/reject the evidence pack | Be the same model class as the implementer |
| **Auditor** (optional) | Sample factory drift, cost, security | Secretly become the orchestrator |

The orchestrator is the driving force of development. That is a **user-defined option**, recorded in `FACTORY.md`. It is not inferred from whoever coded the first slice.

---

## PRD skeleton (frozen audit)

Keep these IDs. They are the architect-audit contract.

| ID | Section |
|----|---------|
| `§00` | Front matter (direction, stack, model-diversity roles) |
| `01-vision` | Problem, personas, anti-persona, metric + baseline |
| `02-stakeholders` | Role / human / authority |
| `03-glossary` | Project-specific meanings |
| `04-user-personas` | Concrete flows and anti-personas |
| `05-functional-requirements` | Per-FR Gherkin, budgets, security, eval, observability |
| `06-non-functional-requirements` | Cross-cutting + verifying tests |
| `07-ui-ux` | Flows and states, or “no UI” |
| `08-system-architecture` | Stack pins, brownfield map, `architecture` diagram |
| `09-data-model` | Schemas, lifecycle, evolution |
| `10-integration-surface` | Externals + `data-flow` + `integration-surface` |
| `11-operational-concerns` | Deploy, verify commands, rollout/rollback |
| `12-acceptance-scenarios` | Protected Gherkin + traceability ledger |
| `13-cost-envelope` | Burn ceiling |
| `14-out-of-scope` | Explicit anti-requirements |

Appendices (not audit sections): **A** checklist, **B** Linear/ticket decomposition, **C** harness execution, **D** orchestrator / prep / living tickets.

The PRD does **not** choose Claude vs Codex vs Grok Build. That would make the product spec unportable.

---

## Three resource layers

Anti-overkill rule. Do not paste the universe into a ticket.

```text
RESOURCE-CATALOG.md     what exists in the world (dated, researched)
        ↓ owner
FACTORY.md downselect   what THIS program is allowed to use
        ↓ orchestrator
one ticket catalog_ids  what THIS outcome actually uses
```

Catalog rows expire after 90 days unverified. Assigning a `blocked` or non-downselected `RES-*` id fails the pack validator.

TUIs, models, skills, hooks, memory, compute, network, trackers, and third-party QA tools are catalog **classes**. Hooks that only exist in Claude Code are not assigned to Codex. Memory graphs are optional; most slices should not depend on one being warm.

---

## Harness-prep wave (blocks product work)

Default set; delete only with `n/a — reason`.

| ID | Outcome |
|----|---------|
| HARNESS-001 | Orchestrator recorded |
| HARNESS-002 | Catalog refreshed; downselect owner-approved |
| HARNESS-003 | Named skills/hooks actually load |
| HARNESS-004 | Compute + network proven in the real environment |
| HARNESS-005 | Tracker project or markdown pack path exists |
| HARNESS-006 | **Calibration slice** through implementer + verifier |

If HARNESS-006 fails, stop. Do not author forty product tickets on a factory that cannot add a note to a list.

---

## How a development ticket is prescribed

Each executable ticket is custom to the software, **not** a clone of the max template.

**Intensity** (escalate; do not start at max):

| Band | When | Required |
|------|------|----------|
| `lite` | Docs, copy, obvious bug | Outcome, write set, one proof, DoD |
| `standard` | Default vertical slice | Full ticket template; unused fields `n/a — reason` |
| `strict` | Auth, data, money, secrets, public contract, irreversible migration | Standard + auditor + rollout proof |

**Mix the orchestrator must consider**, and may omit:

TUI/harness · pinned `vendor.model` · effort/latency/token budget (`n/a` if the TUI has no knob) · skills in load order · hooks · memory · exact prompt · tests + evidence actor · wave + disjoint write set · verifier · close qualifications.

Some tickets need **less**. Some need **more** (device farm, legal, formal eval) — add a named catalog resource; do not invent a side channel.

Parents are planning containers (`harness: none`). Never give a parent to an implementer while children are undefined.

---

## Parallel vs sequential

Waves, not vibes.

1. Shared contract first (schema, routes, tokens, layout, public interfaces).
2. A **wave** is tickets whose write sets do not overlap.
3. Two tickets that touch the same file are sequential.
4. Parent/sub-issue is containment. `blocked_by` is ordering.
5. The pack README publishes the wave map.

`validate_ticket_pack.py` fails the pack when two product tickets in the same wave have overlapping write-set globs (`src/components/notes/**` overlaps `src/components/notes/NoteEditor.tsx`).

---

## Living backlog

After every accepted close, and on any finding that invalidates an assumption, the orchestrator re-reads the backlog.

| May rewrite | Must not touch without owner |
|-------------|------------------------------|
| Backlog (not started) | In-progress outcome / write set / acceptance |
| Split, drop, re-intensity | Done work (reopen only as a new ticket) |
| Reassign harness when proof failed | PRD scope, secrets, production, new recurring cost |

In-progress freeze: cancel-and-replace, do not edit underfoot. Record: `examples/replan/TEMPLATE.md`.

Phrase to keep: **a non-deterministic list of deterministic tickets.**

---

## Tracker adapters

Generation always happens in markdown. Creating issues is an authorized external write.

| Tracker | Containment | Sequencing |
|---------|-------------|------------|
| Linear | parent / sub-issue | blocked by |
| Jira | epic / parent | “is blocked by” |
| GitHub Issues | issue + task list | body links until native blocking exists |
| Markdown pack | directory + README | YAML `blocked_by` |

Corp-SSH / air-gap programs stay on the markdown pack.

---

## Harness profiles (implementer runtimes)

Pick the TUI that can **prove** the outcome.

| ID | User sees | Assign when |
|----|-----------|-------------|
| `grok-build` | Chat + live preview, no shell | Previewable web slice; agent is the only operator |
| `claude-code` | Local TUI + checkout | Skills/hooks, local toolchains, repo surgery |
| `codex` | Codex CLI / IDE | One approved issue, GPT-class implementer |
| `cursor` | IDE pair | Human accepting diffs interactively |
| `pi` | Local TUI | Only if downselected and installed |
| `human` | Judgment | Access-gated, irreversible, legal, hardware |
| `none` | — | Parent / planning container |

Grok Build specifics that break tickets written for a local developer: never ask the user to run commands; desktop + mobile render proof; production-build smoke vs dev baseline; auth/DB off unless a SHALL names them; no invented `imagine_*` tools.

---

## End-to-end workflow

1. Copy the templates into the product repo (paths preserved).
2. Draft and approve the PRD. `python scripts/validate_prd.py --strict docs/prd/app.md`
3. Owner fills `FACTORY.md` (orchestrator + downselect). Refresh the catalog first.
4. Close HARNESS-001…006. Calibration must pass.
5. Orchestrator writes `work/ticket-pack/` with waves and intensity.
6. `python scripts/validate_ticket_pack.py work/ticket-pack --factory FACTORY.md`
7. Human review. Tracker sync only if authorized.
8. Implementer gets **one** issue + linked contracts + the literal `exact_prompt`.
9. Verifier accepts or rejects. Implementer does not close.
10. Orchestrator writes a replan record. Backlog updates. Next wave.

---

## Validators

```bash
# PRD structure (canonical template should PASS; --strict fails placeholders)
python scripts/validate_prd.py PRD-TEMPLATE.md
python scripts/validate_prd.py --strict docs/prd/approved.md

# Ticket shape, harness profiles, process doc, factory record
python scripts/validate_ticket.py LINEAR-TICKET-TEMPLATE.md examples/TKT-EXAMPLE.md \
  --profiles HARNESS-PROFILES.md \
  --process TICKET-DEVELOPMENT-PROCESS.md \
  --factory FACTORY.example.md \
  --agents AGENTS.example.md \
  --claude CLAUDE.example.md

# Semantic pack gates (prep wave, catalog subset, disjoint waves, cycles)
python scripts/validate_ticket_pack.py examples/ticket-pack \
  --factory examples/ticket-pack/FACTORY.md

python -m unittest discover -s tests -v
```

The pack validator will not catch a horizontal ticket or a mushy outcome. That remains a human (or orchestrator) review against Appendix B.

---

## Prompts (portable)

**Author PRD**

```text
Read PRD-TEMPLATE.md and the evidence in <paths>.
Draft or revise the PRD while preserving all section and diagram IDs.
Report blocking decisions instead of inventing facts.
Do not implement product code. Do not write to the issue tracker.
```

**Select orchestrator + factory**

```text
Read TICKET-DEVELOPMENT-PROCESS.md and FACTORY.example.md.
Record the owner-chosen orchestrator and downselect in FACTORY.md.
Refresh RESOURCE-CATALOG rows you intend to approve.
Do not author product tickets yet.
```

**Harness prep**

```text
Execute the HARNESS-001..006 wave using HARNESS-PREP-TICKET-TEMPLATE.md.
Produce evidence. Run a calibration slice.
Do not implement product FRs until prep.status is accepted.
```

**Author the pack**

```text
Read the approved PRD, LINEAR-TICKET-TEMPLATE.md, HARNESS-PROFILES.md, and FACTORY.md.
Write a draft pack under work/ticket-pack with parents, vertical slices, waves,
intensity, execution mix from the downselect, and exact prompts.
Report coverage gaps, cycles, and tickets this orchestrator cannot prove.
Do not implement code. Do not write to Linear/Jira/GitHub.
```

**Implement one ticket**

```text
Implement <ID> using only its stated scope, linked contracts, and exact_prompt.
Load named skills first. Query the shared knowledge graph; do not paste the PRD.
Do not write TUI-local TODO/PLAN/NOTES or expand AGENTS.md/CLAUDE.md.
Follow SDD and TDD RED → GREEN → REFACTOR.
You are the evidence actor. Do not expand from the PRD. Do not close the issue.
```

**Verify**

```text
Verify <ID> as an independent verifier.
Use only the ticket, contracts, diff, and evidence pack.
Accept or reject with the exact failing gate. Do not implement.
```

**Replan**

```text
The just-closed ticket is <ID>. Read the remaining backlog against the current repo.
Rewrite backlog tickets that are now wrong. Do not edit in-progress tickets.
Write examples/replan/TEMPLATE.md. Ask the owner before scope/cost/security/tracker writes.
```

---

## What we refuse

- Product behavior living only in a ticket (that is a PRD amendment)
- Factory permission inferred from “the catalog exists”
- Max-prescription theater on lite work
- Same model class implementing and verifying
- Marking skipped checks as passed
- Asking a Grok Build user to run terminal commands
- Silent extra files outside the write set
- Replanning by editing the ticket someone is executing
- TUI-local TODO/PLAN/NOTES/recap files, or growing `AGENTS.md`/`CLAUDE.md` into a second backlog
- Treating Claude-only or Codex-only memory as the shared knowledge graph

---

## Adjudication

This v3.2.2 architecture is the joint draft for Grok Build, Codex, and Claude Code to review. The frozen part is the 14-section PRD. The living part is factory process: orchestrator choice, downselect, intensity, waves, replan, ticket-as-ground-truth, shared graph, and addenda.

Disagreements we want those reviews to settle:

1. Is `lite / standard / strict` the right number of intensity bands?
2. Must calibration (HARNESS-006) be a real product slice, or may it be the notes example?
3. Should the orchestrator be forbidden from also implementing, or only required to use a different model class?
4. Is markdown-first then tracker-sync the right default, or should Linear be assumed?

Until that pass lands, treat this README as the source of narrative truth and the templates as the source of contract truth.

---

## Provenance

v3 PRD audit IDs come from [`turbobeest/dark-software-factories`](https://github.com/turbobeest/dark-software-factories). v3.1 added Linear SDD/TDD decomposition. v3.2 adds harness execution, Grok Build as a first-class runtime, orchestrator/factory process, and the semantic pack validator.

Do not overwrite `PRD-TEMPLATE.md` blindly from upstream. Preserve `01-vision` … `14-out-of-scope` and the three diagram ids.
