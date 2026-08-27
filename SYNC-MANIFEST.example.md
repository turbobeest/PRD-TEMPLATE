# Tracker sync manifest (example)

Markdown pack is canonical. Linear / Jira / GitHub are adapters. Copy to `work/ticket-pack/SYNC.md` when an authorized write creates tracker issues.

Any digest mismatch is **drift**: cancel-and-replace the ticket; do not edit an in-progress envelope.

```yaml
sync:
  pack: work/ticket-pack/
  pack_revision: "<git commit of the pack>"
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
```
