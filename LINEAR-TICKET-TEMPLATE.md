# Linear SDD/TDD Delivery Ticket — Template

This is the compilation target for an approved PRD. Create one file per proposed Linear issue, review the complete ticket graph, and only then synchronize it to Linear. An implementation model receives one approved implementation ticket plus its explicitly linked contracts—not the full PRD as an undifferentiated prompt.

The ticket is also the **execution envelope**. It names intensity, executor, model, capabilities, compute knobs, skills, hooks, memory, catalog ids, exact prompt, stop conditions, authorized external writes, verifier panel, freeze revision, and closure actor. Prescriptions MUST be a subset of `FACTORY.md` downselect. `HARNESS-PROFILES.md` holds **executor** profiles (the HARNESS *product* is the cockpit). `TICKET-DEVELOPMENT-PROCESS.md` is the orchestrator / prep / living-backlog contract.

Intensity bands: `lite` (outcome + one proof + DoD), `standard` (this template with unused fields `n/a`), `strict` (standard + auditor + rollout proof). Escalate; do not start at max. Validation is stage-aware (`validate_ticket.py --stage draft|sync|execute|close`): a draft may carry placeholders; a syncing ticket needs freeze/closure blocks and concrete values; an executing ticket must be `frozen` with every revision pin; a closing ticket needs a valid closure actor. Every `required_capabilities` id must resolve through the owner-approved `FACTORY.md` `capability_resolution` (vocabulary: `TICKET-DEVELOPMENT-PROCESS.md` §4.4). Harness-prep work uses `HARNESS-PREP-TICKET-TEMPLATE.md`, not this file.

Delete instructional prose when filling the ticket. Use `n/a — <reason>` only when a section genuinely does not apply. An unresolved decision affecting product behavior, safety, data, a public contract, compliance, cost, or irreversible architecture requires a blocking decision ticket; it is not an implementation assumption.

