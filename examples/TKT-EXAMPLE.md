# Example implementation ticket (Grok Build)

This is a **calibration example**, not a product specification. It shows the level of executor, model, skill, prompt, SDD, TDD, and results-proven detail an approved implementation issue should carry. Copy the shape, not the domain.

```yaml
linear:
  temp_id: TKT-FR001-01
  ticket_type: implementation
  title: "A visitor can add a named note and see it after reload"
  team: DEMO
  project: "notes-preview"
  milestone: n/a
  parent_temp_id: TKT-FR001
  priority: high
  estimate: "S"
  labels: ["prd", "sdd", "tdd", "notes", "grok-build"]
  assignee: grok-build
  reviewers: ["independent-verifier"]
  blocked_by: []
  blocks: ["TKT-FR001-02"]
  related: ["TKT-FR001"]

source:
  prd_path: "docs/prd/notes.md"
  prd_version: "0.1"
  prd_revision: "example-not-a-real-prd"
  functional_requirements: [FR-001]
  non_functional_requirements: [NFR-007, NFR-001]
  acceptance_scenarios: [AC-FR-001-01, AC-FR-001-02]
  decisions: [DEC-001]
  contracts: ["n/a — greenfield localStorage notes"]
  addenda: []

delivery:
  risk: low
  repository_root: "/workspace"
  expected_write_set:
    - "src/routes/index.tsx"
    - "src/components/notes/**"
    - "src/lib/notes/**"
    - "src/styles.css"
    - "tests/notes/**"
  protected_paths:
    - "public/__grok/**"
    - "server/**"
    - "src/lib/auth/**"
  rollout_gate: n/a — preview-only slice

freeze:
  status: draft
  revision: "example-unfrozen"
  prompt_contract_version: "1.0"
  pins:
    prd_revision: "example-not-a-real-prd"
    decision_revisions: ["DEC-001@example"]
    contract_revisions: ["n/a — greenfield"]
    factory_revision: "example-factory-rev"
    executor_profile_revision: "example-profiles-rev"
    addenda_revisions: ["n/a — none listed"]
    exact_prompt_digest: "example-sha256"
  cancelled:
    reason: "n/a"
    replaced_by: "n/a"

execution:
  intensity: standard
  executor: grok-build
  executor_profile: "HARNESS-PROFILES.md#grok-build"
  model: xai.grok-4.5
  capability_tier: frontier
  vendor: xai
  model_family: grok-4.5
  execution_context_id: fresh
  role: implementer
  compute_profile:
    effort: n/a
    latency_class: n/a
    token_budget: n/a
  skills: ["design-ui"]
  hooks: ["none"]
  memory: none
  tui_local_memory: forbidden
  catalog_ids: ["RES-tui-grok-build", "RES-model-grok-45", "RES-skill-design-ui", "RES-compute-grok-sandbox", "RES-qa-browser-smoke"]
  required_capabilities:
    - repository.read
    - repository.write
    - preview.live
    - browser.desktop
    - browser.mobile
    - production-build-smoke
  retrieval_mode: direct-links
  context: ticket+linked-contracts+addenda
  context_budget: green
  verifier_executor: human
  verifier_model: independent-owner
  verifiers:
    - executor: human
      model: independent-owner
      capability_tier: n/a
      execution_context_id: fresh
      role: verifier
  exact_prompt: |
    Implement approved Linear issue TKT-FR001-01 using only its stated scope and linked contracts.
    Executor: grok-build. Model: xai.grok-4.5. Role: implementer. Intensity: standard.
    Load skills in this order before any edit: design-ui.
    Retrieval mode: direct-links. Use only this ticket and its revision-pinned linked files; no graph is downselected for this program.
    Do not create TUI-local notes, TODO.md, PLAN.md, or expand AGENTS.md/CLAUDE.md.
    Follow the ticket SDD contract and TDD RED → GREEN → REFACTOR sequence.
    Run the exact verification commands as the agent evidence actor.
    Capture desktop and mobile render proof and inspect both screenshots.
    Do not add auth, a database, or any other PRD requirement.
    Do not edit protected paths. Do not weaken acceptance criteria.
    Authorized external writes: none.
    Stop and report if a blocking decision, missing skill, resource not in the factory downselect, or conflicting source appears.
    Return the required completion report and §14 results-proven analysis. Do not close the issue yourself.
  stop_conditions:
    - "Auth, Postgres, or extra routes appear necessary — they are out of scope"
    - "design-ui skill cannot be loaded"
    - "Render proof is blank or the console has uncaught errors after two fix loops"
  authorized_external_writes: ["none"]
  user_communication: chat-preview
  evidence_actor: agent

closure:
  actor: owner
  requires: [verifier-accepted, evidence-complete, replan-recorded]
```

