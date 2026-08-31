# Skill — ticket architect (FACTORY → pack)

Catalog id: `RES-skill-ticket-architect`  
`used_in`: architect  
`used_by_role`: development-architect  
`shapes`: [ticket.decompose, ticket.wave, ticket.intensity]

## When to load

After HARNESS-001…006 are accepted. Before any product implementer
starts. This skill writes the pack. It does not run the queue.

## Inputs

- Approved PRD + decisions + contracts
- `FACTORY.md` downselect, `capability_resolution`, retrieval
- `LINEAR-TICKET-TEMPLATE.md`, `HARNESS-PROFILES.md`
- Shared graph if downselected

## Procedure

1. Map every SHALL to a vertical ticket. Parents are `executor: none`.
2. Pick intensity. Escalate; do not start at `strict`.
3. Publish waves from disjoint write sets. Same file → sequential.
4. Assign an executor that can *prove* the outcome.
5. For `strict` (and factory `panel_policy.standard` if required),
   run the architect panel and write
   `examples/adjudication/TEMPLATE.md` →
   `work/ticket-pack/adjudication/<temp_id>.md`.
6. Yellow depth → addenda. Red → split.
7. Do not implement product FRs. Do not close issues.
8. Do not paste authoring skills onto implementer envelopes.

## Output

- `work/ticket-pack/` with parents, slices, waves, exact prompts
- Coverage gaps, cycles, unprovable tickets listed
- Adjudication records where policy requires them