```yaml
linear:
  temp_id: TKT-<FR>-<NN>
  ticket_type: parent | implementation | discovery | migration | hardening
  title: "<verb + focused observable outcome>"
  team: "<team key>"
  project: "<project name or id>"
  milestone: "<milestone or n/a>"
  parent_temp_id: "<temp id or none>"
  priority: urgent | high | medium | low | no-priority
  estimate: "<team estimate scale>"
  labels: ["prd", "sdd", "tdd", "<component>"]
  assignee: "<role, handle, or unassigned>"
  reviewers: ["<role or handle>"]
  blocked_by: ["<temp or Linear issue id>"]
  blocks: ["<temp or Linear issue id>"]
  related: ["<temp or Linear issue id>"]

tracker:
  system: linear | jira | github-issues | markdown
  wave: "<N or n/a>"
  parallel_safe_with: ["<temp id or none>"]

source:
  prd_path: "<repository-relative path>"
  prd_version: "<exact approved version>"
  prd_revision: "<commit, content hash, or immutable document revision>"
  factory: "FACTORY.md"
  functional_requirements: [FR-001]
  non_functional_requirements: [NFR-001]
  acceptance_scenarios: [AC-FR-001-01]
  decisions: [DEC-001]
  contracts: ["<path@version>"]
  addenda:
    - path: "work/ticket-pack/addenda/<temp_id>-<slug>.md"
      title: "<short name>"
      load: required | on-demand
      reason: "yellow-zone depth — keep the ticket body the assignment"
      revision: "<git blob or sha256 or n/a>"

delivery:
  risk: low | medium | high | critical
  repository_root: "<path>"
  expected_write_set: ["<repository-relative path or glob>"]
  protected_paths: ["<path or none>"]
  rollout_gate: "<gate id or n/a>"

freeze:
  status: draft | frozen | cancelled
  revision: "<git commit of this ticket + pinned addenda, or content hash>"
  prompt_contract_version: "1.0"
  # Pin everything that could change this ticket's meaning. Required at
  # stage=execute even for markdown-only programs — immutability must not
  # depend on a tracker sync manifest existing.
  pins:
    prd_revision: "<commit / content hash of the approved PRD>"
    decision_revisions: ["<DEC-001@revision or n/a>"]
    contract_revisions: ["<path@revision or n/a>"]
    factory_revision: "<commit / content hash of FACTORY.md>"
    executor_profile_revision: "<commit / content hash of HARNESS-PROFILES.md>"
    addenda_revisions: ["<path@revision or n/a>"]
    exact_prompt_digest: "<sha256 of execution.exact_prompt>"
  cancelled:
    reason: "<n/a until cancelled>"
    replaced_by: "<ticket id or n/a>"

execution:
  intensity: lite | standard | strict
  executor: grok-build | claude-code | codex | cursor | pi | human | none
  executor_profile: "HARNESS-PROFILES.md#<executor>"
  model: "<vendor.model>"
  capability_tier: frontier | balanced | economy | n/a
  vendor: xai | anthropic | openai | other | n/a
  model_family: "<family, not a quality claim>"
  execution_context_id: fresh | inherited | n/a
  role: implementer | verifier | auditor | parent
  compute_profile:
    effort: low | medium | high | max | n/a
    latency_class: fast | default | slow | n/a
    token_budget: "<N or n/a>"
  skills: ["<executor-local skill name, in load order>"]
  hooks: ["<hook name or none>"]
  memory: shared-graph | none
  tui_local_memory: forbidden
  catalog_ids: ["<RES-... from FACTORY.md downselect>"]
  required_capabilities:          # vocabulary: TICKET-DEVELOPMENT-PROCESS.md §4.4
    - repository.read
    - repository.write
    - preview.live
    - browser.desktop
    - browser.mobile
    - production-build-smoke
  retrieval_mode: direct-links | shared-graph
  context: ticket+linked-contracts+addenda
  context_budget: green | yellow | red
  verifier_executor: human | claude-code | codex | grok-build | cursor | pi
  verifier_model: "<pin; independence is execution_context_id + policy, not a weaker tier>"
  verifiers:
    - executor: human | claude-code | codex | grok-build | cursor | pi
      model: "<vendor.model>"
      capability_tier: frontier | balanced | economy
      execution_context_id: fresh
      role: verifier
  exact_prompt: |
    Implement approved issue <TEMP-ID> using only its stated scope and linked contracts.
    Executor: <executor>. Model: <vendor.model>. Role: implementer. Intensity: <band>.
    Load skills in this order before any edit: <skill-1>, <skill-2>.
    Retrieval mode: <direct-links|shared-graph>. direct-links: use only this frozen ticket and its revision-pinned linked artifacts. shared-graph: query the owner-downselected graph for cited FR/contract/code facts only; it retrieves, it is never authority; if it is unreachable, stop — that is a preparation failure. Do not paste the full PRD in either mode.
    Load addenda listed on this ticket only when cited or marked load: required. Do not ingest sibling tickets.
    Do not create TUI-local notes, TODO.md, PLAN.md, NOTES.md, recap files, or expand AGENTS.md/CLAUDE.md.
    Behavior authority is the PRD and approved decisions. This frozen ticket is the execution envelope and may narrow, never override, those sources.
    Follow the ticket SDD contract and TDD RED → GREEN → REFACTOR sequence.
    Run the exact verification commands as the agent evidence actor.
    For UI-visible behavior, capture desktop and mobile render proof and inspect both screenshots.
    Do not expand scope from the PRD. Do not edit protected paths. Do not weaken acceptance criteria.
    Authorized external writes: none.
    Stop and report if a blocking decision, missing skill, unreachable shared graph (shared-graph mode only), unresolved required capability, resource not in the factory downselect, conflicting source, or failed invariant appears.
    Return the required completion report and §14 results-proven analysis. Do not close the issue yourself.
  stop_conditions:
    - "<condition that must halt implementation rather than invent a decision>"
  authorized_external_writes: ["none"]
  user_communication: chat-preview | local-tui | ide | ci-only
  evidence_actor: agent | ci | human

closure:
  actor: owner | authorized-automation
  requires: [verifier-accepted, evidence-complete, replan-recorded]
```

