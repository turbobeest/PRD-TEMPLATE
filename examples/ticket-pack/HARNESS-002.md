# HARNESS-002 — Refresh catalog and approve downselect

```yaml
tracker:
  system: markdown
  temp_id: HARNESS-002
  ticket_type: harness-prep
  title: "Approve Grok Build downselect from the catalog"
  parent_temp_id: none
  blocked_by: [HARNESS-001]
  blocks: [HARNESS-003, HARNESS-004]
  estimate: "S"
  wave: "0"
  prep_status: accepted

source:
  factory: FACTORY.md
  catalog: RESOURCE-CATALOG.example.md

execution:
  intensity: lite
  executor: grok-build
  model: xai.grok-4.5
  role: orchestrator-operator
  catalog_ids: [RES-tui-grok-build, RES-model-grok-45, RES-memory-none]
  authorized_external_writes: ["none"]
  evidence_actor: human
```

**Evidence**: `FACTORY.md` downselect.catalog_ids approved. No blocked RES ids.
