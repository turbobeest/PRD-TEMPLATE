# HARNESS-004 — Prove compute and network

```yaml
tracker:
  system: markdown
  temp_id: HARNESS-004
  ticket_type: harness-prep
  title: "Prove Grok sandbox preview bind and browser smoke exist"
  parent_temp_id: none
  blocked_by: [HARNESS-002]
  blocks: [HARNESS-006]
  estimate: "S"
  wave: "0"
  prep_status: accepted

execution:
  intensity: lite
  executor: grok-build
  model: xai.grok-4.5
  role: orchestrator-operator
  catalog_ids: [RES-compute-grok-sandbox, RES-qa-browser-smoke]
  authorized_external_writes: ["none"]
  evidence_actor: agent
```

**Evidence**: Preview contract documented; `scripts/browser-smoke.mjs` present in the harness profile.