Before creating the Linear issue, convert the `linear` block into issue properties and relations. Preserve the `source`, `delivery`, and `execution` blocks in the issue description or a linked, versioned artifact so traceability survives synchronization. Apply labels explicitly to sub-issues when required.

For a parent issue, retain the outcome, source coverage, child-ticket map, dependencies, acceptance rollup, and parent definition of done; mark implementation-only SDD/TDD fields `n/a — delivered by approved child issues`. Set `execution.executor: none` and `execution.role: parent`. A broad parent is a planning and coverage container, not an executable model task.

Capability tier (`frontier` / `balanced` / `economy`) is cost/quality, **not** independence. Verifier policy is risk-based: lite may skip an independent model; standard requires a **fresh** `execution_context_id`; strict requires a separate executor identity/context and preferably a different `model_family` or `vendor`, plus auditor. The implementer MUST NOT mark its own work done. Fill §14 from artifacts; every named verifier accepts or rejects. High-risk slices SHOULD list multiple frontier `verifiers`; all must accept. `closure.actor` (owner or authorized-automation) is the only closer.

The **frozen ticket** is the execution envelope (plus linked files **and listed addenda**). It may **narrow** the PRD; it must never override approved decisions, the PRD, or versioned contracts. In `retrieval_mode: shared-graph`, the owner-downselected graph retrieves facts so no executor has to load the whole PRD or keep private notes; in `direct-links`, the frozen ticket and its revision-pinned artifacts are the entire context. Retrieval is never authority. TUI-local task lists are forbidden in either mode.

**HARNESS vs executor.** The HARNESS *product* is the cockpit/control plane. `execution.executor` is the worker runtime assigned to this ticket (Grok Build, Claude Code, Codex, Cursor, Pi, human). Do not use those words interchangeably. `HARNESS-001…006` ids are factory/executor-enablement tickets; they are not the HARNESS product.

**Context budget.** Keep the ticket body the assignment (outcome, write set, tests, prompt, DoD).

| Budget | Meaning | Action |
|--------|---------|--------|
| `green` | Body + required links fit comfortably | No addendum needed |
| `yellow` | Deep material would bloat the body | Move it to `source.addenda` (`load: on-demand` unless the implementer cannot start without it) |
| `red` | Even with addenda this is more than one outcome | **Split the ticket** — do not attach a novel |

Addenda are versioned markdown in the pack (and attached/embedded on Linear/Jira/GitHub). They are not TUI-local notes. On tracker sync, embed each addendum as a collapsed `<details>` block **or** a file attachment, and keep the canonical file in git so the graph can index it.

## 1. Focused outcome

**Outcome**: `<one observable user, operator, system, or contract result>`

**Why this slice exists**: `<how it advances the parent FR and why it is independently reviewable>`

**Success signal**: `<behavior, metric, artifact, or contract state that proves the outcome>`

This ticket MUST describe one outcome. Avoid activity titles such as “work on API,” “add tests,” or “implement backend.” Use a result such as “Reject expired reset tokens without changing valid-token behavior.”

## 2. Focused context

Include only the PRD facts necessary to execute this slice.

- **Persona / caller**: `<who or what exercises the behavior>`
- **Trigger / precondition**: `<event, state, or request>`
- **Expected result**: `<observable result>`
- **Business / system value**: `<why this outcome matters>`
- **Relevant source excerpts**: `<short paraphrase plus stable FR/NFR/AC/DEC references>`
- **Linked contracts / visuals**: `<versioned paths or URLs>`
- **Addenda**: `<path + load required|on-demand, or none>` — yellow-zone depth only
- **Context budget**: `green` | `yellow` | `red`

Do not paste the entire PRD. If the body is turning into a paper, move the deep dive to an addendum (`examples/addenda/TEMPLATE.md`) and keep this section the assignment. If it is more than one outcome, split the ticket (`red`). Addenda are git files listed here; on Linear/Jira embed them as collapsed details or attachments. They are not TUI-local notes.

