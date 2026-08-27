# Product brief — handoff into SOFTWARE

This is the **PRODUCT → SOFTWARE** boundary. It is not a PRD, not a ticket, not a factory.

Copy to `docs/product/<name>-brief.md`. SOFTWARE may not start a 14-section PRD until this brief is `go` at a pinned revision. Discovery artifacts (BMC, OV-1, pitch, finances) stay in PRODUCT; this file is the only thing SOFTWARE is required to read from that layer.

```yaml
brief:
  product: "<name>"
  revision: "<semver or date>"
  owner: "<human>"
  status: draft | review | go | no-go
  decided_on: YYYY-MM-DD

problem:
  statement: "<who hurts, in what situation>"
  evidence: "<research, interviews, metrics, or n/a — reason>"
  target_user: "<primary persona>"

value:
  hypothesis: "<if we ship X, Y changes for Z>"
  baseline: "<current metric or qualitative baseline>"
  success_metric: "<one primary metric + window>"

scope:
  in: ["<intended value, not features>"]
  out: ["<explicit exclusions>"]
  constraints: ["<legal, platform, budget, time>"]

decision:
  go_no_go: go | no-go | deferred
  rationale: "<why>"
  feeds_prd: "docs/prd/<name>.md"
```

SOFTWARE consumes this brief as `source.product_brief` on the PRD and factory record. Do not paste BMC/pitch decks into tickets. Do not let a TUI treat this file as an execution envelope.
