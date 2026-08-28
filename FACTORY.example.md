# Factory record (example)

Copy to `FACTORY.md` in the product repository. This file is the program-level execution record. It is not a PRD. It names the **orchestrator** (the driving TUI), the **issue tracker**, and the **owner-authorized downselect** from `RESOURCE-CATALOG.md`.

Replace every placeholder. Owner-approve the downselect before harness-prep tickets close.

```yaml
factory:
  program: "<product or release name>"
  prd: "docs/prd/<name>.md@<version>"
  factory_version: "0.1"
  status: draft | harness-prep | implementing | verifying | done
  owner: "<human>"
  last_updated: YYYY-MM-DD

source:
  product_brief:
    path: "docs/product/<name>-brief.md"
    revision: "<semver or date>"
    content_hash: "<git blob / sha256 / immutable doc revision>"
    status: draft | review | go | no-go
    owner: "<PRODUCT human>"
    go_no_go: go | no-go | deferred
  # SOFTWARE must not proceed from a missing, mutable, non-`go`, or
  # contradictory brief. Tickets trace to the PRD and decisions, never to
  # the brief directly.

orchestrator:
  tui: grok-build | claude-code | codex | cursor | pi | human
  model: "<vendor.model>"
  chosen_by: "<owner>"
  chosen_on: YYYY-MM-DD
  rationale: "<why this TUI is the driving force for this program>"
  rejected:
    - tui: "<id>"
      reason: "<why not>"
  issue_tracker: linear | jira | github-issues | markdown
  tracker_project: "<id, key, or work/ticket-pack/>"
  authorized_external_writes: ["none"]
  replanning:
    cadence: after-each-merge
    may_rewrite: ["backlog"]
    must_not_rewrite: ["in-progress"]
    reopen_done: only-via-new-ticket
    human_approval_for: ["scope-expansion", "security", "cost", "tracker-writes"]

downselect:
  catalog: RESOURCE-CATALOG.md
  catalog_revision: "<date or content hash>"
  catalog_ids:
    - RES-tui-grok-build
    - RES-model-grok-45
    - RES-skill-design-ui
    - RES-compute-grok-sandbox
    - RES-tracker-github
    - RES-qa-browser-smoke
    - RES-memory-none
  tuis: ["grok-build"]
  models: ["xai.grok-4.5"]
  skills: ["design-ui"]
  hooks: []
  memory: none
  compute: ["grok-sandbox"]
  network: cloud-default
  trackers: ["github-issues"]
  third_party: ["RES-qa-browser-smoke"]
  blocked:
    - id: "<catalog id>"
      reason: "<owner reason>"

# Owner-approved map: every capability a ticket may require -> the
# downselected resource that provides it, the executor(s) that can use it,
# and the harness-prep evidence that proved it. Vocabulary:
# TICKET-DEVELOPMENT-PROCESS.md §4.4. The pack validator fails any
# executable ticket whose required capability is unresolved here.
capability_resolution:
  - capability: repository.read
    resource: RES-compute-grok-sandbox
    executor: [grok-build]
    proof: HARNESS-004
    restriction: none
  - capability: repository.write
    resource: RES-compute-grok-sandbox
    executor: [grok-build]
    proof: HARNESS-004
    restriction: "write set on the ticket is binding"
  - capability: preview.live
    resource: RES-compute-grok-sandbox
    executor: [grok-build]
    proof: HARNESS-004
    restriction: none
  - capability: browser.desktop
    resource: RES-qa-browser-smoke
    executor: [grok-build]
    proof: HARNESS-003
    restriction: none
  - capability: browser.mobile
    resource: RES-qa-browser-smoke
    executor: [grok-build]
    proof: HARNESS-003
    restriction: none
  - capability: production-build-smoke
    resource: RES-qa-browser-smoke
    executor: [grok-build]
    proof: HARNESS-004
    restriction: none

# Program retrieval policy. direct-links programs never fail merely
# because no graph exists. shared-graph requires a downselected graph
# proven reachable during preparation (HARNESS-003).
retrieval:
  mode: direct-links | shared-graph
  graph_resource: "RES-memory-repo-graph or n/a — direct-links"
  proven_by: "HARNESS-003 or n/a"

prep:
  tickets: [HARNESS-001, HARNESS-002, HARNESS-003, HARNESS-004, HARNESS-005, HARNESS-006]
  calibration_ticket: examples/TKT-EXAMPLE.md
  status: not-started
  evidence: []
```

## Notes for this example

This example downselect is what a **Grok Build–orchestrated, preview-only** program looks like: one TUI, one model class, GitHub as the write channel, no Linear API, no hooks, no paid third parties. `RES-memory-none` is recorded because this sandbox may not reach an owner graph — that is an exception, not the default. A local Claude/Codex/Cursor factory SHOULD downselect `RES-memory-repo-graph` so every TUI queries the same TUI-neutral index instead of keeping private notes.

Change the downselect when the owner changes permission. Do not let an implementer "just use" a catalog entry that is not listed here. Do not let a TUI substitute private memory for the shared graph.
