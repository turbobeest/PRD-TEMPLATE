# Example lite ticket

Calibration for intensity-aware validation. Copy the shape for docs, copy, obvious bugs, mechanical renames. Not a product spec.

```yaml
linear:
  temp_id: TKT-LITE-01
  ticket_type: implementation
  title: "Rename the empty-state copy on the notes home route"
  parent_temp_id: TKT-FR001
  blocked_by: [HARNESS-006]
  blocks: []

tracker:
  system: markdown
  wave: "1"

source:
  prd_path: "docs/prd/notes.md"
  prd_version: "0.1"
  prd_revision: "example"
  functional_requirements: [FR-001]
  addenda: []

delivery:
  risk: low
  expected_write_set: ["src/routes/index.tsx"]
  protected_paths: ["public/__grok/**", "server/**"]

freeze:
  status: draft
  revision: "example-unfrozen"
  prompt_contract_version: "1.0"

execution:
  intensity: lite
  executor: grok-build
  executor_profile: "HARNESS-PROFILES.md#grok-build"
  model: xai.grok-4.5
  capability_tier: economy
  vendor: xai
  model_family: grok-4.5
  execution_context_id: fresh
  role: implementer
  retrieval_mode: direct-links
  required_capabilities: ["repository.read", "repository.write", "preview.live"]
  exact_prompt: |
    Implement TKT-LITE-01 using only this ticket. Intensity: lite. Executor: grok-build.
    Change empty-state copy only. Do not add features. Do not close the issue.
  authorized_external_writes: ["none"]
  user_communication: chat-preview
  evidence_actor: agent
  verifier_executor: human
  verifier_model: n/a — lite policy, owner may skip independent model
  tui_local_memory: forbidden
  context_budget: green
  catalog_ids: ["RES-tui-grok-build"]

closure:
  actor: owner
  requires: [evidence-complete]
```

## 1. Focused outcome

**Outcome**: Empty-state copy on `/` reads "Add your first note".

## 4. Scope boundary

### Allowed write set

- `src/routes/index.tsx`

### Explicitly out of scope

- Persistence, auth, styling beyond the string change

## 11. Definition of done

- [ ] Named copy is visible in desktop preview
- [ ] Diff ⊆ write set
- [ ] Owner closes; implementer did not self-close

## 13. Execution assignment

Lite band: outcome, write set, one proof (preview), DoD, executor assignment. No full SDD/TDD cathedral.
