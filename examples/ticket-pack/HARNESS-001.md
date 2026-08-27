# HARNESS-001 — Record orchestrator

```yaml
tracker:
  system: markdown
  temp_id: HARNESS-001
  ticket_type: harness-prep
  title: "Record grok-build as orchestrator in FACTORY.md"
  parent_temp_id: none
  blocked_by: []
  blocks: [HARNESS-002, HARNESS-005]
  estimate: "S"
  wave: "0"
  prep_status: accepted

source:
  factory: FACTORY.md

execution:
  intensity: lite
  executor: grok-build
  model: xai.grok-4.5
  role: orchestrator-operator
  catalog_ids: [RES-tui-grok-build, RES-model-grok-45]
  authorized_external_writes: ["none"]
  evidence_actor: human
```

**Evidence**: `FACTORY.md` orchestrator block filled. Rejected `claude-code` (no local operator).