## 1. Focused outcome

**Outcome**: A visitor types a note title, submits it, sees it in the list, and still sees it after a full page reload.

**Why this slice exists**: It is the smallest independently reviewable vertical slice of FR-001 (create + persist notes) and can be previewed without accounts.

**Success signal**: Desktop and mobile screenshots show the new note in the list after reload; the focused tests passed; `localStorage` contains the note; console is clean.

## 2. Focused context

- **Persona / caller**: First-time visitor on a phone or laptop, not signed in
- **Trigger / precondition**: Empty notes list on `/`
- **Expected result**: Named note appears immediately and survives reload
- **Business / system value**: Proves the core loop before sharing or sync work
- **Relevant source excerpts**: FR-001 SHALL create a note; DEC-001 stores notes in `localStorage` until accounts exist
- **Linked contracts / visuals**: this ticket only

## 3. Verified current-state evidence

| Concern | Path / command / artifact | Verified fact |
|---------|---------------------------|---------------|
| Entry point | `src/routes/index.tsx` | Home route exists or must be scaffolded |
| Reproduction / baseline test | `tests/notes/create-note.test.ts` | Missing before this ticket — RED is "file or assertion not found" |
| Relevant module boundary | `src/lib/notes/` | No notes module yet |
| Public compatibility surface | `localStorage` key `notes.v1` | Must be created; no prior data to preserve |
| Generated / protected code | `public/__grok/**`, `server/**` | Do not edit |
| Reference UI / response | n/a — greenfield | Target: titled list, input, primary submit |

## 4. Scope boundary

### In scope

- Notes list, create form, `localStorage` persistence, empty/error states, desktop + mobile layout
- Unit tests for add/persist and a browser interaction that adds a note

### Explicitly out of scope

- Auth, accounts, Postgres, sharing, edit, delete, markdown, search
- Brand/OG card generation (separate `og` pass if the app needs a custom card)

### Allowed write set

- `src/routes/index.tsx`, `src/components/notes/**`, `src/lib/notes/**`, `src/styles.css`, `tests/notes/**`

### Protected / generated paths

- `public/__grok/**`, `server/**`, `src/lib/auth/**`, `src/routes/auth/popup.tsx` (must not be created)

## 5. SDD contract — specification-driven development

### 5.1 Target behavior

- **Inputs and preconditions**: Title string, 1–80 characters, trimmed
- **Outputs and state changes**: Note `{ id, title, createdAt }` prepended to `notes.v1` and visible in the list
- **Invariants**: Empty title does not write storage; reload reads the same array
- **Prohibited behavior**: Silent drop of a valid title; auth prompts; network calls
- **Idempotency / ordering / concurrency**: Single-tab; last write wins; newest first

### 5.2 Components and control flow

| Step | Component / boundary | Responsibility | Input → output | Failure behavior |
|------|----------------------|----------------|----------------|------------------|
| 1 | `NoteForm` | Capture title | string → submit intent | Inline validation, no write |
| 2 | `notesStorage` | Persist array | note → `notes.v1` | Keep prior list; show error |
| 3 | `NoteList` | Render notes | array → list UI | Empty state when length 0 |

### 5.3 Interface and data contract

| Surface | Current contract | Required delta | Compatibility rule | Versioned artifact |
|---------|------------------|----------------|--------------------|--------------------|
| `localStorage notes.v1` | none | `{id:string,title:string,createdAt:string}[]` | Additive v1 only | `src/lib/notes/schema.ts` |

Valid: `[{"id":"n1","title":"Grocery list","createdAt":"2026-08-26T00:00:00.000Z"}]`
Invalid: `[{title:""}]`, non-array, missing `id`.

