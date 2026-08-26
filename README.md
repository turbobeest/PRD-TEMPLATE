# PRD-TEMPLATE

An audit-conformant Product Requirements Document designed to compile into extremely detailed, focused Linear issues for Specification-Driven Development (SDD), Test-Driven Development (TDD), and robustly evidenced delivery.

The PRD is the authoritative product and system specification corpus. It is deliberately comprehensive and is **not** intended to be handed wholesale to an implementation model. After approval, it is exploded into a reviewed graph of Linear parent issues, focused vertical sub-issues, and explicit blocking relations. A coding model receives one approved implementation issue plus its precisely linked contracts. That issue names the **harness**, **model**, **skills**, **exact prompt**, and **independent verifier**.

Version 3.2 preserves the upstream v3 architect-audit contract—14 numbered sections and three named diagrams—and the v3.1 Linear decomposition contract, while adding per-ticket execution assignment and a results-proven evidence bar that Grok Build, Claude Code, Codex, and Cursor can all run.

## Artifact flow

```mermaid
flowchart LR
  prd[Approved PRD] --> orch[Owner picks orchestrator]
  orch --> prep[Harness-prep tickets]
  prep --> compile[Ticket decomposition]
  compile --> review[Human-reviewed ticket pack]
  review --> project[Issue tracker or markdown pack]
  project --> parent[Parent issue: FR or capability]
  parent --> slice[Sub-issue: focused vertical outcome]
  slice --> agent[Assigned TUI + model]
  agent --> evidence[Tests, render proof, rollout evidence]
  evidence --> replan[Orchestrator replans backlog]
  replan --> trace[PRD traceability ledger]
```

The PRD defines the whole product contract. Parent issues organize capability delivery. Implementation sub-issues carry one independently reviewable outcome, its local SDD contract, TDD sequence, exact checks, and definition of done.

## What's here

| File | Purpose |
|------|---------|
| [`PRD-TEMPLATE.md`](PRD-TEMPLATE.md) | Canonical v3.2 PRD, architect audit, Linear decomposition, and harness-assignment contract |
| [`LINEAR-TICKET-TEMPLATE.md`](LINEAR-TICKET-TEMPLATE.md) | SDD/TDD/execution compilation target for each proposed Linear issue |
| [`HARNESS-PROFILES.md`](HARNESS-PROFILES.md) | Portable Grok Build, Claude Code, Codex, Cursor, Pi, and human runtime contracts |
| [`TICKET-DEVELOPMENT-PROCESS.md`](TICKET-DEVELOPMENT-PROCESS.md) | Orchestrator selection, catalog → downselect, harness-prep wave, living backlog |
| [`FACTORY.example.md`](FACTORY.example.md) | Per-program orchestrator + owner-authorized resource downselect |
| [`RESOURCE-CATALOG.example.md`](RESOURCE-CATALOG.example.md) | Living SOTA universe schema (not permission) |
| [`HARNESS-PREP-TICKET-TEMPLATE.md`](HARNESS-PREP-TICKET-TEMPLATE.md) | Factory-enabling tickets that block product work |
| [`AGENTS.example.md`](AGENTS.example.md) | Repository guidance for agents implementing an approved Linear issue |
| [`AGENTS.grok-build.example.md`](AGENTS.grok-build.example.md) | Grok Build overlay: chat+preview user, skills, agent-run QA |
| [`examples/TKT-EXAMPLE.md`](examples/TKT-EXAMPLE.md) | Calibration example of a fully assigned Grok Build implementation ticket |
| [`scripts/validate_prd.py`](scripts/validate_prd.py) | Dependency-free structural PRD validator with human and JSON output |
| [`scripts/validate_ticket.py`](scripts/validate_ticket.py) | Ticket execution-contract validator (headings, YAML, harness profiles) |
| [`tests/test_validate_prd.py`](tests/test_validate_prd.py) | Regression tests protecting the machine-read PRD contract |
| [`tests/test_validate_ticket.py`](tests/test_validate_ticket.py) | Regression tests protecting the ticket execution contract |

## Three quality gates

