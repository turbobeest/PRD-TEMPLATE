# Tracker sync manifest (example)

Markdown pack is canonical. Linear / Jira / GitHub are adapters. Copy to `work/ticket-pack/SYNC.md` when an authorized write creates tracker issues.

Any digest mismatch is **drift**. The response depends on lifecycle state (`TICKET-DEVELOPMENT-PROCESS.md` §7.1):

| State | Response |
|-------|----------|
| draft / backlog | Revise, record history, re-synchronize |
| frozen / in-progress | Cancel-and-replace (reason + `replaced_by`); never edit underfoot |
| verifier-accepted / closed | Immutable; open a follow-up or regression ticket |
| cancelled | Retain reason and replacement id |

The manifest is an adapter record, not the immutability mechanism: markdown-only programs get the same guarantee from each ticket's `freeze.pins`, which pin the PRD, decisions, contracts, factory, executor-profile, addenda revisions, and the exact-prompt digest.

```yaml
sync:
  pack: work/ticket-pack/
  pack_revision: "<git commit of the pack>"
  factory_revision: "<git commit / content hash of FACTORY.md>"
  tracker: linear | jira | github-issues | markdown
  synced_on: YYYY-MM-DD
  synced_by: "<owner or authorized-automation>"

issues:
  - temp_id: TKT-FR001-01
    tracker_id: "<LIN-123 or n/a>"
    ticket_digest: "<sha256 of frozen ticket markdown>"
    addenda_digests:
      - path: work/ticket-pack/addenda/TKT-FR001-01-physics.md
        revision: "<sha256 or git blob>"
    executor_profile_revision: "<git commit of HARNESS-PROFILES.md>"
    status: draft | frozen | in-progress | verifier-accepted | closed | cancelled
    cancelled_reason: "<n/a unless status: cancelled>"
    replaced_by: "<ticket id or n/a>" 
```