## 3. Verified current-state evidence

For brownfield work, record facts verified against the repository or running system. For greenfield work, state the approved target package boundary and scaffold proof.

| Concern | Path / command / artifact | Verified fact |
|---------|---------------------------|---------------|
| Entry point | `<path>` | `<current behavior>` |
| Reproduction / baseline test | `<path or command>` | `<result before change>` |
| Relevant module boundary | `<paths>` | `<ownership and dependency>` |
| Public compatibility surface | `<contract path>` | `<promise to preserve>` |
| Generated / protected code | `<path>` | `<generator or edit prohibition>` |
| Reference UI / response | `<fixture, trace, screenshot>` | `<observable baseline>` |

If repository evidence conflicts with the approved sources, stop this ticket and link a blocking decision or PRD correction.

## 4. Scope boundary

### In scope

- `<behavior + component + expected artifact>`

### Explicitly out of scope

- `<nearby behavior or refactor excluded from this ticket, with rationale>`

### Allowed write set

- `<repository-relative path or glob>`

### Protected / generated paths

- `<path and governing owner/generator, or none>`

Unrelated cleanup, dependency upgrades, architecture migrations, and speculative abstractions are out of scope unless explicitly listed and traced to an approved source.

## 5. SDD contract — specification-driven development

This section states the design facts the implementation must satisfy. It should be detailed about behavior and locked constraints while leaving safely reversible coding choices open.

### 5.1 Target behavior

- **Inputs and preconditions**: `<typed data, state, permissions, feature flags>`
- **Outputs and state changes**: `<response, event, persistence, UI state>`
- **Invariants**: `<what must always remain true>`
- **Prohibited behavior**: `<what must never occur>`
- **Idempotency / ordering / concurrency**: `<rules or n/a>`

### 5.2 Components and control flow

| Step | Component / boundary | Responsibility | Input → output | Failure behavior |
|------|----------------------|----------------|----------------|------------------|
| 1 | `<component>` | `<single responsibility>` | `<shape → shape>` | `<typed/observable failure>` |

Link the approved architecture/data-flow diagram and describe only this ticket’s path through it.

### 5.3 Interface and data contract

| Surface | Current contract | Required delta | Compatibility rule | Versioned artifact |
|---------|------------------|----------------|--------------------|--------------------|
| API / event / CLI / UI / schema | `<version>` | `<exact change>` | `<backward/forward promise>` | `<path>` |

Include valid and invalid examples. For persistence changes, define migration order, backfill, constraint timing, lock/downtime budget, rollback or roll-forward rule, and restore evidence.

### 5.4 Error, degraded, and UX states

| Condition | Expected system behavior | User/operator signal | Retry/recovery | Telemetry |
|-----------|--------------------------|----------------------|----------------|-----------|
| `<invalid input>` | `<behavior>` | `<message/status/state>` | `<rule>` | `<event/metric>` |
| `<dependency unavailable>` | `<degraded behavior>` | `<signal>` | `<timeout/backoff/idempotency>` | `<event/alert>` |

For user interfaces, cover applicable success, loading, empty, validation, permission, offline, dependency-failure, responsive, keyboard, and accessibility states.

### 5.5 Cross-cutting constraints

- **Security / privacy**: `<threat, authn/authz, secrets, data class, retention>`
- **Performance / capacity**: `<budget and measurement point>`
- **Reliability**: `<availability, retry, consistency, recovery>`
- **Observability**: `<logs, metrics, traces, redaction, dashboard/SLO>`
- **Accessibility / localization**: `<requirements or n/a>`
- **Cost**: `<per-call, per-month, or build-time ceiling>`
- **Supply chain / reproducibility**: `<dependency and build constraints>`

### 5.6 Locked decisions and permitted discretion

**Locked**:

- `<approved architectural/product choice + DEC id>`

**Implementation may choose**:

