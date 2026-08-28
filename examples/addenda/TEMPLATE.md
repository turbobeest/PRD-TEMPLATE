# Addendum — Template

Canonical deep-dive file for a ticket that would otherwise bloat. Copy to `work/ticket-pack/addenda/<temp_id>-<slug>.md`. List it on the ticket under `source.addenda`.

This file is **part of the frozen execution envelope with the ticket** (revision-pinned in `source.addenda` and `freeze.pins`), not a TUI notebook. Any executor may open it. In shared-graph programs the graph should index it.

```yaml
addendum:
  ticket: TKT-<FR>-<NN>
  title: "<short name>"
  load: required | on-demand
  context_budget: yellow
```

## Why this is not in the ticket body

`<one sentence: derivation / schema / eval set / physics / prior-art too large for the assignment>`

## Deep dive

`<the material the implementer or verifier needs only when this addendum is cited>`

## Embed on tracker sync

When creating the Linear/Jira/GitHub issue, attach this file **and** embed:

```html
<details>
<summary>Addendum: <title> (load <required|on-demand>)</summary>

See work/ticket-pack/addenda/<file>.md (canonical). Paste a short pointer here; do not duplicate a second source of truth.

</details>
```
