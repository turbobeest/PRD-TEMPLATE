# Factory record — example ticket pack

Filled program record for `examples/ticket-pack`. Calibration for the pack validator, not a real product.

```yaml
factory:
  program: notes-preview
  prd: docs/prd/notes.md@0.1
  factory_version: "0.1"
  status: implementing
  owner: turbobeest
  last_updated: 2026-08-26

orchestrator:
  tui: grok-build
  model: xai.grok-4.5
  chosen_by: turbobeest
  chosen_on: 2026-08-26
  rationale: Previewable web slice; owner is in Grok chat; GitHub is the write channel
  rejected:
    - tui: claude-code
      reason: No local checkout operator for this program
  issue_tracker: markdown
  tracker_project: examples/ticket-pack/
  authorized_external_writes: ["none"]
  replanning:
    cadence: after-each-merge
    may_rewrite: ["backlog"]
    must_not_rewrite: ["in-progress"]
    reopen_done: only-via-new-ticket
    human_approval_for: ["scope-expansion", "security", "cost", "tracker-writes"]

downselect:
  catalog: RESOURCE-CATALOG.example.md
  catalog_revision: "2026-08-26"
  catalog_ids:
    - RES-tui-grok-build
    - RES-model-grok-45
    - RES-skill-design-ui
    - RES-compute-grok-sandbox
    - RES-tracker-markdown
    - RES-qa-browser-smoke
    - RES-memory-none
  tuis: ["grok-build"]
  models: ["xai.grok-4.5"]
  skills: ["design-ui"]
  hooks: []
  memory: none
  compute: ["grok-sandbox"]
  network: cloud-default
  trackers: ["markdown"]
  third_party: ["RES-qa-browser-smoke"]
  blocked: []

prep:
  tickets: [HARNESS-001, HARNESS-002, HARNESS-003, HARNESS-004, HARNESS-005, HARNESS-006]
  calibration_ticket: TKT-FR001-01.md
  status: accepted
  evidence:
    - examples/ticket-pack/README.md
```