- `<reversible detail that does not change behavior, contract, risk, or cost ceiling>`

Any implementation choice that changes a public contract, data lifecycle, security boundary, recurring cost, or irreversible architecture requires a linked approved decision.

## 6. TDD contract — test-driven development

Tests are part of this implementation ticket, not deferred follow-up work.

### 6.1 Test inventory

| Test ID | Behavior / risk proven | Level | Fixture / boundary | First RED signal | GREEN threshold |
|---------|------------------------|-------|--------------------|------------------|-----------------|
| TST-001 | `<happy path>` | unit / integration / contract / e2e / eval | `<fixture>` | `<specific assertion failure or missing behavior>` | `<pass condition>` |
| TST-002 | `<named error/edge>` | `<level>` | `<fixture>` | `<specific failure>` | `<pass condition>` |

Cover every acceptance scenario and every material failure, boundary, permission, migration, concurrency, and regression risk named in the SDD contract. Use deterministic tests where possible; define seeds, tolerances, held-out sets, and regression bands for probabilistic behavior.

### 6.2 Red → green → refactor sequence

1. **RED**: Add or identify the smallest test that fails for the intended reason. Record the exact command and expected failure—not an unrelated environment or compilation failure.
2. **GREEN**: Implement the minimum coherent behavior that makes the new test and relevant regression suite pass.
3. **REFACTOR**: Improve structure without changing the specified behavior. Re-run the focused and required regression checks after refactoring.
4. Repeat for the next behavior/risk in the test inventory.

If an existing test already provides the RED evidence, cite its path, current failure, and why it expresses the approved requirement. If RED cannot be demonstrated safely, state the reason and the reviewer-approved alternative before implementation.

### 6.3 Fixtures, mocks, and test boundaries

- **Fixtures / factories**: `<paths and data characteristics>`
- **Mock/fake policy**: `<what may be substituted and what must be real>`
- **Contract boundary**: `<consumer/provider or schema validation>`
- **Isolation / cleanup**: `<transaction, temp resource, teardown>`
- **Flake controls**: `<clock, randomness, network, retry handling>`
- **Test data safety**: `<no production data / redaction / synthetic requirements>`

Mocking the unit under test or asserting implementation details instead of observable behavior does not satisfy the acceptance contract.

### 6.4 Exact verification commands

Run from `<repository root>` in this order. A check that cannot run is `not run`, never `passed`. Name the **evidence actor** that actually runs each command (`agent`, `ci`, or `human`). HTTP 200, process-up, or a self-attested "tests passed" is not render proof.

| Order | Check | Exact command / CI job | Expected result | Environment / credentials | Evidence actor | Evidence retained |
|-------|-------|------------------------|-----------------|---------------------------|----------------|-------------------|
| 1 | Baseline / RED | `<command>` | `<specific expected failure>` | `<environment>` | agent | `<output path>` |
| 2 | Focused GREEN | `<command>` | New tests pass | Local / `<requirements>` | agent | `<output>` |
| 3 | Regression | `<command>` | Relevant suite passes | `<environment>` | agent | `<report>` |
| 4 | Static / build | `<lint, type, build command>` | Exit 0 / artifact produced | `<toolchain>` | agent | `<report/digest>` |
| 5 | Render proof (UI) | `<desktop + mobile smoke or n/a>` | Visible content, clean console, no mobile overflow | `<preview or browser>` | agent | screenshots + json |
| 6 | Interaction (UI) | `<click/type/key flow or n/a>` | Named Gherkin steps observed | `<preview or browser>` | agent | screenshot / trace |
| 7 | Production-build smoke (UI) | `<built-output smoke vs dev baseline or n/a>` | No divergence / no MIME module failure | `<built preview>` | agent | screenshots + json |
| 8 | Write-set | `<git diff --name-only vs allowed write set>` | Diff ⊆ allowed write set | Local | agent | path list |
| 9 | NFR gate | `<security/perf/a11y/eval/migration command>` | `<threshold>` | `<environment>` | agent \| ci \| human | `<report>` |

