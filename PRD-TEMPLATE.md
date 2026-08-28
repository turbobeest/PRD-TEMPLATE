---
id: knowledge.reference.prd-template-v3
type: reference
title: "PRD Template (v3.4 — architect-audit + ticket decomposition + executor assignment)"
description: "Canonical PRD template the architect's audit step validates against. v3.2 preserves the v3 audit contract (14 numbered sections + 3 required diagrams) and v3.1 Linear decomposition, and adds per-ticket executor/model/skill/prompt assignment plus a results-proven evidence bar portable across Grok Build, Claude Code, Codex, and Cursor."
provenance: dsf-authored/corpus/knowledge/PRD-TEMPLATE.md
last_verified_against:
  claude-code: 2026-05-28
  architect-audit-prompt: 2026-05-28
  codex: 2026-08-26
  gpt-5.6: 2026-08-26
  grok-build: 2026-08-26
  linear: 2026-08-26
applies_to_directions: [greenfield, brownfield, missions]
applies_to_postures: [dark, dim, bright]
status: stable
reference:
  related_disciplines:
    - knowledge.discipline.acceptance
    - knowledge.discipline.security-discipline
    - knowledge.discipline.performance
    - knowledge.discipline.cost-discipline
    - knowledge.discipline.observability-discipline
    - knowledge.discipline.eval-gates
    - knowledge.discipline.diagram-canon
  covers:
    - audit-conformant-section-numbering
    - per-FR-acceptance-and-budgets
    - deployment-mode-declaration
    - direction-declaration
    - out-of-scope-anti-requirements
    - stack-signals-intake-input
    - linear-ticket-decomposition
    - requirement-test-traceability
    - executable-verification-contract
    - executor-execution-assignment
    - results-proven-analysis
---

# Product Requirements Document (PRD) — Template v3.4

> **The architect's audit step is the first gate every PRD passes through.** It scores against the manifesto v0.6 §07 PRD-TEMPLATE contract: 14 numbered sections, three required diagrams, and per-FR acceptance criteria + budgets + security + observability. A PRD that conforms to this template returns audit verdict `clean`. A PRD that omits sections returns `guided` with a `gaps` list. A PRD that isn't recognisably a PRD draft returns `pause`.
>
> This template is canonical. The section IDs (`01-vision`, `02-stakeholders`, …, `14-out-of-scope`) are the exact strings the audit emits in its `gaps[].section_id` field. Keep them. The diagram names (`architecture`, `data-flow`, `integration-surface`) are likewise the exact strings the audit emits in `diagrams_missing[]`.
>
> **Audit-clean and ticket-ready are different gates.** Sections §00–§14 preserve the v3 architect-audit contract. This PRD is the authoritative specification corpus used to generate carefully scoped Linear issues; it is not intended to be handed wholesale to an implementation model. Appendix B defines the decomposition contract. Appendix C and `HARNESS-PROFILES.md` define how each issue is assigned to an executor, model, skill set, and exact prompt. Each approved issue follows `LINEAR-TICKET-TEMPLATE.md` and carries the focused SDD, TDD, execution, acceptance, and evidence contract for one reviewable outcome.

---

## §00 — Front matter (declarations the architect reads first)

Every PRD MUST declare these YAML-style fields in a fenced `yaml` block at the top of `01-vision.md` (or at the head of a monolithic PRD file). The architect's intake step reads them deterministically; do not embed them in prose.

```yaml
prd:
  project_name: "<the project's working name>"
  prd_version: "0.1"
  status: draft | in-review | approved | superseded
  owner: "<role or handle accountable for this PRD>"
  last_updated: YYYY-MM-DD
  direction: greenfield | brownfield | missions     # manifesto §05
  deployment_mode: A | B | C | D                    # reference/DEPLOYMENT-MODES.md
  posture: dark | dim | bright                      # manifesto §06 Atlas posture
  network_posture: cloud-default | commercial-mixed | local-llm-primary | strict-airgap
  spec_refresh_cadence_weeks: 13                    # manifesto v0.6 §10
  manifesto_version: v0.6

stack_signals:                                       # consumed by architect intake step
  language: python | typescript | rust | go | other
  framework_hints: ["fastapi", "next", ...]
  database: postgres | sqlite | none | other
  deployment_hints: ["cloudflare", "fly", "modal", ...]
  testing_hints: ["pytest", "vitest", "playwright", ...]

model_diversity:                                     # manifesto v0.6 §09 F16
  generator: <vendor.model>
  verifier: <vendor.model — fresh context; independence per risk policy, not a weaker tier>
  auditor: <vendor.model — separate execution identity; different family/vendor when required by policy>

intent_keywords:                                     # 5-15, single-noun, lowercase
  - <keyword>
  - <keyword>

# PRODUCT -> SOFTWARE boundary. Pin the approved Product Brief this PRD
# derives from. Strict/readiness validation refuses a missing, mutable,
# non-`go`, or contradictory brief. Implementation tickets trace to this
# PRD and approved decisions — never to the brief directly.
source:
  product_brief:
    path: "docs/product/<name>-brief.md"
    revision: "<semver or date>"
    content_hash: "<git blob / sha256 / immutable doc revision>"
    status: draft | review | go | no-go
    owner: "<PRODUCT human>"
    go_no_go: go | no-go | deferred

# Optional — not part of the 14-section architect audit.
# Tickets still MUST assign executor/model/skills/prompt per Appendix C.
# (`harness_profiles` / `default_*_harness` are deprecated aliases.)
executor_profiles:
  doc: HARNESS-PROFILES.md
  default_implementation_executor: grok-build | claude-code | codex | cursor | pi | human
  default_verifier_executor: human | claude-code | codex | grok-build | cursor | pi
  default_user_communication: chat-preview | local-tui | ide | ci-only
```

