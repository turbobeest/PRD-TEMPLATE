# Skill — PRD author (SOFTWARE)

Catalog id: `RES-skill-prd-author`  
`used_in`: software  
`used_by_role`: prd-author  
`shapes`: [prd.draft, prd.revise]

## When to load

Drafting or revising a 14-section PRD. Not while implementing a product
ticket. Not while dispatching a frozen ticket.

## Inputs

- `PRD-TEMPLATE.md` (section and diagram ids are frozen)
- Approved Product Brief at `source.product_brief` (`status: go`)
- Evidence paths the owner named
- Shared graph if `FACTORY.md` retrieval is `shared-graph`

## Procedure

1. Read the brief. If it is missing, mutable, non-`go`, or contradictory,
   stop. That is a PRODUCT gate, not a SOFTWARE invention.
2. Preserve every audit id: `01-vision` … `14-out-of-scope` and
   diagrams `architecture`, `data-flow`, `integration-surface`.
3. Fill FR blocks completely, or write `n/a — reason`.
4. Report blocking decisions instead of inventing facts.
5. Do not name Claude vs Codex vs Grok Build inside §01–§14.
6. Do not implement product code. Do not write to the issue tracker.
7. Do not create `TODO.md` / `PLAN.md` / TUI-local notes.

## Output

- PRD markdown that `validate_prd.py` can score
- Gaps list for anything still `tbd` / `unknown`
- Pointer to brief revision pinned in §00