For `grok-build`, the agent is the only operator. Do not ask the chat user to run commands, open localhost, or paste logs. See `HARNESS-PROFILES.md#grok-build`.

## 7. Implementation sequence

List the expected dependency order at the level needed to keep the change reviewable. Do not turn this into line-by-line coding instructions.

1. `<test/contract-first step>`
2. `<minimal implementation step>`
3. `<integration/migration/telemetry step>`
4. `<refactor and full verification step>`

Name generated-file workflows, migration sequencing, compatibility shims, and feature-flag ordering explicitly.

## 8. Acceptance scenarios

Copy or narrow the protected PRD scenarios without weakening them. Assign stable IDs.

```gherkin
@AC-FR-001-01 @FR-001 @TST-001
Scenario: <observable outcome>
  Given <specific precondition>
  When <specific action>
  Then <observable result>
  And <required side effect, invariant, or telemetry>
```

Add ticket-local scenarios only when they clarify an approved requirement. New product behavior requires a PRD amendment or decision, not an unreviewed ticket addition.

## 9. Dependencies and parallel safety

- **Blocked by**: `<issue ids and exact exit condition>`
- **Blocks**: `<issue ids and contract they depend on>`
- **Related**: `<non-blocking issue ids>`
- **Parallel-safe with**: `<issue ids or none; explain disjoint write sets / fixed interface>`
- **Shared contract required first**: `<routes, schema, tokens, layout shell, or none>`
- **Subagents**: `<allowed | forbidden>; non-overlapping write sets only after the shared contract exists`
- **Merge / release order**: `<order and compatibility rule>`

The absence of a declared dependency means the ticket can be scheduled independently; verify that claim against its write set and contracts.

## 10. Rollout, rollback, and operational proof

- **Release mechanism**: `<flag/canary/rolling/other>`
- **Promotion gate**: `<metric, cohort, observation window, owner>`
- **Rollback trigger**: `<measurable signal>`
- **Rollback or roll-forward procedure**: `<path/runbook>`
- **Data recovery implications**: `<none or exact procedure>`
- **Post-release proof**: `<dashboard query, trace, synthetic check, support signal>`

## 11. Definition of done

- [ ] The focused outcome and every linked acceptance scenario are demonstrably satisfied
- [ ] RED evidence was observed for the intended reason, then focused GREEN and required regression/NFR checks passed
- [ ] UI-visible behavior has desktop and mobile render proof with a clean console; production-build smoke did not diverge from dev
- [ ] SDD interfaces, data, failures, security, performance, observability, accessibility, compatibility, and cost constraints are implemented where applicable
- [ ] Contracts, tests/evals, migrations, fixtures, telemetry, runbooks, and documentation changed with the behavior
- [ ] Rollout and rollback evidence meet the stated gate
- [ ] The final diff stays within the allowed write set, contains no unrelated cleanup, and does not weaken protected tests or acceptance criteria
- [ ] Verification evidence is linked; every not-run check has an owner, reason, and disposition
- [ ] Execution followed the named executor, model, skills, and exact prompt; unauthorized external writes were not performed
- [ ] No TUI-local TODO/PLAN/NOTES/recap file or AGENTS.md/CLAUDE.md expansion was added; shared-graph writes (if any) indexed this ticket rather than replacing it
- [ ] Residual risks and follow-ups are explicit; no unfinished work is represented as complete
- [ ] §14 results-proven analysis is complete; **every named verifier** has accepted; the implementer did not self-close

## 12. Required completion report

The implementer or model MUST report:

1. Outcome delivered, mapped to the Linear issue and PRD source IDs
2. SDD summary: files, components, contracts, migrations, and observable behavior changed
3. TDD evidence: RED signal, GREEN/regression/NFR commands, and results
4. Render/interaction/production-build proof for UI-visible outcomes, or `n/a` with reason
5. Checks not run, with the exact reason and responsible owner
6. Write-set confirmation (paths changed vs allowed) and unauthorized-write confirmation
7. Rollout, rollback, security, data, compatibility, observability, and cost notes
8. Residual risks, assumptions, and recommended follow-up tickets