### 5.4 Error, degraded, and UX states

| Condition | Expected system behavior | User/operator signal | Retry/recovery | Telemetry |
|-----------|--------------------------|----------------------|----------------|-----------|
| Empty / whitespace title | No write | Inline "Enter a title" | User corrects | none — no backend |
| `localStorage` throws | Keep in-memory list | Banner "Could not save on this device" | Retry submit | none |
| Empty list | No dummy rows | Empty state with CTA | n/a | none |

Success, loading (none — local), empty, validation, and mobile (≥44px submit) states are required. Permission/offline/auth states are n/a.

### 5.5 Cross-cutting constraints

- **Security / privacy**: No PII collection; do not log note bodies
- **Performance / capacity**: Form to visible item < 100ms on a warm page
- **Reliability**: Reload restores v1 notes
- **Observability**: n/a — no backend
- **Accessibility / localization**: Labelled input, submit by Enter, WCAG 2.2 AA contrast; en-US only
- **Cost**: No LLM or network calls
- **Supply chain / reproducibility**: No new dependencies without a decision

### 5.6 Locked decisions and permitted discretion

**Locked**:

- DEC-001: `localStorage` persistence until accounts exist
- No auth, no database
- Tokens in `src/styles.css` `@theme`; no ad-hoc hex in JSX

**Implementation may choose**:

- id generation (`crypto.randomUUID` vs nanoid-in-house)
- list item markup, as long as the note title is visible text

## 6. TDD contract — test-driven development

### 6.1 Test inventory

| Test ID | Behavior / risk proven | Level | Fixture / boundary | First RED signal | GREEN threshold |
|---------|------------------------|-------|--------------------|------------------|-----------------|
| TST-001 | Valid title appears in list | unit | empty store | missing `addNote` or assertion fail | list contains title |
| TST-002 | Empty title does not persist | unit | empty store | write allowed | storage unchanged |
| TST-003 | Reload restores notes | unit | seeded `notes.v1` | load returns [] | seeded title present |
| TST-004 | Visitor can add a note in the UI | e2e | empty preview | note not in a11y tree | title visible after submit and reload |

### 6.2 Red → green → refactor sequence

1. **RED**: Add TST-001; expect missing module or failing assertion on `addNote`.
2. **GREEN**: Implement storage + form minimum; TST-001–003 pass.
3. **REFACTOR**: Extract storage from the route; re-run focused tests.
4. Repeat for TST-004 against the live preview.

### 6.3 Fixtures, mocks, and test boundaries

- **Fixtures / factories**: in-memory `localStorage` shim
- **Mock/fake policy**: do not mock `NoteForm` or `NoteList`; storage may be shimmed
- **Contract boundary**: schema parse of `notes.v1`
- **Isolation / cleanup**: clear `notes.v1` after each test
- **Flake controls**: no network, no timers
- **Test data safety**: synthetic titles only

### 6.4 Exact verification commands

Run from `/workspace` in this order. A check that cannot run is `not run`, never `passed`.

| Order | Check | Exact command / CI job | Expected result | Environment / credentials | Evidence actor | Evidence retained |
|-------|-------|------------------------|-----------------|---------------------------|----------------|-------------------|
| 1 | Baseline / RED | `npx vitest run tests/notes/create-note.test.ts` | Missing file or TST-001 assertion failure | Local / no secrets | agent | terminal excerpt |
| 2 | Focused GREEN | `npx vitest run tests/notes` | TST-001–003 pass | Local / no secrets | agent | terminal summary |
| 3 | Static / build | `npm run typecheck` and `npm run build` | Exit 0 | Pinned Node 22 | agent | terminal summary |
| 4 | Dev render | `node scripts/browser-smoke.mjs http://127.0.0.1:8080/ /workspace/screenshots/notes-dev.png` | Visible content, no console errors, no mobile overflow | Live preview | agent | png + json |
| 5 | Interaction | `agent-browser` batch: add "Grocery list", reload, assert list text | Title visible after reload | Live preview | agent | screenshot `notes-added.png` |
| 6 | Production render | `npm run preview:restart` then smoke on `:8081` with dev baseline | No divergence | Built output | agent | png + json |
| 7 | NFR a11y | Visual inspect of both screenshots + labelled input in a11y snapshot | Contrast holds, target ≥ 44px | agent eyes | agent | notes in §14 |

