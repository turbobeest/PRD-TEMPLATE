# PRD-TEMPLATE

An audit-conformant Product Requirements Document designed to compile into extremely detailed, focused Linear issues for Specification-Driven Development (SDD), Test-Driven Development (TDD), and robustly evidenced delivery.

The PRD is the authoritative product and system specification corpus. It is deliberately comprehensive and is **not** intended to be handed wholesale to an implementation model. After approval, it is exploded into a reviewed graph of Linear parent issues, focused vertical sub-issues, and explicit blocking relations. A coding model receives one approved implementation issue plus its precisely linked contracts.

Version 3.1 preserves the upstream v3 architect-audit contract—14 numbered sections and three named diagrams—while adding repository evidence, requirement-to-ticket traceability, Linear decomposition rules, exact verification commands, rollout/rollback criteria, and a rigorous SDD/TDD issue template.

## Artifact flow

```mermaid
flowchart LR
  prd[Approved PRD] --> compile[Ticket decomposition]
  compile --> review[Human-reviewed ticket pack]
  review --> project[Linear project]
  project --> parent[Parent issue: FR or capability]
  parent --> slice[Sub-issue: focused vertical outcome]
  slice --> agent[Coding agent or engineer]
  agent --> evidence[Tests, verification, rollout evidence]
  evidence --> trace[PRD traceability ledger]
```

The PRD defines the whole product contract. Parent issues organize capability delivery. Implementation sub-issues carry one independently reviewable outcome, its local SDD contract, TDD sequence, exact checks, and definition of done.

## What's here

| File | Purpose |
|------|---------|
| [`PRD-TEMPLATE.md`](PRD-TEMPLATE.md) | Canonical v3.1 PRD, architect audit, and Linear decomposition contract |
| [`LINEAR-TICKET-TEMPLATE.md`](LINEAR-TICKET-TEMPLATE.md) | Detailed SDD/TDD compilation target for each proposed Linear issue |
| [`AGENTS.example.md`](AGENTS.example.md) | Repository guidance for agents implementing an approved Linear issue |
| [`scripts/validate_prd.py`](scripts/validate_prd.py) | Dependency-free structural PRD validator with human and JSON output |
| [`tests/test_validate_prd.py`](tests/test_validate_prd.py) | Regression tests protecting the machine-read PRD contract |

## Three quality gates

1. **PRD audit gate**: all 14 exact section IDs, all three diagram IDs, machine-readable declarations, complete FR/NFR contracts, acceptance scenarios, and operational/cost boundaries are present.
2. **Linear decomposition gate**: every SHALL requirement and protected acceptance scenario maps to reviewed tickets; the ticket graph is focused, complete, dependency-aware, acyclic, and free of unresolved blocking decisions.
3. **Delivery gate**: one approved implementation ticket proves its SDD behavior through TDD RED → GREEN → REFACTOR evidence, regression/NFR checks, rollout/rollback gates, and a binary definition of done.

Passing the PRD audit does not imply that tickets are ready. Passing ticket review does not imply that implementation is complete.

## Recommended workflow

1. Copy `PRD-TEMPLATE.md`, `LINEAR-TICKET-TEMPLATE.md`, and `scripts/validate_prd.py` into the product repository, preserving their relative paths.
2. Draft the PRD from product evidence, repository facts, contracts, architecture decisions, and stakeholder input.
3. Resolve blocking decisions, approve the PRD version, and validate it:

   ```bash
   python scripts/validate_prd.py docs/prd/my-product.md
   python scripts/validate_prd.py --strict docs/prd/my-product.md
   ```

4. Generate a **draft local ticket pack** from the approved PRD. Do not create or modify Linear issues during generation.
5. Review requirement coverage, vertical slicing, parent/sub-issue containment, blocking relations, estimates, risks, ownership, SDD detail, TDD completeness, and exact verification commands.
6. Obtain the required product and technical approval for the complete pack.
7. Create the Linear project and issues, replacing temporary IDs with canonical Linear IDs and updating the PRD traceability table.
8. Give an engineer or coding model one approved implementation issue plus the linked versioned contracts. Do not use the full PRD to broaden that ticket’s scope.
9. Attach the required completion evidence to the issue and close it only when its definition of done is satisfied.

Ticket creation, updates, comments, and status changes are external writes. Keep generation and review separate from synchronization to Linear.

## Linear mapping

The default decomposition uses:

- A **Linear project** for the approved PRD delivery scope or release.
- A **parent issue** for each substantial functional requirement or cohesive capability.
- **Sub-issues** for focused vertical outcomes that include behavior, implementation, tests/evals, telemetry, and required contract/documentation changes.
- Explicit **blocked by / blocks relations** for sequencing. Parent/sub-issue structure represents containment, not dependency.
- A standard issue template to preserve required properties and description structure.

