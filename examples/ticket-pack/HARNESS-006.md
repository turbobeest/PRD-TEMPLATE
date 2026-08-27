# HARNESS-006 — Calibration slice

```yaml
tracker:
  system: markdown
  temp_id: HARNESS-006
  ticket_type: harness-prep
  title: "Prove implementer + verifier can close a vertical slice"
  parent_temp_id: none
  blocked_by: [HARNESS-003, HARNESS-004, HARNESS-005]
  blocks: [TKT-FR001, TKT-FR001-01, TKT-FR001-02, TKT-FR002-01]
  estimate: "M"
  wave: "0"
  prep_status: accepted

execution:
  intensity: lite
  executor: grok-build
  model: xai.grok-4.5
  role: orchestrator-operator
  catalog_ids: [RES-tui-grok-build, RES-qa-browser-smoke]
  authorized_external_writes: ["none"]
  evidence_actor: agent
```

**Evidence**: Shape of `examples/TKT-EXAMPLE.md` (create+persist a note) is the calibration. Product tickets stay blocked until this is accepted.