If any field is unknown at PRD time, write `unknown` or `tbd` rather than guessing — the audit treats explicit unknowns as gaps to fill, not as silent assumptions to act on. Do not put incidental executor detail in §01–§14; that belongs on tickets.

---

## §01 — Vision (audit section id: `01-vision`)

What problem does this project solve, who benefits, and what changes when it ships?

- **Problem**: Concrete pain point or opportunity, with evidence — usage data, support tickets, a named workflow that's broken, a regulatory deadline. Not "users want X".
- **Target users**: Primary persona (named, with one realistic flow), secondary persona, anti-persona (who this is explicitly *not* for).
- **Impact**: Observable change in user behavior, system behavior, or business metric. State the metric AND the baseline.
- **Success in one sentence**: "When this ships, ..."

Vision blocks the architect's `match` step. A PRD with no vision returns a critical gap.

---

## §02 — Stakeholders (audit section id: `02-stakeholders`)

Name the humans who own each axis. Roles, not just titles.

| Role | Person / handle | Decision authority |
|------|-----------------|---------------------|
| Product owner | … | Scope, prioritisation, acceptance sign-off |
| Tech lead | … | Architecture, model-diversity matrix |
| Security owner | … | Threat model, secrets policy |
| Ops / SRE | … | SLO targets, on-call, runbook approval |
| Cost owner | … | Burn budget, cost-per-FR ceiling |
| Operator (dsf) | … | Phase-start approvals, audit response |

The audit treats `02-stakeholders` as critical when the project is multi-person; a solo-dev PRD may collapse all rows to one name but MUST still list the table — the columns are the contract, not the row count.

---

## §03 — Glossary (audit section id: `03-glossary`)

Domain terms used in the PRD, defined once. The architect's intake step uses the glossary to disambiguate intent_keywords (e.g. "tenant" in a SaaS PRD vs. "tenant" in a Django legacy retrofit).

| Term | Definition |
|------|-----------|
| <term> | <one-sentence definition with the project's specific meaning> |

A bare "see Wikipedia" is not a definition. Write the meaning *as this project uses it*.

---

## §04 — User Personas (audit section id: `04-user-personas`)

For each persona named in §01:

- **Name + role**: e.g. "Priya, freelance bookkeeper, 8 small-business clients"
- **Goal**: What they're trying to accomplish in one sentence
- **Context**: When/where they use the product (mobile commute, desk session, batch-end-of-month)
- **Constraints**: Time, technical literacy, regulatory, hardware
- **Pain today**: What's broken about how they do this now

Anti-personas (who this is NOT for) get the same shape — explicitly. The architect treats anti-personas as inputs to the `out-of-scope` gate.

---

## §05 — Functional Requirements (audit section id: `05-functional-requirements`)

This is the load-bearing section. Each FR is a self-contained block with **every sub-section filled**. A PRD with FRs that omit acceptance criteria, budgets, or security considerations returns gaps even if other sections are present.

Use RFC 2119 keywords (MUST, SHALL, SHOULD, MAY).

### FR-001 — <one-line title>

```yaml
fr_id: FR-001
title: "<short title>"
criticality_tier: critical | standard | infrastructure-only   # manifesto v0.6 §08
priority: shall | should | may
status: open
links: []                                                      # other FR ids it depends on
```

**Description**: What the feature does, in user-observable terms. ≤ 100 words. Plain prose.

**Acceptance criteria** (Gherkin — see `knowledge.discipline.acceptance`):

```gherkin
Scenario: Happy path
  Given <named precondition>
  When <named action>
  Then <observable outcome>

Scenario: Named error case
  Given <named precondition>
  When <invalid action>
  Then <observable error response>
```

Every FR has at least one happy path and at least one named error scenario. "Should handle errors gracefully" is not a scenario.

**Performance budget** (if applicable — cite `knowledge.discipline.performance`):

| Metric | Target | Verified by |
|--------|--------|-------------|
| p50 latency | < N ms | TST-PERF-001 |
| p95 latency | < N ms | TST-PERF-001 |
| Throughput | N rps sustained | TST-LOAD-001 |

If perf isn't a load-bearing concern for this FR, write `n/a` with one sentence justifying — do not omit.

**Cost budget** (cite `knowledge.discipline.cost-discipline`):

| Class | Ceiling | Notes |
|-------|---------|-------|
| Per-request cost | $ N | LLM tokens + compute |
| Monthly burn (this FR) | $ N | At expected request volume |
| Cost-per-FR completion | < $ N | Architect compose budget |

