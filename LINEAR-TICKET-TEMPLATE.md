# Linear SDD/TDD Delivery Ticket — Template

This is the compilation target for an approved PRD. Create one file per proposed Linear issue, review the complete ticket graph, and only then synchronize it to Linear. An implementation model receives one approved implementation ticket plus its explicitly linked contracts—not the full PRD as an undifferentiated prompt.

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

source:
  prd_path: "<repository-relative path>"
  prd_version: "<exact approved version>"
  prd_revision: "<commit, content hash, or immutable document revision>"
  functional_requirements: [FR-001]
  non_functional_requirements: [NFR-001]
  acceptance_scenarios: [AC-FR-001-01]
  decisions: [DEC-001]
  contracts: ["<path@version>"]

delivery:
  risk: low | medium | high | critical
  repository_root: "<path>"
  expected_write_set: ["<repository-relative path or glob>"]
  protected_paths: ["<path or none>"]
  rollout_gate: "<gate id or n/a>"
```

Before creating the Linear issue, convert the `linear` block into issue properties and relations. Preserve the `source` and `delivery` blocks in the issue description or a linked, versioned artifact so traceability survives synchronization. Apply labels explicitly to sub-issues when required.

For a parent issue, retain the outcome, source coverage, child-ticket map, dependencies, acceptance rollup, and parent definition of done; mark implementation-only SDD/TDD fields `n/a — delivered by approved child issues`. A broad parent is a planning and coverage container, not an executable model task.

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

Do not paste the entire PRD. If required context cannot be stated locally and linked precisely, split or respecify the ticket.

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

Run from `<repository root>` in this order. A check that cannot run is `not run`, never `passed`.

| Order | Check | Exact command / CI job | Expected result | Environment / credentials | Evidence retained |
|-------|-------|------------------------|-----------------|---------------------------|-------------------|
| 1 | Baseline / RED | `<command>` | `<specific expected failure>` | `<environment>` | `<output path>` |
| 2 | Focused GREEN | `<command>` | New tests pass | Local / `<requirements>` | `<output>` |
| 3 | Regression | `<command>` | Relevant suite passes | `<environment>` | `<report>` |
| 4 | Static / build | `<lint, type, build command>` | Exit 0 / artifact produced | `<toolchain>` | `<report/digest>` |
| 5 | NFR gate | `<security/perf/a11y/eval/migration command>` | `<threshold>` | `<environment>` | `<report>` |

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
- [ ] SDD interfaces, data, failures, security, performance, observability, accessibility, compatibility, and cost constraints are implemented where applicable
- [ ] Contracts, tests/evals, migrations, fixtures, telemetry, runbooks, and documentation changed with the behavior
- [ ] Rollout and rollback evidence meet the stated gate
- [ ] The final diff stays within scope, contains no unrelated cleanup, and does not weaken protected tests or acceptance criteria
- [ ] Verification evidence is linked; every not-run check has an owner, reason, and disposition
- [ ] Residual risks and follow-ups are explicit; no unfinished work is represented as complete

## 12. Required completion report

The implementer or model MUST report:

1. Outcome delivered, mapped to the Linear issue and PRD source IDs
2. SDD summary: files, components, contracts, migrations, and observable behavior changed
3. TDD evidence: RED signal, GREEN/regression/NFR commands, and results
4. Checks not run, with the exact reason and responsible owner
5. Rollout, rollback, security, data, compatibility, observability, and cost notes
6. Residual risks, assumptions, and recommended follow-up tickets

Do not close the issue while a blocking decision, required check, migration proof, acceptance scenario, or definition-of-done item remains open.
