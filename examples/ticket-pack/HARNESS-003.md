# HARNESS-003 — Load approved skills

```yaml
tracker:
  system: markdown
  temp_id: HARNESS-003
  ticket_type: harness-prep
  title: "Prove design-ui skill loads in Grok Build"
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
  catalog_ids: [RES-skill-design-ui]
  authorized_external_writes: ["none"]
  evidence_actor: agent
```

**Evidence**: `.grok/skills/design-ui/SKILL.md` opened before any product edit. Missing skill would fail this ticket.
