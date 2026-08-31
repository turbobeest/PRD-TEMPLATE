# Skill — envelope compiler (ticket YAML)

Catalog id: `RES-skill-envelope-compiler`  
`used_in`: architect  
`used_by_role`: development-architect  
`shapes`: [ticket.envelope, prompt.exact, ticket.caps]

## When to load

After the architect has the outcome, write set, and intensity. This
skill fills `execution` + `freeze` + `closure`. It does not invent scope.

## Inputs

- Draft ticket body (outcome, SDD/TDD as intensity requires)
- `FACTORY.md` downselect + `capability_resolution`
- `HARNESS-PROFILES.md` for the chosen executor
- Adjudication record if policy required one

## Procedure

1. Copy only resources in the downselect. Missing → stop or prep ticket.
2. Set `required_capabilities` from proof needs, not from vibes.
3. Set `retrieval_mode` to the factory default unless the ticket
   justifies `direct-links` on a shared-graph program.
4. Write `exact_prompt` as literal text. Hash it into `freeze.pins`.
5. Unused knobs are `n/a — reason`.
6. Verifier independence follows intensity: lite optional; standard
   fresh context; strict separate identity + all panel verifiers accept.
7. `closure.actor` is owner or authorized-automation. Never the
   implementer.

## Output

- Valid execution YAML for `validate_ticket.py --stage sync`
- Prompt digest
- List of rejected executors and why they cannot prove the outcome
