# Example ticket pack — notes-preview

Calibration pack for `scripts/validate_ticket_pack.py`. Not a product specification.

**PRD**: `docs/prd/notes.md@0.1` (imaginary)
**Factory**: `FACTORY.md` in this directory
**Orchestrator**: grok-build / xai.grok-4.5
**Tracker**: markdown pack (no external writes)
**Prep**: accepted

## Wave schedule

```text
Wave 0  HARNESS-001 .. HARNESS-006     # factory proven
Wave 1  TKT-FR001-01                   # create + persist notes
Wave 2  TKT-FR001-02 || TKT-FR002-01   # edit title || settings panel (disjoint writes)
```

## Graph

| ID | Type | Wave | Blocked by | Write set |
|----|------|------|------------|-----------|
| HARNESS-001 | harness-prep | 0 | none | n/a |
| HARNESS-002 | harness-prep | 0 | HARNESS-001 | n/a |
| HARNESS-003 | harness-prep | 0 | HARNESS-002 | n/a |
| HARNESS-004 | harness-prep | 0 | HARNESS-002 | n/a |
| HARNESS-005 | harness-prep | 0 | HARNESS-001 | n/a |
| HARNESS-006 | harness-prep | 0 | HARNESS-003,004,005 | n/a |
| TKT-FR001 | parent | n/a | HARNESS-006 | n/a |
| TKT-FR001-01 | implementation | 1 | HARNESS-006 | notes lib/components + home route |
| TKT-FR001-02 | implementation | 2 | HARNESS-006, TKT-FR001-01 | notes editor only |
| TKT-FR002-01 | implementation | 2 | HARNESS-006 | settings lib/components |

Wave 2 is parallel-safe: `src/components/notes/NoteEditor.tsx` does not overlap `src/components/settings/**`.

## Coverage

| Requirement | Tickets | Status |
|-------------|---------|--------|
| FR-001 create/persist | TKT-FR001-01 | planned |
| FR-001 edit title | TKT-FR001-02 | planned |
| FR-002 settings | TKT-FR002-01 | planned |

## Pack checks

```bash
python scripts/validate_ticket_pack.py examples/ticket-pack --factory examples/ticket-pack/FACTORY.md
```