1. **PRD audit gate**: all 14 exact section IDs, all three diagram IDs, machine-readable declarations, complete FR/NFR contracts, acceptance scenarios, and operational/cost boundaries are present.
2. **Linear decomposition gate**: every SHALL requirement and protected acceptance scenario maps to reviewed tickets; the ticket graph is focused, complete, dependency-aware, acyclic, and free of unresolved blocking decisions.
3. **Delivery gate**: one approved implementation ticket proves its SDD behavior through TDD RED → GREEN → REFACTOR evidence, regression/NFR checks, rollout/rollback gates, and a binary definition of done.
4. **Execution gate**: that ticket names harness, model, skills, exact prompt, authorized writes, and an independent verifier; UI-visible work has render/interaction/production-build proof; the implementer did not self-close.
5. **Factory gate**: owner chose an orchestrator; catalog was downselected; harness-prep (including calibration) passed; orchestrator replans backlog after each close.

Passing the PRD audit does not imply that tickets are ready. Passing ticket review does not imply that implementation is complete. Passing the implementer's tests does not imply the verifier has accepted. A factory with no calibration slice is not ready to author product tickets.

## Recommended workflow

1. Copy `PRD-TEMPLATE.md`, `LINEAR-TICKET-TEMPLATE.md`, `HARNESS-PROFILES.md`, `TICKET-DEVELOPMENT-PROCESS.md`, `FACTORY.example.md`, `RESOURCE-CATALOG.example.md`, `HARNESS-PREP-TICKET-TEMPLATE.md`, `scripts/validate_prd.py`, and `scripts/validate_ticket.py` into the product repository, preserving their relative paths.
2. Draft the PRD from product evidence, repository facts, contracts, architecture decisions, and stakeholder input.
3. Resolve blocking decisions, approve the PRD version, and validate it:

   ```bash
   python scripts/validate_prd.py docs/prd/my-product.md
   python scripts/validate_prd.py --strict docs/prd/my-product.md
   ```

4. Owner records the **orchestrator** (driving TUI/model) and **downselect** in `FACTORY.md`. Refresh `RESOURCE-CATALOG.md` first. See `TICKET-DEVELOPMENT-PROCESS.md`.
5. Close the **harness-prep wave** (`HARNESS-001`–`006`), including a calibration slice. Do not author product tickets until calibration proves implementer + verifier.
6. The orchestrator generates a **draft local ticket pack** with intensity bands, wave schedule, and execution mix from the downselect. Do not write to Linear/Jira/GitHub during generation.
7. Review coverage, vertical slicing, parallel vs sequential waves, unused-field `n/a` honesty, and exact prompts.
8. Obtain product and technical approval. Create tracker issues only if `authorized_external_writes` allows it (markdown pack is valid).
9. Give one approved implementation issue plus linked contracts to the assigned TUI. Do not dump the full PRD.
10. Close only after the verifier accepts. The orchestrator then **replans the backlog** (`TICKET-DEVELOPMENT-PROCESS.md` §7). In-progress tickets stay frozen.

Ticket creation, updates, comments, and status changes are external writes. Keep generation and review separate from tracker synchronization.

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
- A TDD inventory and RED → GREEN → REFACTOR sequence with fixtures, boundaries, exact commands, evidence actors, and required thresholds
- Intensity band (`lite` / `standard` / `strict`) and compute knobs (`n/a` when the TUI has none)
- Catalog ids drawn only from the factory downselect
- Harness / model / skill / exact-prompt assignment plus an independent verifier
- Protected Gherkin acceptance scenarios and production evidence
- Blocking/blocked/related issues, parallel-safety claims, merge/release ordering, rollout, and rollback
- A binary definition of done, required completion report, and results-proven analysis

Parent issues are planning and coverage containers unless the FR is genuinely small enough to remain one implementation unit. Do not assign a broad parent issue to a coding model while its focused delivery slices remain undefined.

## Grok Build

Grok Build is a first-class implementation harness for this template. The product user is in the Grok chat UI and a live preview. They have no shell. The agent is the only operator, so tickets assigned to `grok-build` must be executable without asking that user to run commands.

