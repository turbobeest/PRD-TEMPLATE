# PRD Execution Handoff — Template

Use this document after a PRD is approved and before an implementation agent starts a bounded work slice. It is a compiled handoff, not a second source of product truth: include only the context needed for this slice, preserve stable requirement IDs, and link back to the approved PRD and contracts.

Delete instructional prose when filling the template. Use `n/a — <reason>` for an inapplicable block. Do not replace an unresolved product, safety, data, public-contract, cost, or irreversible-architecture decision with a guess.

```yaml
handoff:
  id: HANDOFF-<NNN>
  title: "<reviewable outcome>"
  status: draft | approved | in-progress | complete | superseded
  owner: "<role or handle>"
  updated: YYYY-MM-DD
  prd_path: "<repository-relative path>"
  prd_version: "<exact approved version>"
  requirement_ids: [FR-001, NFR-001]
  repository_root: "<path>"
  base_revision: "<branch, tag, or commit>"
  target_branch: "<branch or tbd>"
  risk_tier: low | medium | high | critical
```

## 1. Outcome and definition of done

**Outcome**: Describe the observable result, not the activity the agent should perform.

**Done when**:

- [ ] `<observable acceptance result mapped to AC/FR/NFR IDs>`
- [ ] `<exact test, eval, build, or measurement result>`
- [ ] `<rollout, compatibility, security, data, or documentation condition>`

**Not done when**: Name shortcuts that could look complete but do not satisfy the requirement, such as a mocked-only path, an unrun migration, an unavailable test represented as passed, or UI that omits error/loading states.

## 2. Authoritative context

| Priority | Source | Version / revision | What it governs |
|----------|--------|--------------------|-----------------|
| 1 | `<approved decision record>` | `<id/date>` | `<scope>` |
| 2 | `<approved PRD>` | `<version>` | Product behavior and boundaries |
| 3 | `<API/schema/design contract>` | `<version>` | Public interface or UX behavior |
| 4 | This handoff | `<id>` | The bounded implementation slice |

If two authoritative sources conflict, stop and report the exact conflict to `<decision owner>`. This handoff may narrow the approved PRD; it MUST NOT silently override it.

## 3. Current repository evidence

Record verified facts, not an aspirational architecture.

| Concern | Path / command / artifact | Verified fact |
|---------|---------------------------|---------------|
| Entry point | `<path>` | `<current behavior>` |
| Existing test or reproduction | `<path or command>` | `<baseline result>` |
| Relevant module boundary | `<paths>` | `<ownership / dependency>` |
| Public compatibility surface | `<contract path>` | `<promise to preserve>` |
| Generated or protected path | `<path>` | `<generator or edit prohibition>` |
| Reference implementation / visual | `<path or URL>` | `<what must match>` |

For greenfield work, replace this table with the intended repository/package boundary and the command that proves the scaffold runs.

## 4. Scope boundary

**In scope**:

- `<behavior, component, and path>`

**Out of scope**:

- `<explicit anti-requirement and rationale>`

**Allowed write set**:

- `<repository-relative path or glob>`

**Protected paths**:

- `<path and governing owner/generator, or none>`

Unrelated cleanup, dependency upgrades, architecture migrations, and generated-file edits are out of scope unless listed above.

## 5. Requirement-to-evidence ledger

| Requirement | Acceptance scenario | Planned code / contract location | Test / eval | Verification command or CI job | Production evidence |
|-------------|---------------------|----------------------------------|-------------|--------------------------------|---------------------|
| FR-001 | AC-FR-001-01 | `<path>` | TST-001 | `<exact command>` | `<metric/event/SLO>` |
| NFR-001 | AC-NFR-001-01 | `<path>` | TST-PERF-001 | `<exact command>` | `<metric/SLO>` |

Every in-scope SHALL requirement needs a row. Update status or evidence as work lands; code presence alone is not proof of completion.

## 6. Locked decisions and constraints

- **Architecture**: `<decision or n/a>`
- **Compatibility**: `<API/schema/event/browser/runtime promise>`
- **Dependencies**: `<approved packages and version policy; whether new production dependencies require approval>`
- **Security/privacy**: `<authz, threat, secret, data-classification, retention constraints>`
- **Performance/cost**: `<budgets and measurement method>`
- **UX/content**: `<design reference, states, accessibility, responsive, localization constraints>`
- **Conventions**: `<applicable AGENTS.md, style, generated code, commit/PR rules>`

