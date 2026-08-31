# Ticket adjudication record

Copy to `work/ticket-pack/adjudication/<temp_id>.md` for every
`intensity: strict` ticket, and for any `standard` ticket the factory
`architect.panel_policy` requires.

This file is the architect-time mixture-of-experts artifact. It is not
the frozen ticket. It is not a TUI notebook. After freeze, do not edit
it; cancel-and-replace the ticket if the envelope is wrong.

```yaml
adjudication:
  temp_id: TKT-<FR>-<NN>
  intensity: standard | strict
  factory_revision: "<commit / hash of FACTORY.md>"
  catalog_revision: "<date or hash>"
  quorum: lead-only | lead+critic | all-must-sign
  status: draft | signed | rejected | superseded
  signed_on: YYYY-MM-DD
```

## Panel

Fill from `FACTORY.md` `architect.panel`. Unused seats are `n/a — policy`.

| Seat | Model / catalog id | Aspect | Verdict | Note |
|------|--------------------|--------|---------|------|
| lead | `<RES-model-…>` | envelope | draft \| sign \| reject | |
| critic | `<RES-model-…>` | prompt-and-scope | sign \| reject | |
| tester | `<RES-model-…>` | tdd-and-proof | sign \| reject | |
| auditor | `<RES-model-…>` | security-cost-close | sign \| reject | |

**Quorum rule:** `strict` requires every named seat to `sign`. A `reject`
blocks freeze. Disagreement that changes product behavior becomes a
`DEC-*` ticket, not a compromise paragraph.

## Aspects elicited

### Prompt

- Literal `execution.exact_prompt` the implementer will receive
- Stop conditions
- What the prompt must not say (no full-PRD dump, no extra files)

### Skills

- Load order from the factory downselect only
- Skills used to *author* this ticket stay off the implementer envelope
  unless this ticket is factory work

### Test methodology

- RED inventory + evidence actor
- Render / interaction / production-build proof if UI
- Checks that are `n/a — reason`

### Audit of output

- Verifier panel (fresh context / separate identity per intensity)
- How this ticket could be gamed
- Close qualifications

## Outcome landed on the ticket

- [ ] Intensity justified
- [ ] Executor can *prove* the outcome
- [ ] `required_capabilities` resolve in `FACTORY.md`
- [ ] `retrieval_mode` matches factory retrieval
- [ ] Write set disjoint from same-wave tickets
- [ ] Context budget green/yellow/red acted on
- [ ] Exact-prompt digest recorded in `freeze.pins`

## Conflicts

| Conflict | Behavior or assignment? | Resolution |
|----------|-------------------------|------------|
| `<what disagreed>` | behavior → DEC / PRD; assignment → rewrite envelope | `<id or n/a>` |
