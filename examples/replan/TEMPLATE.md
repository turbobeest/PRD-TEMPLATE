# Replan record — Template

Write one of these after each merged implementation ticket, and on any finding that invalidates a backlog prescription. Copy to `work/replan/<YYYY-MM-DD>-<closed-ticket-id>.md`.

The orchestrator authors this. Owner approves rows that expand scope, cost, security, or tracker writes.

```yaml
replan:
  after_ticket: "<closed or cancelled id>"
  date: YYYY-MM-DD
  orchestrator: grok-build | claude-code | codex | cursor | pi | human
  finding: "<what the implementation taught us>"
  in_progress_untouched: ["<ids>"]
  tickets_rewritten: ["<backlog ids>"]
  tickets_cancelled: ["<ids>"]
  tickets_added: ["<ids>"]
  owner_approvals_needed: []
```

## Finding

`<What changed in code, tests, contracts, or factory downselect that makes some backlog tickets wrong.>`

## Actions

| Ticket | Action | Reason |
|--------|--------|--------|
| `<id>` | rewrite / cancel / add / leave | `<one sentence>` |

## Freeze confirmation

- [ ] No in-progress ticket had its outcome, write set, or acceptance criteria edited
- [ ] Done work was not reopened in place; regressions became new tickets
- [ ] Every rewritten ticket is still a subset of `FACTORY.md` downselect
- [ ] Product scope expansion, if any, is a PRD amendment — not a silent ticket edit