Do not close the issue while a blocking decision, required check, migration proof, acceptance scenario, verifier rejection, or definition-of-done item remains open.

## 13. Execution assignment

Restate the YAML `execution` block in prose so a reviewer who only reads the Linear description still sees the assignment.

- **Executor / profile**: `<id>` — `<why this executor can prove the outcome>`
- **Intensity**: `lite` | `standard` | `strict`
- **Implementer model / capability_tier / role**: `<vendor.model>` / `<tier>` / implementer
- **Independence**: `execution_context_id: fresh` for standard+; different family/vendor preferred on strict — **not** a weaker `capability_tier`
- **Compute profile**: effort / latency / token budget, or `n/a` if this TUI has no knob
- **Skills to load before first edit**: `<ordered list; stop if a named skill is missing>`
- **Required capabilities**: `<resolved by FACTORY.md to this executor>`
- **Hooks / memory**: hooks from downselect or none. Memory is `shared-graph` (query the TUI-neutral graph) or `none` with a reason. `tui_local_memory` is always `forbidden`
- **Catalog ids used**: `<RES-... subset of FACTORY.md>`
- **Retrieval mode**: `direct-links` (frozen ticket + revision-pinned links only) or `shared-graph` (owner-downselected, prep-proven graph; cited retrieval only)
- **Context policy**: ticket + linked contracts + listed addenda (+ graph retrieval only in shared-graph mode); load `on-demand` addenda only when cited; do not paste the full PRD; do not write TUI-local notes
- **Exact prompt**: the literal `execution.exact_prompt` text; do not paraphrase at runtime
- **Stop conditions**: `<copied from YAML>`
- **Authorized external writes**: `<none | github-pr | linear-comment | deploy | ...>`
- **User communication**: `<chat-preview | local-tui | ide | ci-only>` — Grok Build MUST be `chat-preview`
- **Verifier panel**: one or more `{executor, model, execution_context_id}` entries. Complex slices list multiple frontier models; **all** must accept
- **Closure**: `closure.actor` is the only closer
- **Rejected executors**: `<which were considered and why they cannot prove this outcome>`

Parent tickets set executor `none` and list the child implementation assignments.

## 14. Results-proven analysis

Not a self-attestation. Fill from artifacts at completion. Every named verifier — independent per the intensity policy (fresh context for standard; separate execution identity, preferably different family/vendor, for strict) — accepts or rejects. The implementer may not close the issue.

| Gate | Command / artifact | Result | Why this proves the outcome |
|------|--------------------|--------|-----------------------------|
| RED | `<command + excerpt>` | `<intended failure>` | Failed for the named missing behavior, not env/compile noise |
| GREEN | `<command>` | `<pass>` | Focused tests for this slice |
| Regression / NFR | `<command>` | `<threshold>` | Did not break protected behavior |
| Render desktop | `<screenshot>` | inspected | Real content; not blank; no overlap |
| Render mobile | `<screenshot ~390×844>` | inspected | No horizontal overflow; usable targets |
| Console | `<smoke json>` | no uncaught errors | Runtime/module/hydration failures are not done |
| Interaction | `<flow artifact>` | scenario observed | Named Gherkin steps, not inferred from unit tests |
| Production build | `<built smoke vs baseline>` | no divergence | Dev-only success is not done |
| Write set | `<diff path list>` | ⊆ allowed | No protected-path or scope expansion |
| External writes | `<log or none>` | authorized only | No surprise PRs, tickets, or deploys |
| Verifier | `<accept/reject note>` | pending → accepted | Implementer did not self-close |

Adversarial questions the verifier MUST answer:

1. What would make a reviewer reject this as incomplete?
2. Which protected scenario is still unproven?
3. Did the diff stay inside the write set?
4. Was any check marked passed that was actually `not run`?
5. Did the implementer follow the named skills and exact prompt, or substitute a broader PRD dump?