Read [`HARNESS-PROFILES.md`](HARNESS-PROFILES.md) and [`AGENTS.grok-build.example.md`](AGENTS.grok-build.example.md) before generating or implementing tickets for this harness. [`examples/TKT-EXAMPLE.md`](examples/TKT-EXAMPLE.md) is the calibration for how detailed an assigned ticket should be.

### Author or revise the PRD

```text
Read PRD-TEMPLATE.md and the evidence in <paths>. Draft or revise the PRD while preserving all section and diagram IDs. Report blocking decisions instead of inventing facts. Do not implement product code. Do not write to Linear.
```

### Draft the ticket pack

```text
Read the approved PRD, LINEAR-TICKET-TEMPLATE.md, and HARNESS-PROFILES.md.
Generate a draft Linear ticket pack under work/linear-ticket-pack.
Preserve every source ID. Use vertical outcome slices.
Every implementation ticket must include SDD, TDD, exact verification commands with evidence actors, an execution block (harness, model, skills, exact prompt, stop conditions, authorized external writes, independent verifier), and a results-proven analysis section.
Assign grok-build only to preview-provable web slices. Name Grok Build skills in load order. Use user_communication: chat-preview.
Report coverage gaps, dependency cycles, and tickets that cannot be proven in this harness.
Do not implement code or write to Linear.
```

### Implement one approved ticket

```text
Implement approved Linear issue TEAM-123 using only its stated scope, linked contracts, and exact_prompt.
Load the named skills before any edit. Follow SDD and TDD RED → GREEN → REFACTOR.
You are the evidence actor: run the exact verification commands, capture desktop and mobile render proof, inspect both screenshots, and smoke the production build against the dev baseline.
Do not expand scope from the broader PRD. Do not ask the user to run commands. Authorized external writes: none unless the ticket lists them.
Return the completion report and §14 results-proven analysis. Do not close the issue.
```

### Verify without implementing

```text
Verify approved Linear issue TEAM-123 as an independent verifier.
Use only the ticket, linked contracts, diff, and evidence pack.
Confirm RED was for the intended reason, GREEN/regression/NFR passed, render proof matches the scenarios, the diff stays inside the write set, and no skipped check is marked passed.
Do not implement. Accept or reject with the exact failing gate.
```

Grok Build should not receive parent/planning issues, air-gapped or corp-SSH-only work, or tickets whose only proof lives on the user's laptop.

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
2. Use the approved PRD plus `LINEAR-TICKET-TEMPLATE.md` and `HARNESS-PROFILES.md` to generate a draft ticket pack with execution assignment.
3. Review and synchronize the pack to Linear.
4. Give the implementation model one approved issue plus linked contracts, using that issue's exact prompt. Do not dump the full PRD.

Tool conventions change. The authoring, decomposition, ticket, and execution contracts remain portable; only the context-loading and Linear synchronization mechanisms should need adjustment.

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

# Ticket execution contract (template + example + harness profiles)
python scripts/validate_ticket.py LINEAR-TICKET-TEMPLATE.md examples/TKT-EXAMPLE.md --profiles HARNESS-PROFILES.md --process TICKET-DEVELOPMENT-PROCESS.md --factory FACTORY.example.md
```

The included GitHub Actions workflow protects the canonical section/diagram contract, the ticket execution contract, the harness profiles, and the validators on pushes and pull requests. Ticket-pack completeness is governed by Appendix B, Appendix C, and the ticket template; a future synchronization tool should validate those gates before making Linear API writes.

## Provenance and compatibility

The v3 base was sourced from `corpus/knowledge/PRD-TEMPLATE.md` in [`turbobeest/dark-software-factories`](https://github.com/turbobeest/dark-software-factories), whose architect audit remains the source of truth for the 14 section IDs, three diagram IDs, and audit verdicts.

This standalone repository’s v3.1 Linear decomposition and v3.2 harness-execution additions are intentionally additive. Do not overwrite `PRD-TEMPLATE.md` blindly when refreshing from upstream. Compare the upstream contract, preserve the exact audit IDs, and reconcile the Linear and harness additions. The template’s `last_verified_against` metadata records verification dates.
