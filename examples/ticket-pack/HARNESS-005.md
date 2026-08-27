# HARNESS-005 — Agree markdown pack as tracker

```yaml
tracker:
  system: markdown
  temp_id: HARNESS-005
  ticket_type: harness-prep
  title: "Use examples/ticket-pack as the issue tracker"
  parent_temp_id: none
  blocked_by: [HARNESS-001]
  blocks: [HARNESS-006]
  estimate: "S"
  wave: "0"
  prep_status: accepted

execution:
  intensity: lite
  executor: grok-build
  model: xai.grok-4.5
  role: orchestrator-operator
  catalog_ids: [RES-tracker-markdown]
  authorized_external_writes: ["none"]
  evidence_actor: human
```

**Evidence**: Tracker is this directory. No Linear/Jira writes authorized.
