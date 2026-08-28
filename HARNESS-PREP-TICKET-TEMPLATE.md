# Harness-prep ticket — Template

Use this for factory-enabling work **before** product implementation tickets. Prep tickets prove the orchestrator, downselect, skills, compute, tracker, and a calibration slice. They do not ship product behavior.

Delete instructional prose when filling. Issue tracker may be Linear, Jira, GitHub Issues, or the markdown pack.

```yaml
tracker:
  system: linear | jira | github-issues | markdown
  temp_id: HARNESS-00N
  ticket_type: harness-prep
  title: "<verb + factory evidence produced>"
  parent_temp_id: HARNESS | none
  blocked_by: []
  blocks: ["<product tickets this prep gates>"]
  estimate: "<time box>"
  wave: "0"
  prep_status: not-started | in-progress | accepted | failed
  capabilities_proven: ["<capability ids this ticket's evidence backs in FACTORY.md capability_resolution, or []>"]

source:
  factory: FACTORY.md
  catalog: RESOURCE-CATALOG.md
  process: TICKET-DEVELOPMENT-PROCESS.md
  prd_version: "<approved PRD version this factory will serve>"

execution:
  intensity: lite
  executor: grok-build | claude-code | codex | cursor | pi | human
  model: "<vendor.model>"
  role: orchestrator-operator
  skills: []
  exact_prompt: |
    Execute harness-prep ticket HARNESS-00N.
    Produce the named evidence in FACTORY.md. Do not implement product FRs.
    Do not write to the issue tracker unless authorized_external_writes allows it.
    Stop if a downselected resource cannot be loaded or proven.
  authorized_external_writes: ["none"]
  evidence_actor: agent | human
```

## 1. Outcome

**Evidence produced**: `<file, command result, tracker id, or calibration report>`

**Why this blocks product work**: `<what would fail later if this is skipped>`

## 2. Procedure

1. `<inspect catalog / FACTORY.md / TUI>`
2. `<install or enable the downselected resource, or record n/a>`
3. `<run the proof command in the environment that will later implement tickets>`
4. `<attach evidence; update FACTORY.md prep.status>`

## 3. Proof

| Check | Command or artifact | Expected result | Evidence actor |
|-------|---------------------|-----------------|----------------|
| 1 | `<command>` | `<specific success>` | agent \| human |

A check that cannot run is `not run`, never `passed`.

## 4. Definition of done

- [ ] Named evidence exists and is linked
- [ ] `FACTORY.md` updated
- [ ] Missing or failed resources are `blocked` with an owner reason, not silently dropped
- [ ] No product code landed under this ticket
- [ ] Downstream product tickets that needed this resource remain blocked until this close

## 5. Completion report

1. Evidence paths
2. Resources proven vs blocked
3. Follow-up prep tickets, if the downselect changed