These are constraints, not implementation recipes. Leave reversible implementation choices to the agent unless a choice is product- or architecture-significant.

## 7. Interfaces, data, and migration

| Surface | Current contract | Target contract | Compatibility / migration rule | Failure behavior |
|---------|------------------|-----------------|--------------------------------|------------------|
| API / event / CLI / UI | `<path/version>` | `<path/version>` | `<backward/forward window>` | `<error/degraded state>` |

For persistence changes, include migration ordering, backfill, lock/downtime budget, dry-run command, rollback or roll-forward rule, and restore test. For external integrations, include timeout, bounded retry, idempotency, rate-limit, credential, and degraded-mode behavior.

## 8. Approval and ambiguity boundary

The implementation request authorizes the agent to read repository files and history, edit the allowed write set, and run the non-destructive checks listed in §10.

Human approval is required before:

- External writes, messages, deployments, purchases, or production changes
- Destructive or irreversible actions, including data deletion or credential rotation
- A new recurring cost, production dependency, public-contract break, or material scope expansion
- Any action explicitly reserved to an owner elsewhere in the approved PRD

Ask a question when ambiguity changes product behavior, safety, a public contract, the cost ceiling, or scope. Otherwise choose the smallest reversible option and record it below.

| ID | Type | Assumption / decision needed | Owner | Blocking? | Expiry / invalidation signal |
|----|------|------------------------------|-------|-----------|------------------------------|
| ASM-001 | reversible assumption | `<text>` | `<role>` | no | `<signal>` |
| DEC-001 | decision needed | `<text>` | `<role>` | yes | `<resolution needed before step>` |

## 9. Delivery slices

| Order | Slice | Outcome | Dependencies | Write set | Verification | Parallel-safe with |
|-------|-------|---------|--------------|-----------|--------------|--------------------|
| 1 | SLICE-001 | `<reviewable increment>` | none | `<paths>` | `<checks>` | `<slice IDs or none>` |

Two slices are parallel-safe only when their write sets do not overlap and their shared interface is already fixed. Prefer increments that can be reviewed and reverted independently.

## 10. Verification contract

Run commands from `<repository root>` in the stated order. Do not report an unavailable check as passed.

| Order | Check | Exact command / CI job | Expected result | Environment / credentials | Evidence path |
|-------|-------|------------------------|-----------------|---------------------------|---------------|
| 1 | Baseline reproduction | `<command>` | `<known pre-change result>` | `<environment>` | `<path/output>` |
| 2 | Fast feedback | `<lint/type/unit command>` | Exit 0 | Local / no secrets | Terminal summary |
| 3 | Acceptance / eval | `<command>` | `<scenario/metric threshold>` | `<environment>` | `<report>` |
| 4 | Build / package | `<command>` | `<artifact condition>` | `<toolchain>` | `<artifact/digest>` |
| 5 | Security / migration / performance | `<command>` | `<threshold>` | `<environment>` | `<report>` |

**Diff review**:

- [ ] No unrelated changes or accidental generated artifacts
- [ ] No acceptance criterion or protected test was silently weakened
- [ ] Error, empty, loading, degraded, and permission states required by the PRD are covered
- [ ] Logs, metrics, traces, and errors do not expose secrets or disallowed personal data

## 11. Rollout, rollback, and observation

- **Release mechanism**: `<flag/canary/rolling/other>`
- **Promotion gate**: `<metric, cohort, observation window, owner>`
- **Rollback trigger**: `<measurable signal>`
- **Rollback or roll-forward procedure**: `<path/runbook>`
- **Maximum recovery time / data implications**: `<target>`
- **Post-release evidence**: `<dashboard, query, support signal>`

## 12. Completion report

The agent's final report MUST include:

1. Outcome delivered, mapped to requirement IDs
2. Files and public contracts changed
3. Verification commands run and results
4. Checks not run, with the exact reason and owner
5. Rollout, rollback, security, data, compatibility, and cost notes
6. Residual risks, assumptions, and recommended follow-ups

Do not describe the slice as complete while a blocking decision, required check, migration proof, or SHALL traceability row remains open.
