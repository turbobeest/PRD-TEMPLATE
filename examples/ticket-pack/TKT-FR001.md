# TKT-FR001 — Notes capability (parent)

```yaml
linear:
  temp_id: TKT-FR001
  ticket_type: parent
  title: "A visitor can create, persist, and edit notes"
  parent_temp_id: none
  blocked_by: [HARNESS-006]
  blocks: []
  related: [TKT-FR001-01, TKT-FR001-02]

tracker:
  system: markdown
  temp_id: TKT-FR001
  ticket_type: parent
  wave: n/a

source:
  functional_requirements: [FR-001]

execution:
  intensity: standard
  executor: none
  executor_profile: none
  model: n/a
  capability_tier: n/a
  role: parent
  compute_profile:
    effort: n/a
    latency_class: n/a
    token_budget: n/a
  skills: []
  hooks: ["none"]
  memory: none
  catalog_ids: []
  context: ticket+linked-contracts
  verifier_executor: human
  verifier_model: independent-class
  exact_prompt: |
    Parent planning container. Do not implement. Delivered by child issues.
  stop_conditions: ["Do not implement this parent"]
  authorized_external_writes: ["none"]
  user_communication: chat-preview
  evidence_actor: human
```

Child slices: TKT-FR001-01 (create+persist), TKT-FR001-02 (edit title).