Linear supports issue templates with default properties, parent/sub-issue hierarchies, and explicit blocking relations. Sub-issues inherit some parent properties, including team, priority, and project, but labels are not inherited—apply them explicitly when needed. See [Linear issue templates](https://linear.app/docs/issue-templates), [parent and sub-issues](https://linear.app/docs/parent-and-sub-issues), and [issue relations](https://linear.app/docs/issue-relations).

Avoid horizontal handoff tickets such as “build database,” “implement API,” and “write tests.” Prefer a vertical issue such as “A signed-in owner can revoke an active API key and receives an auditable confirmation.” Its ticket contains the relevant schema/API changes, TDD tests, security/observability rules, and evidence.

## Ticket contract

Every implementation issue created from `LINEAR-TICKET-TEMPLATE.md` includes:

- Immutable PRD version/revision and FR/NFR/acceptance/decision traceability
- One observable outcome, explicit boundaries, expected write set, and verified current-state evidence
- A focused SDD contract covering behavior, components, interfaces, data/control flow, invariants, error/degraded states, compatibility, and relevant NFRs
- A TDD inventory and RED → GREEN → REFACTOR sequence with fixtures, boundaries, exact commands, and required thresholds
- Protected Gherkin acceptance scenarios and production evidence
- Blocking/blocked/related issues, parallel-safety claims, merge/release ordering, rollout, and rollback
- A binary definition of done and required completion report

Parent issues are planning and coverage containers unless the FR is genuinely small enough to remain one implementation unit. Do not assign a broad parent issue to a coding model while its focused delivery slices remain undefined.

## Codex and GPT-5.6

Codex can help at two different stages, with different inputs and authority.

### Draft the ticket pack

From the repository root:

```bash
codex "Read the approved PRD at docs/prd/my-product.md and LINEAR-TICKET-TEMPLATE.md. Generate a draft Linear ticket pack under work/linear-ticket-pack. Preserve every source ID, use vertical outcome slices, include SDD/TDD and exact verification contracts, report coverage gaps and dependency cycles, and do not implement code or write to Linear."
```

The generator may read the full approved PRD because its task is decomposition. The pack remains a draft until humans approve it.

### Implement one approved ticket

```bash
codex "Implement approved Linear issue TEAM-123 using only its stated scope and linked contracts. Follow its SDD constraints and TDD sequence, run its exact verification contract, and return the required completion report. Do not expand scope from the broader PRD."
```

Keep repository-wide working agreements in `AGENTS.md`; keep product-wide detail in the PRD; keep task-specific behavior and evidence in the Linear issue. This aligns with current OpenAI guidance to give Codex a clear goal, relevant context, constraints, and definition of done, while keeping reusable repository instructions practical and concise. References: [GPT-5.6 model guidance](https://developers.openai.com/api/docs/guides/latest-model), [Codex best practices](https://learn.chatgpt.com/guides/best-practices), and [Codex `AGENTS.md` guidance](https://learn.chatgpt.com/docs/agent-configuration/agents-md).

## Using the authoring template in other tools

The provider-neutral flow is the same in Claude Code, Codex, Grok Build, Cursor, or another capable model:

1. Use the full template and product evidence to author/audit the PRD.
2. Use the approved PRD plus `LINEAR-TICKET-TEMPLATE.md` to generate a draft ticket pack.
3. Review and synchronize the pack to Linear.
4. Give the implementation model one approved issue plus linked contracts.

Example authoring prompt:

```text
Read PRD-TEMPLATE.md and the evidence in <paths>. Draft or revise the PRD while preserving all section and diagram IDs. Report blocking decisions instead of inventing facts.
```

Example decomposition prompt:

```text
Read the approved PRD and LINEAR-TICKET-TEMPLATE.md. Produce a complete draft ticket graph with parent issues, focused vertical sub-issues, explicit blocking relations, SDD/TDD contracts, requirement coverage, and unresolved-gap reporting. Do not implement code or write to Linear.
```

Tool conventions change. The authoring, decomposition, and ticket contracts remain portable; only the context-loading and Linear synchronization mechanisms should need adjustment.

## Validator and CI

The validator uses only the Python standard library:

```bash
# Structural check for the canonical template and work-in-progress PRDs
python scripts/validate_prd.py PRD-TEMPLATE.md

# Approval-readiness check; unresolved placeholders, unknown/tbd values, and ellipses fail
python scripts/validate_prd.py --strict docs/prd/approved.md

# Machine-readable output for automation
python scripts/validate_prd.py --json docs/prd/approved.md

# Validator regression suite
python -m unittest discover -s tests -v
```

The included GitHub Actions workflow protects the canonical section/diagram contract and the validator itself on pushes and pull requests. Ticket-pack completeness is governed by Appendix B and the ticket template; a future synchronization tool should validate those gates before making Linear API writes.

## Provenance and compatibility

The v3 base was sourced from `corpus/knowledge/PRD-TEMPLATE.md` in [`turbobeest/dark-software-factories`](https://github.com/turbobeest/dark-software-factories), whose architect audit remains the source of truth for the 14 section IDs, three diagram IDs, and audit verdicts.

This standalone repository’s v3.1 additions are intentionally additive. Do not overwrite `PRD-TEMPLATE.md` blindly when refreshing from upstream. Compare the upstream contract, preserve the exact audit IDs, and reconcile the Linear decomposition additions. The template’s `last_verified_against` metadata records verification dates.
