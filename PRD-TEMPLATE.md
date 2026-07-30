---
id: knowledge.reference.prd-template-v3
type: reference
title: "PRD Template (v3 — architect-audit conformant)"
description: "Canonical PRD template the architect's audit step validates against. v3 aligns the section numbering to the audit prompt contract (14 numbered sections + 3 required diagrams), formalises per-FR acceptance/budget/security/observability/eval blocks, and adds explicit deployment-mode, direction, out-of-scope, and stack-signals declarations the intake step reads."
provenance: dsf-authored/corpus/knowledge/PRD-TEMPLATE.md
last_verified_against:
  claude-code: 2026-05-28
  architect-audit-prompt: 2026-05-28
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
---

# Product Requirements Document (PRD) — Template v3

> **The architect's audit step is the first gate every PRD passes through.** It scores against the manifesto v0.6 §07 PRD-TEMPLATE contract: 14 numbered sections, three required diagrams, and per-FR acceptance criteria + budgets + security + observability. A PRD that conforms to this template returns audit verdict `clean`. A PRD that omits sections returns `guided` with a `gaps` list. A PRD that isn't recognisably a PRD draft returns `pause`.
>
> This template is canonical. The section IDs (`01-vision`, `02-stakeholders`, …, `14-out-of-scope`) are the exact strings the audit emits in its `gaps[].section_id` field. Keep them. The diagram names (`architecture`, `data-flow`, `integration-surface`) are likewise the exact strings the audit emits in `diagrams_missing[]`.

---

## §00 — Front matter (declarations the architect reads first)

Every PRD MUST declare these YAML-style fields in a fenced `yaml` block at the top of `01-vision.md` (or at the head of a monolithic PRD file). The architect's intake step reads them deterministically; do not embed them in prose.

```yaml
prd:
  project_name: "<the project's working name>"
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
  verifier: <vendor.model — different class>
  auditor: <vendor.model — different vendor>

intent_keywords:                                     # 5-15, single-noun, lowercase
  - <keyword>
  - <keyword>
```

If any field is unknown at PRD time, write `unknown` or `tbd` rather than guessing — the audit treats explicit unknowns as gaps to fill, not as silent assumptions to act on.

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

For LLM-routing FRs, declare the model substitution lever (Opus → Sonnet → Haiku) as the primary cost knob.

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

Include the entity-relationship sketch if the data model is non-trivial.

---

## §10 — Integration Surface (audit section id: `10-integration-surface`)

The second and third required diagrams live here.

### 10.1 External integrations

| System | Purpose | Auth model | Rate limits | Failure mode | Owner |
|--------|--------|-----------|-------------|--------------|-------|
| Stripe | Subscription billing | API key (rotatable) | 100 rps | Circuit breaker → degraded checkout | … |
| Resend | Transactional email | API key | 100/day free tier | Queue → retry | … |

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
  app --> anthropic[Anthropic API]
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

### 11.4 Atlas dashboard panels (manifesto v0.6 §07.5)

Declare which metrics each of the four Atlas panels surfaces:

```yaml
dashboard:
  throughput:
    - frs_landed_per_day
    - mutation_kill_rate_critical_modules
  latency:
    - haiku_verifier_p95
    - ultrareview_p95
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

---

## §13 — Cost Envelope (audit section id: `13-cost-envelope`)

Per `knowledge.discipline.cost-discipline`, declare the project's monthly burn ceiling and the breakdown:

| Class | Component | Monthly ceiling | Notes |
|-------|-----------|-----------------|-------|
| Fixed | Hosting (Workers / Modal / etc.) | $ N | Pinned-tier subscription |
| Fixed | Observability (logs + traces) | $ N | Retention + cardinality |
| Variable | LLM tokens (Opus / Sonnet / Haiku mix) | $ N | At expected request volume |
| Variable | DB ops (D1 reads/writes / Postgres) | $ N | |
| Variable | Egress | $ N | |
| Capex | Initial dev (Opus-tier composition) | $ N | One-time, architect compose phase |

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

## Linear + notification channel mapping

```yaml
ticketing:
  linear_team_key: ABCD
  initial_label_prefix: dsf

notifications:
  channel: telegram
  bot_handle: "@my_project_bot"
  channel_id: -100123456789
```

For corp-SSH / strict-airgap projects, substitute internal Slack + on-prem Jira. The architect's intake step reads `deployment_mode` + `network_posture` from §00 and picks the appropriate variant.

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
- [ ] §09 names the data contract format and points to the schema files
- [ ] §10 includes both `data-flow` and `integration-surface` diagrams
- [ ] §11 declares deployment, monitoring, incident response, Atlas dashboard panels
- [ ] §12 lifts the full Gherkin set into protected-path scenarios
- [ ] §13 declares a monthly burn ceiling and per-FR cost rollup
- [ ] §14 explicitly enumerates out-of-scope capabilities

A PRD passing every box above returns audit verdict `clean` with high confidence.

---

*PRD Template v3 — aligned to architect audit prompt 2026-05-28.*
*See `corpus/knowledge/PRD-AUDIT-GUIDE.md` for what each verdict means and how to respond to `guided` or `pause`.*
*See `corpus/knowledge/exemplar-prds/` for worked examples that pass `clean`.*