## 7. Implementation sequence

1. Write TST-001–003 and watch RED for the intended reason
2. Implement schema, storage, form, list, empty/validation states
3. Wire the home route; apply `design-ui` tokens
4. Run interaction + desktop/mobile + production-build smoke
5. Refactor only inside the write set; re-run focused tests

## 8. Acceptance scenarios

```gherkin
@AC-FR-001-01 @FR-001 @TST-001 @TST-004
Scenario: Visitor adds a named note
  Given the notes list is empty
  When the visitor submits the title "Grocery list"
  Then "Grocery list" is visible in the list
  And notes.v1 contains one item with that title

@AC-FR-001-02 @FR-001 @TST-002
Scenario: Empty title is rejected
  Given the notes list is empty
  When the visitor submits a blank title
  Then no note is added
  And an inline validation message is shown
```

## 9. Dependencies and parallel safety

- **Blocked by**: none
- **Blocks**: TKT-FR001-02 (edit/delete) until create+persist exists
- **Related**: TKT-FR001 parent
- **Parallel-safe with**: brand/OG subagent if it only writes `public/` + `src/lib/og/site.json`
- **Merge / release order**: this ticket first

## 10. Rollout, rollback, and operational proof

- **Release mechanism**: preview HMR, then production build smoke
- **Promotion gate**: scenarios visible on desktop and mobile, console clean
- **Rollback trigger**: blank preview, storage schema exception, typecheck/build failure
- **Rollback or roll-forward procedure**: revert the write-set diff
- **Data recovery implications**: discard `notes.v1` if schema is wrong; no server data
- **Post-release proof**: screenshots + interaction log attached to the issue

## 11. Definition of done

- [ ] AC-FR-001-01 and AC-FR-001-02 are demonstrably satisfied
- [ ] RED evidence was for a missing notes behavior, then GREEN/regression/build passed
- [ ] Desktop and mobile screenshots inspected; console clean; production build did not diverge
- [ ] Diff stays inside the write set; auth/db/protected paths untouched
- [ ] Completion report and §14 pack attached
- [ ] Verifier has not yet accepted — implementer must not close

## 12. Required completion report

The implementer MUST report:

1. Outcome delivered, mapped to TKT-FR001-01 / FR-001 / AC-FR-001-01 / AC-FR-001-02
2. SDD summary: files, storage key, observable behavior
3. TDD evidence: RED signal, GREEN/build/smoke/interaction commands and results
4. Checks not run, with reason and owner
5. Rollout/rollback, privacy, compatibility notes
6. Residual risks and follow-ups

## 13. Execution assignment

- **Harness**: `grok-build` — chat-only user, live preview, agent-run QA
- **Model / role**: `xai.grok-4.5` / implementer
- **Skills to open before first edit**: `design-ui`
- **Forbidden**: asking the user to run commands; adding auth/db; inventing `imagine_*` tools; editing protected paths
- **Exact prompt**: see `execution.exact_prompt`
- **Verifier**: independent class, `role: verifier`, no implementation

## 14. Results-proven analysis

Fill at completion. Do not close while any required row is empty or `not run` without owner + disposition.

| Gate | Command / artifact | Result | Why this proves the outcome |
|------|--------------------|--------|-----------------------------|
| RED | TST-001 first run | `<paste excerpt>` | Failed because `addNote` / notes module did not exist — not because of env |
| GREEN | `npx vitest run tests/notes` | `<pass count>` | Happy path, empty title, and reload contract |
| Build | `npm run typecheck` + `npm run build` | exit 0 | Production compile |
| Dev render | `notes-dev.png` + `-mobile.png` + json | inspected | Not blank; no overflow; title chrome visible |
| Interaction | `notes-added.png` after reload | title visible | AC-FR-001-01 observed, not inferred |
| Production | `:8081` smoke vs dev baseline | no divergence | Dev-only success is not done |
| Write set | git diff paths | subset of allowed | No auth, no protected paths |
| Verifier | independent review | pending/accepted | Implementer did not self-close |