For LLM-routing FRs, declare a provider-neutral model substitution policy (for example frontier → balanced → economy), the quality floor that prevents substitution, and the current model mapping. Do not bake vendor model names into the enduring requirement unless a specific model is itself a product constraint.

**Security considerations** (cite `knowledge.discipline.security-discipline`):

- Threat model: what an attacker would target and how this FR resists it
- AuthN/AuthZ requirements
- Data sensitivity class (none / PII / PCI / PHI / regulated)
- Secrets touched
- Least-privilege requirement on the agent that implements it

**Eval criteria** (if this FR ships probabilistic output — cite `knowledge.discipline.eval-gates`):

- Held-out set: location, size, refresh cadence
- Primary metric: <name> ≥ <floor>
- Regression band: ≤ N% drop vs. baseline
- Per-PR gate: pass/fail

For non-probabilistic FRs, write `n/a — deterministic` rather than omit.

**Observability requirements** (cite `knowledge.discipline.observability-discipline`):

- Structured log events emitted (event names, fields, PII redaction)
- Metrics emitted (RED/USE — request rate, error rate, duration; or utilisation, saturation, errors)
- Trace span boundaries
- SLO contribution (availability % / latency budget)
- Dashboard panel (which Atlas panel this FR's signals surface in)

### FR-002 — <next FR>

…repeat the full block.

---

## §06 — Non-Functional Requirements (audit section id: `06-non-functional-requirements`)

Cross-cutting constraints that apply to the system, not to one FR. Each NFR links to at least one verifying test.

| ID | Category | Requirement | Metric / Target | Priority | Verified by |
|----|----------|-------------|-----------------|----------|-------------|
| NFR-001 | Performance | API latency | p95 < 200ms, p99 < 500ms | SHALL | TST-PERF-001 |
| NFR-002 | Scalability | Concurrent users | 1,000 sustained | SHOULD | TST-LOAD-001 |
| NFR-003 | Security | AuthN / AuthZ | OAuth 2.1 + PKCE, RBAC | SHALL | TST-SEC-001 |
| NFR-004 | Availability | Uptime | 99.9% rolling 30-day | SHOULD | SLO-001 |
| NFR-005 | Observability | Structured logging | JSON, OpenTelemetry traces | SHALL | TST-OBS-001 |
| NFR-006 | Privacy | PII handling | Redacted in logs, encrypted at rest | SHALL | TST-SEC-002 |
| NFR-007 | Accessibility | WCAG conformance | WCAG 2.2 AA | SHOULD | TST-A11Y-001 |
| NFR-008 | Supply chain | Dep provenance | SBOM published per release | SHALL | TST-SUPPLY-001 |
| NFR-009 | Reproducibility | Deterministic builds | Lockfile + pinned base image | SHALL | TST-BUILD-001 |
| NFR-010 | Cost ceiling | Monthly burn | < $ N | SHALL | DASHBOARD-COST |

Drop rows that genuinely don't apply (e.g. accessibility for a backend-only service); say so explicitly with a one-line note rather than silently omitting.

---

## §07 — UI/UX (audit section id: `07-ui-ux`)

For projects with a user-facing surface (web, mobile, CLI, voice). If headless, write a one-line "no UI surface; consumed via <API/CLI/event-bus>" and move on.

- **Surface**: Web (browser targets), mobile (iOS/Android, native/PWA), CLI (terminal flavour), voice
- **Key flows**: Numbered, each with a screen-by-screen description or wireframe link
- **Component library / design system**: shadcn/ui, Material, custom, none
- **Accessibility floor**: WCAG 2.2 AA + any project-specific requirements
- **Internationalisation**: locales supported at launch, plural-rule handling, RTL

For each key flow, define the visible success, loading, empty, validation-error, permission-denied, dependency-failure, and offline/degraded states that apply. Name responsive breakpoints, keyboard behavior, and visual references precisely enough that implementation can be reviewed without inventing product behavior.

Embed the wireframes or flow diagrams in `docs/design/` and link them.

---

## §08 — System Architecture (audit section id: `08-system-architecture`)

The first of the three required diagrams lives here.

### 8.1 Tech Stack

| Layer | Technology | Version pin | Rationale |
|-------|-----------|-------------|-----------|
| Language | … | … | … |
| Framework | … | … | … |
| Database | … | … | … |
| Cache / Queue | … | … | … |
| Hosting | … | … | … |
| CI/CD | … | … | … |

Version pins MUST name their evidence source (lockfile, toolchain file, container digest, or platform runtime). For brownfield work, record the current version separately from the target version; do not let the PRD imply an upgrade that is not in scope.

### 8.1.1 Repository and brownfield context

For `brownfield` and `missions` directions, give the implementing agent a verified map of the existing system. For greenfield work, state `n/a — no repository exists yet` and name the intended repository root.

| Concern | Current evidence | Required treatment |
|---------|------------------|--------------------|
| Repository root / monorepo package | `<path>` | Where implementation work starts |
| Relevant entry points | `<paths>` | Files to inspect before designing |
| Existing behavior | `<test, fixture, trace, or screenshot>` | Behavior to preserve or intentionally change |
| Compatibility surface | `<API, schema, event, CLI, browser>` | Backward-compatibility promise |
| Protected or generated paths | `<paths>` | Do not edit, or edit only via named generator |
| Known technical debt | `<issue or path>` | In scope, tolerated, or explicitly out of scope |

Paths and behavior in this table MUST be verified against the repository when the PRD is approved. If repository evidence conflicts with the PRD, record a decision in Appendix B rather than silently choosing one.

### 8.2 Required diagram — `architecture` (audit diagram id: `architecture`)

A high-level component diagram showing services, boundaries, and process boundaries. Embed Mermaid / PlantUML / image inline.

```mermaid
flowchart LR
  user --> edge[Cloudflare Worker]
  edge --> db[(D1)]
  edge --> kv[(KV)]
```

The audit looks for the literal token `architecture` in this section, the diagram being present (Mermaid block, image link, or embedded SVG), and a one-paragraph readback of what the diagram shows. Diagram-without-prose fails — agents read prose better than they parse diagrams.

### 8.3 Model & Persona Plan

For projects that route LLM calls in production, declare which model class handles which role (planner / implementer / verifier / auditor). Cross-references the model-diversity matrix in §00 front matter.

---

## §09 — Data Model (audit section id: `09-data-model`)

Schemas, not prose. The architect's compose step prefers concrete schemas over described shapes.

- **API contracts**: OpenAPI 3.1 at `docs/contracts/openapi.yaml` (path relative to the project's repo)
- **Event / message schemas**: JSON Schema or Avro at `docs/contracts/events/`
- **Domain models**: Pydantic v2 (Python) / Zod (TS) / serde (Rust) — single source of truth named here
- **Persistence schema**: DDL or ORM model files
- **Sample payloads**: At least one valid + one invalid example per contract, under `tests/fixtures/contracts/`
- **Data lifecycle**: Classification, system of record, retention, deletion/export behavior, residency, and backup/restore expectations
- **Schema evolution**: Forward/backward compatibility window, migration owner, backfill strategy, and rollback or roll-forward rule

Include the entity-relationship sketch if the data model is non-trivial.

---

## §10 — Integration Surface (audit section id: `10-integration-surface`)

The second and third required diagrams live here.

### 10.1 External integrations

| System | Purpose | Auth model | Rate limits | Timeout / retry / idempotency | Failure mode | Owner |
|--------|---------|------------|-------------|-------------------------------|--------------|-------|
| Stripe | Subscription billing | API key (rotatable) | 100 rps | 5s / bounded exponential / idempotency key | Circuit breaker → degraded checkout | … |
| Resend | Transactional email | API key | 100/day free tier | 5s / 3 attempts / message id | Queue → retry | … |

### 10.2 Required diagram — `data-flow` (audit diagram id: `data-flow`)

A diagram showing how data moves through the system at runtime — request to response, event to handler, batch to sink.

```mermaid
sequenceDiagram
  user->>worker: POST /signup
  worker->>d1: INSERT user
  worker->>resend: send magic link
  resend-->>user: email
```

### 10.3 Required diagram — `integration-surface` (audit diagram id: `integration-surface`)

A diagram showing every external system the project touches in production — the *attack surface and dependency surface combined*.

```mermaid
graph LR
  app[Our Worker] --> stripe[Stripe]
  app --> resend[Resend]
  app --> gh[GitHub App]
  app --> llm[Configured LLM provider]
```

The integration-surface diagram is the security review's anchor. Every node here is a threat model entry in §05 FR security blocks.

---

## §11 — Operational Concerns (audit section id: `11-operational-concerns`)

### 11.1 Deployment

- Strategy (blue-green / rolling / canary / immutable) and rationale
- Environment matrix (dev / staging / prod) with config provenance
- Rollback procedure with success criteria

### 11.2 Monitoring

- Health endpoints (`/healthz`, `/readyz`) and what they actually check
- Golden signals + alert thresholds (RED / USE)
- Log retention, trace sampling, metric cardinality budget

### 11.3 Incident response

- Runbook per failure mode in `docs/runbooks/`
- On-call rotation, escalation, SLA, SLO error budgets

### 11.4 Rollout and rollback

- Release unit and dependency order
- Feature-flag or compatibility strategy
- Canary cohort, observation window, and promotion criteria
- Rollback trigger, maximum rollback time, and data-recovery implications
- Irreversible steps and the human approval required before each one

### 11.5 Verification contract

List commands exactly as they run from the declared repository root. A test ID without an executable command is not sufficient for an implementation agent.

| Check | Command | Expected result | Required environment | Evidence retained |
|-------|---------|-----------------|----------------------|-------------------|
| Fast feedback | `<lint/type/unit command>` | Exit 0 | Local / no secrets | Terminal summary |
| Acceptance | `<acceptance command>` | All mapped scenarios pass | Test environment | Test report path |
| Build | `<build command>` | Reproducible artifact | Pinned toolchain | Artifact digest |
| Security | `<scan command>` | No findings above threshold | Declared scanner | SARIF/report path |
| Migration | `<dry-run command>` | Forward + rollback/roll-forward proven | Ephemeral DB | Migration log |

If a check cannot run locally, name the CI job, required credentials, responsible owner, and how the agent can distinguish "not run" from "passed". Never treat an unavailable check as a pass.

### 11.6 Atlas dashboard panels (manifesto v0.6 §07.5)

Declare which metrics each of the four Atlas panels surfaces:

```yaml
dashboard:
  throughput:
    - frs_landed_per_day
    - mutation_kill_rate_critical_modules
  latency:
    - fast_verifier_p95
    - deep_review_p95
  cost:
    - tokens_per_fr
    - monthly_burn_usd
  quality:
    - contract_conformance_matrix
    - audit_findings_open_by_severity
```

---

## §12 — Acceptance Scenarios (audit section id: `12-acceptance-scenarios`)

The full Gherkin set lifted from §05 FR blocks, plus cross-FR scenarios (workflows that exercise multiple FRs). The architect's compose step writes these as `.feature` files in the protected `features/` path (see `knowledge.discipline.acceptance`).

```gherkin
Feature: FR-001 <title>
  As a <persona from §04>
  I want <capability from §05>
  So that <outcome from §01 success metric>

  Scenario: …
```

Per `knowledge.discipline.acceptance`, scenarios in this section are **protected paths**. CODEOWNERS guards them; agents may write them, but may not silently delete or weaken them.

### 12.1 Requirement traceability

Maintain this matrix as the compact completion ledger. Every SHALL requirement maps to one or more Linear tickets, observable acceptance, executable verification, and production evidence. A row is complete only when all applicable cells contain durable IDs or paths.

| Requirement | Linear ticket(s) | Acceptance scenario(s) | Test / eval | Verification command or CI job | Telemetry / SLO | Rollout gate | Status |
|-------------|------------------|------------------------|-------------|--------------------------------|-----------------|--------------|--------|
| FR-001 | `<TEAM-123, TEAM-124>` | AC-FR-001-01, AC-FR-001-02 | TST-001 | `<command>` | `metric.name` / SLO-001 | GATE-001 | planned |
| NFR-001 | `<TEAM-124>` | AC-NFR-001-01 | TST-PERF-001 | `<command>` | latency SLO | GATE-002 | planned |

Use stable IDs. Do not infer completion from code presence alone; link the evidence that proves the behavior.

---

## §13 — Cost Envelope (audit section id: `13-cost-envelope`)

Per `knowledge.discipline.cost-discipline`, declare the project's monthly burn ceiling and the breakdown:

| Class | Component | Monthly ceiling | Notes |
|-------|-----------|-----------------|-------|
| Fixed | Hosting (Workers / Modal / etc.) | $ N | Pinned-tier subscription |
| Fixed | Observability (logs + traces) | $ N | Retention + cardinality |
| Variable | LLM tokens (frontier / balanced / economy mix) | $ N | At expected request volume |
| Variable | DB ops (D1 reads/writes / Postgres) | $ N | |
| Variable | Egress | $ N | |
| Capex | Initial development (frontier-tier composition) | $ N | One-time, architect compose phase |

**Per-FR cost ceilings**: stated in §05 FR blocks; this section is the rollup.

**Economic governor**: declare the per-call cost ceiling above which the architect refuses to compose ("we cannot afford to operate this").

---

## §14 — Out of Scope (audit section id: `14-out-of-scope`)

Explicit anti-requirements. The architect treats this list as authoritative; if a downstream step proposes a capability listed here, it stops and surfaces the conflict.

- We are **NOT** building <capability>. Rationale: <one sentence>.
- We are **NOT** integrating with <system>. Rationale: <one sentence>.
- We are **NOT** supporting <use case>. Rationale: <one sentence>.

A PRD with no §14 returns a critical audit gap. The absence of declared boundaries is itself a contract failure — the architect cannot compose against an unbounded scope.

---

## Linear ticket compilation configuration

```yaml
ticketing:
  linear_team_key: ABCD
  linear_project: "<project name or id>"
  linear_milestone: "<milestone or n/a>"
  issue_template: "PRD SDD/TDD Delivery Ticket"
  initial_label_prefix: prd
  default_status: backlog
  target_cycle: "<cycle or unassigned>"
  decomposition:
    parent_unit: functional-requirement
    child_unit: vertical-outcome-slice
    use_blocking_relations: true
    require_human_ticket_review: true
  execution_defaults:
    executor_profiles_doc: HARNESS-PROFILES.md
    require_exact_prompt: true
    require_independent_verifier: true
    require_results_proven_analysis: true

notifications:
  channel: "<slack | teams | telegram | email | none>"
  destination: "<channel, address, or n/a>"
```

The normal mapping is one Linear parent issue per functional requirement or cohesive capability, with focused vertical slices as sub-issues. Use explicit `blocked by` / `blocks` relations for execution order; a parent/sub-issue relationship expresses containment, not dependency. Apply labels explicitly to sub-issues when required because team/project inheritance does not imply label inheritance.

Ticket creation is an external write. Generate and review the complete ticket pack before creating or updating issues in Linear. For corp-SSH / strict-airgap projects, substitute the approved on-prem issue system and notification channel while preserving the same decomposition and traceability contract.

---

## Appendix A — Audit conformance checklist

Before submitting this PRD to the architect, verify:

- [ ] §00 front matter declares direction, deployment_mode, posture, stack_signals, model_diversity, intent_keywords
- [ ] §01 names a primary persona, an anti-persona, and a one-sentence success statement
- [ ] §02 lists the stakeholder table (rows may collapse to one name for solo projects)
- [ ] §03 glossary defines every project-specific term used elsewhere
- [ ] §04 names at least one persona with a concrete flow
- [ ] §05 has at least one FR; every FR has acceptance criteria + budgets + security + observability filled (or `n/a` with one-line justification)
- [ ] §06 NFR table has the canonical categories
- [ ] §07 UI/UX section is present (even if "no UI surface")
- [ ] §08 includes an `architecture` diagram with prose readback
- [ ] §08 maps the verified repository/current behavior for brownfield or missions work
- [ ] §09 names the data contract format and points to the schema files
- [ ] §09 declares data lifecycle and schema-evolution/rollback rules
- [ ] §10 includes both `data-flow` and `integration-surface` diagrams
- [ ] §10 declares timeout, retry, idempotency, and degraded behavior for each integration
- [ ] §11 declares deployment, monitoring, incident response, rollout/rollback, exact verification commands, and Atlas dashboard panels
- [ ] §12 lifts the full Gherkin set into protected-path scenarios and maps every SHALL requirement in the traceability table
- [ ] §13 declares a monthly burn ceiling and per-FR cost rollup
- [ ] §14 explicitly enumerates out-of-scope capabilities

A PRD passing every box above returns audit verdict `clean` with high confidence.

This checklist covers architect audit only. Linear-ready decomposition additionally requires every gate in Appendix B.

---

## Appendix B — Linear ticket decomposition contract

This appendix is additive; it does not create a fifteenth audit section. Complete it before exploding the approved PRD into Linear. The PRD remains the detailed product and system specification. `LINEAR-TICKET-TEMPLATE.md` is the compilation target: each approved ticket carries only the context needed to deliver and prove one focused outcome.

### B.1 Source-of-truth order

Use this precedence when authoring and executing tickets:

1. Approved decisions and amendments recorded after the PRD version named by the ticket
2. This approved PRD and its explicit out-of-scope list
3. Versioned API, event, persistence, security, and design contracts linked by the PRD
4. The approved Linear ticket, which narrows scope but MUST NOT silently override items 1–3
5. Existing implementation, tests, comments, or older tickets, treated as evidence rather than authority when they conflict

Any material conflict is a blocker until the named owner decides it. Record the resolution as a durable decision and update affected tickets before implementation resumes.

### B.2 Decomposition rules

1. Create a parent issue for each substantial FR or cohesive capability. Keep a small FR as one implementation issue when splitting it would create coordination without independent value.
2. Make child issues vertical outcome slices: behavior + code + tests/evals + telemetry + documentation/contract changes required to prove that behavior. Do not create separate "write tests later" tickets for an implementation that is expected to follow TDD.
3. Give every ticket one observable outcome, one coherent write set, and a change that can be reviewed, merged, and reverted independently.
4. Create a time-boxed discovery/decision ticket only when an unresolved fact blocks safe specification. Its deliverable is evidence plus an approved decision—not production code disguised as a spike.
5. Represent execution order with explicit blocking relations. Parent/sub-issue structure expresses containment and reporting, not sequencing.
6. Repeat or reference applicable NFRs in every ticket they constrain. A ticket cannot ignore security, performance, accessibility, data, cost, or observability requirements merely because they are cross-cutting.
7. Two tickets are parallel-safe only when their write sets do not overlap and any shared interface is already versioned and approved.
8. If a ticket cannot be understood without reading most of the PRD, it is not yet focused enough. Add the missing local context or split the outcome further.

### B.3 Proposed ticket graph

Use temporary IDs until Linear creates canonical issue IDs. Review this graph before any external write.

| Temp ID | Type | Parent | Focused outcome | Source IDs | Blocked by | Expected write set | Estimate | Risk |
|---------|------|--------|-----------------|------------|------------|--------------------|----------|------|
| TKT-FR001 | parent | none | `<capability outcome>` | FR-001 | none | n/a | `<team scale>` | medium |
| TKT-FR001-01 | implementation | TKT-FR001 | `<vertical outcome>` | FR-001, AC-FR-001-01, NFR-003 | `<temp IDs or none>` | `<paths>` | `<team scale>` | medium |
| TKT-DEC001 | discovery | `<parent or none>` | `<decision produced>` | DEC-001 | none | `docs/decisions/<id>.md` | `<time box>` | low |

After ticket creation, replace temporary IDs in §12.1 and the ticket pack with Linear IDs. Ensure every SHALL requirement and acceptance scenario is covered and that no ticket introduces behavior listed in §14.

### B.4 Mandatory ticket content

Every implementation issue MUST use `LINEAR-TICKET-TEMPLATE.md` and contain:

- PRD version plus FR/NFR/acceptance/decision traceability
- A single observable outcome, explicit in-scope and out-of-scope boundaries, and expected write set
- Verified current-state evidence for brownfield work
- An SDD contract: target behavior, components, interfaces, data/control flow, invariants, failure states, compatibility, and relevant security/performance/observability constraints
- A TDD contract: test inventory, fixtures and boundaries, first expected failing signal, minimal passing behavior, refactor invariants, and exact commands
- An execution assignment: executor, model, role, retrieval mode, skills in load order, exact prompt, stop conditions, authorized external writes, user-communication mode, and a verifier whose independence matches the intensity policy (fresh context for standard; separate execution identity — and preferably a different model family or vendor — for strict)
- Acceptance scenarios copied or narrowed without weakening the protected PRD criteria
- Dependency relations, rollout/rollback conditions, and retained evidence
- A binary definition of done, a required completion report, and a results-proven analysis the implementer cannot self-accept

The ticket should specify outcomes and locked constraints in detail without prescribing incidental implementation choices that remain safely reversible.

### B.5 Ticket quality gate

Before creating or approving the Linear ticket pack, verify:

- [ ] Every SHALL requirement and acceptance scenario maps to at least one ticket; every ticket maps back to approved source IDs
- [ ] Parent/sub-issue containment and blocking dependencies form an acyclic, reviewable graph
- [ ] Each implementation ticket is a vertical, independently provable outcome rather than a horizontal layer or vague activity
- [ ] The SDD section settles public behavior, interfaces, invariants, data, error/degraded states, and applicable NFRs
- [ ] The TDD section names tests/evals, fixtures, red/green/refactor evidence, exact commands, evidence actors, and thresholds
- [ ] Every implementation ticket names executor, model, skills, retrieval mode, exact prompt, stop conditions, authorized external writes, and a risk-appropriate independent verifier
- [ ] UI-visible tickets require desktop + mobile render proof, console cleanliness, interaction observation, and production-build smoke—not HTTP 200
- [ ] Unknowns affecting behavior, security, data loss, compliance, cost, or irreversible architecture have decision tickets and block dependent work
- [ ] Estimates, priority, labels, project, milestone/cycle, owner/reviewer expectations, and risk are explicit
- [ ] The full pack has been reviewed by the relevant product and technical owners before tickets are written to Linear
- [ ] An implementation model can execute one ticket using its linked contracts without receiving the full PRD as an undifferentiated prompt

### B.6 Ticket pack output

Generate the ticket pack as reviewable Markdown before synchronizing to Linear:

```text
linear-ticket-pack/
  README.md                 # PRD version, decomposition rationale, graph, coverage summary
  TKT-FR001.md              # parent issue
  TKT-FR001-01.md           # focused implementation issue
  TKT-DEC001.md             # optional blocking decision issue
```

The pack README MUST report uncovered requirements, orphan tickets, dependency cycles, unresolved blocking decisions, and the human approval state. A generation run with any such unresolved condition is a draft, not a Linear-ready result.

---

## Appendix C — Executor and execution assignment

This appendix is additive; it does not create a fifteenth audit section. Product behavior stays in §01–§14. **How** a ticket is executed—which TUI or sandbox, which model, which skills, which literal prompt, who verifies—lives on the Linear issue and in `HARNESS-PROFILES.md`.

Grok Build, Claude Code, Codex, and Cursor are not interchangeable runtimes. They see different files, talk to different users, and can prove different kinds of done. Assign the executor that can actually produce the evidence the ticket's acceptance scenarios require.

### C.1 Source-of-truth order for execution

1. The ticket's `execution` block (executor, model, retrieval mode, skills, exact prompt, authorized writes)
2. `HARNESS-PROFILES.md` for that executor
3. Repository `AGENTS.md` working agreement
4. The ticket SDD/TDD/DoD contract (Appendix B)
5. This PRD, only through the ticket's linked source IDs

An executor-profile default MUST NOT widen ticket scope or weaken a protected acceptance scenario.

### C.2 Required execution fields on every implementation ticket

| Field | Purpose |
|-------|---------|
| `executor` | Worker runtime: `grok-build` \| `claude-code` \| `codex` \| `cursor` \| `human` \| `none` (parents). Not the HARNESS *product*. |
| `required_capabilities` | What SOFTWARE needs (preview, browser, shell). FACTORY resolves these to an executor. |
| `model` / `capability_tier` / `vendor` / `model_family` / `role` | Who implements. Tier is cost/quality, **not** independence. |
| `execution_context_id` | `fresh` vs `inherited`. Independence lives here + policy, not a weaker tier. |
| `skills` | Executor-local instruction packs, load order, stop if missing |
| `exact_prompt` | Literal text given to the executor; do not paraphrase at runtime |
| `retrieval_mode` | `direct-links` (frozen ticket + revision-pinned links only) \| `shared-graph` (owner-downselected graph, cited retrieval only, reachability proven in prep) |
| `stop_conditions` | When to halt instead of inventing a decision |
| `authorized_external_writes` | Default `none`; PRs, Linear writes, deploys are explicit |
| `user_communication` | `chat-preview` for Grok Build; `local-tui` / `ide` / `ci-only` otherwise |
| `verifier_executor` / `verifier_model` | Risk-based; see intensity policy |
| `freeze` / `closure` | Frozen envelope pins PRD, decisions, contracts, factory, executor-profile, addenda revisions and the exact-prompt digest; owner or authorized-automation closes |
| `evidence_actor` | `agent` \| `ci` \| `human` per verification command |

### C.3 Skill mapping at decomposition time

When exploding FRs into tickets, map surfaces to the implementing executor's skills. For Grok Build:

| PRD surface | Grok Build skills to name on the ticket |
|-------------|-----------------------------------------|
| §07 UI/UX, DOM chrome, forms, HUD | `design-ui` |
| Game / canvas / 3D | `building-games` (+ `design-ui` for overlay chrome) |
| WASD / vehicle / flight | `controls` before any movement code |
| Accounts / per-user data | `auth` — only if a SHALL requirement names accounts |
| Durable shared Postgres | `neon` |
| Viewer Google/Microsoft/Notion data | `app-data` |
| Share card / brand assets | `og` (subagent; not on the implementation critical path) |
| Production LLM / Imagine / voice calls | `xai-api` |
| Generated sprites / maps | `generate2dsprite` / `generate2dmap` only when those tools exist |

Auth and database stay **off** unless a SHALL requirement names accounts, per-user data, or durable shared state. "Users" in a persona is not a reason to add sign-in.

### C.4 Grok Build constraints the ticket pack must respect

Grok Build's product user is in chat and a live preview. They have no shell. Tickets assigned to `grok-build` MUST:

- Use `user_communication: chat-preview`
- Make the **agent** the evidence actor for commands, screenshots, and interaction
- Require desktop + mobile render proof and production-build smoke for UI-visible outcomes
- Forbid asking the user to run commands, open localhost, or paste logs
- Stay inside the allowed write set; treat platform paths (`public/__grok/**`, `server/**`) as protected unless a decision says otherwise
- Name `authorized_external_writes` before any GitHub PR, Linear mutation, or deploy
- Fit a previewable web/product slice. Native toolchains, corp-SSH-only repos, and air-gapped proof belong on another executor

Exact runtime rules live in `HARNESS-PROFILES.md#grok-build`. Do not copy them into every FR.

### C.5 Results-proven close

A ticket is not done when the implementer says the tests passed. Close only when §14 of `LINEAR-TICKET-TEMPLATE.md` is filled from artifacts and the named verifier accepts. HTTP 200 is not render proof. A skipped check is `not run`.

### C.6 Decomposition checklist additions

- [ ] Every implementation ticket has a complete `execution` block and §13 restatement
- [ ] Verifier independence matches the intensity policy: fresh context (standard); separate execution identity, preferably different family/vendor, plus auditor (strict)
- [ ] Skills exist in the assigned executor; load order is explicit
- [ ] Exact prompt is literal, scoped to one issue, and forbids PRD-wide expansion
- [ ] Grok Build tickets are preview-provable and do not require the chat user to operate a terminal
- [ ] UI-visible tickets include render, interaction, and production-build evidence rows
- [ ] `examples/TKT-EXAMPLE.md` shape was used as the calibration for detail, not as product content

---

## Appendix D — Orchestrator, harness prep, and living tickets

This appendix is additive; it does not create a fifteenth audit section and it does not belong in §01–§14. Product behavior stays in the PRD. **Who drives development, with which authorized resources, and how tickets stay true as code lands** lives in:

| Artifact | Role |
|----------|------|
| `TICKET-DEVELOPMENT-PROCESS.md` | Orchestrator selection, three resource layers, harness-prep wave, intensity bands, replan protocol |
| `FACTORY.md` (from `FACTORY.example.md`) | User-chosen driving TUI/model, tracker, owner downselect |
| `RESOURCE-CATALOG.md` (from `RESOURCE-CATALOG.example.md`) | Living SOTA universe; not permission |
| `HARNESS-PREP-TICKET-TEMPLATE.md` | Factory-enabling tickets that block product work |
| `LINEAR-TICKET-TEMPLATE.md` | Deterministic development tickets |
| `HARNESS-PROFILES.md` | Per-TUI proof and communication contract |

The owner chooses the orchestrator (`grok-build`, `claude-code`, `codex`, `cursor`, `pi`, or `human`). The orchestrator authors tickets from the downselect, including parallel vs sequential waves. It replans **backlog** tickets when implementation findings invalidate them. It does not silently rewrite in-progress tickets, and it does not let implementers self-close.

Do not explode product FRs until the harness-prep wave (including a calibration slice) has passed.

---

*PRD Template v3.4 — v3 architect-audit contract preserved; ticket decomposition + executor assignment + capability resolution + ticket-development process verified 2026-08-27.*
*See `corpus/knowledge/PRD-AUDIT-GUIDE.md` for what each verdict means and how to respond to `guided` or `pause`.*
*See `corpus/knowledge/exemplar-prds/` for worked examples that pass `clean`.*
*See `HARNESS-PROFILES.md` for Grok Build, Claude Code, Codex, Cursor, Pi, and human runtime contracts.*
*See `TICKET-DEVELOPMENT-PROCESS.md` for orchestrator selection, harness prep, and living backlog.*
