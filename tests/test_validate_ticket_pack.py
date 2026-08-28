from __future__ import annotations

import importlib.util
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "scripts" / "validate_ticket_pack.py"
PACK = ROOT / "examples" / "ticket-pack"
FACTORY = PACK / "FACTORY.md"


def load_validator():
    spec = importlib.util.spec_from_file_location("validate_ticket_pack", SCRIPT)
    assert spec and spec.loader
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


validator = load_validator()


def _write(directory: Path, name: str, body: str) -> None:
    (directory / name).write_text(body, encoding="utf-8")


FACTORY_STUB = """```yaml
factory:
  status: implementing
downselect:
  catalog_ids:
    - RES-tui-grok-build
    - RES-model-grok-45
  blocked: []
prep:
  tickets: [HARNESS-001]
  status: accepted
```
"""

HARNESS_STUB = """```yaml
tracker:
  temp_id: HARNESS-001
  ticket_type: harness-prep
  blocked_by: []
  wave: "0"
  prep_status: accepted
```
"""


class ValidateTicketPackTests(unittest.TestCase):
    def test_example_pack_passes(self):
        result = validator.validate_pack(PACK, FACTORY)
        self.assertTrue(result.valid, result.errors)

    def test_write_set_overlap_detection(self):
        self.assertTrue(validator.write_sets_overlap("src/components/notes/**", "src/components/notes/NoteEditor.tsx"))
        self.assertFalse(validator.write_sets_overlap("src/components/notes/NoteEditor.tsx", "src/components/settings/**"))
        self.assertFalse(validator.write_sets_overlap("src/lib/notes/**", "src/lib/settings/**"))

    def test_product_ticket_must_reach_prep(self):
        with tempfile.TemporaryDirectory() as raw:
            directory = Path(raw)
            _write(directory, "FACTORY.md", FACTORY_STUB)
            _write(directory, "HARNESS-001.md", HARNESS_STUB)
            _write(
                directory,
                "TKT-A.md",
                """```yaml
linear:
  temp_id: TKT-A
  ticket_type: implementation
  blocked_by: []
tracker:
  wave: "1"
delivery:
  expected_write_set:
    - src/a.ts
execution:
  catalog_ids:
    - RES-tui-grok-build
```
""",
            )
            result = validator.validate_pack(directory, directory / "FACTORY.md")
        self.assertFalse(result.valid)
        self.assertIn("unblocked-by-prep", {issue.code for issue in result.errors})

    def test_catalog_id_must_be_downselected(self):
        with tempfile.TemporaryDirectory() as raw:
            directory = Path(raw)
            _write(directory, "FACTORY.md", FACTORY_STUB)
            _write(directory, "HARNESS-001.md", HARNESS_STUB)
            _write(
                directory,
                "TKT-A.md",
                """```yaml
linear:
  temp_id: TKT-A
  ticket_type: implementation
  blocked_by: [HARNESS-001]
tracker:
  wave: "1"
delivery:
  expected_write_set:
    - src/a.ts
execution:
  catalog_ids:
    - RES-tui-claude-code
```
""",
            )
            result = validator.validate_pack(directory, directory / "FACTORY.md")
        self.assertFalse(result.valid)
        self.assertIn("catalog-id-not-downselected", {issue.code for issue in result.errors})

    def test_same_wave_write_sets_must_be_disjoint(self):
        with tempfile.TemporaryDirectory() as raw:
            directory = Path(raw)
            _write(directory, "FACTORY.md", FACTORY_STUB)
            _write(directory, "HARNESS-001.md", HARNESS_STUB)
            ticket = """```yaml
linear:
  temp_id: {temp_id}
  ticket_type: implementation
  blocked_by: [HARNESS-001]
tracker:
  wave: "1"
delivery:
  expected_write_set:
    - src/components/notes/**
execution:
  catalog_ids:
    - RES-tui-grok-build
```
"""
            _write(directory, "TKT-A.md", ticket.format(temp_id="TKT-A"))
            _write(directory, "TKT-B.md", ticket.format(temp_id="TKT-B"))
            result = validator.validate_pack(directory, directory / "FACTORY.md")
        self.assertFalse(result.valid)
        self.assertIn("wave-write-set-overlap", {issue.code for issue in result.errors})

    def test_dependency_cycle_fails(self):
        with tempfile.TemporaryDirectory() as raw:
            directory = Path(raw)
            _write(directory, "FACTORY.md", FACTORY_STUB)
            _write(directory, "HARNESS-001.md", HARNESS_STUB)
            _write(
                directory,
                "TKT-A.md",
                """```yaml
linear:
  temp_id: TKT-A
  ticket_type: implementation
  blocked_by: [HARNESS-001, TKT-B]
tracker:
  wave: "1"
delivery:
  expected_write_set:
    - src/a.ts
execution:
  catalog_ids:
    - RES-tui-grok-build
```
""",
            )
            _write(
                directory,
                "TKT-B.md",
                """```yaml
linear:
  temp_id: TKT-B
  ticket_type: implementation
  blocked_by: [HARNESS-001, TKT-A]
tracker:
  wave: "2"
delivery:
  expected_write_set:
    - src/b.ts
execution:
  catalog_ids:
    - RES-tui-grok-build
```
""",
            )
            result = validator.validate_pack(directory, directory / "FACTORY.md")
        self.assertFalse(result.valid)
        self.assertIn("dependency-cycle", {issue.code for issue in result.errors})

    def test_prep_not_accepted_fails(self):
        with tempfile.TemporaryDirectory() as raw:
            directory = Path(raw)
            _write(
                directory,
                "FACTORY.md",
                FACTORY_STUB.replace("status: accepted", "status: not-started"),
            )
            _write(directory, "HARNESS-001.md", HARNESS_STUB)
            result = validator.validate_pack(directory, directory / "FACTORY.md")
        self.assertFalse(result.valid)
        self.assertIn("prep-not-accepted", {issue.code for issue in result.errors})

    def test_prep_status_contradiction_fails(self):
        with tempfile.TemporaryDirectory() as raw:
            directory = Path(raw)
            _write(directory, "FACTORY.md", FACTORY_STUB)
            _write(
                directory,
                "HARNESS-001.md",
                HARNESS_STUB.replace("prep_status: accepted", "prep_status: failed"),
            )
            result = validator.validate_pack(directory, directory / "FACTORY.md")
        self.assertFalse(result.valid)
        self.assertIn("prep-status-contradiction", {issue.code for issue in result.errors})

    def test_cli_json_example_pack(self):
        completed = subprocess.run(
            [sys.executable, str(SCRIPT), "--json", str(PACK), "--factory", str(FACTORY)],
            cwd=ROOT,
            check=False,
            capture_output=True,
            text=True,
        )
        payload = json.loads(completed.stdout)
        self.assertEqual(0, completed.returncode, completed.stderr)
        self.assertTrue(payload["valid"])


CAP_FACTORY_STUB = """```yaml
factory:
  status: implementing
downselect:
  catalog_ids:
    - RES-tui-grok-build
    - RES-model-grok-45
    - RES-compute-sandbox
  memory: none
  blocked: []
capability_resolution:
  - capability: preview.live
    resource: RES-compute-sandbox
    executor: [grok-build]
    proof: HARNESS-001
    restriction: none
prep:
  tickets: [HARNESS-001]
  status: accepted
```
"""

CAP_TICKET = """```yaml
linear:
  temp_id: TKT-CAP
  ticket_type: implementation
  blocked_by: [HARNESS-001]
tracker:
  wave: "1"
delivery:
  expected_write_set:
    - src/cap.ts
execution:
  executor: grok-build
  retrieval_mode: direct-links
  required_capabilities:
    - preview.live
  catalog_ids:
    - RES-tui-grok-build
```
"""


class CapabilityResolutionTests(unittest.TestCase):
    def _run(self, factory: str, ticket: str, harness: str = HARNESS_STUB):
        with tempfile.TemporaryDirectory() as raw:
            directory = Path(raw)
            _write(directory, "FACTORY.md", factory)
            _write(directory, "HARNESS-001.md", harness)
            _write(directory, "TKT-CAP.md", ticket)
            return validator.validate_pack(directory, directory / "FACTORY.md")

    def test_resolved_capability_passes(self):
        result = self._run(CAP_FACTORY_STUB, CAP_TICKET)
        self.assertTrue(result.valid, result.errors)

    def test_unresolved_capability_fails(self):
        ticket = CAP_TICKET.replace("- preview.live", "- browser.desktop")
        result = self._run(CAP_FACTORY_STUB, ticket)
        self.assertFalse(result.valid)
        self.assertIn("capability-unresolved", {issue.code for issue in result.errors})

    def test_provider_not_downselected_fails(self):
        factory = CAP_FACTORY_STUB.replace("    - RES-compute-sandbox\n", "")
        result = self._run(factory, CAP_TICKET)
        self.assertFalse(result.valid)
        self.assertIn(
            "capability-provider-not-downselected", {issue.code for issue in result.errors}
        )

    def test_executor_mismatch_fails(self):
        factory = CAP_FACTORY_STUB.replace("executor: [grok-build]", "executor: [claude-code]")
        result = self._run(factory, CAP_TICKET)
        self.assertFalse(result.valid)
        self.assertIn("capability-executor-mismatch", {issue.code for issue in result.errors})

    def test_failed_prep_evidence_fails(self):
        harness = HARNESS_STUB.replace("prep_status: accepted", "prep_status: failed")
        result = self._run(CAP_FACTORY_STUB, CAP_TICKET, harness=harness)
        self.assertFalse(result.valid)
        self.assertIn("capability-prep-unproven", {issue.code for issue in result.errors})

    def test_missing_proof_fails(self):
        factory = CAP_FACTORY_STUB.replace("proof: HARNESS-001", "proof: none")
        result = self._run(factory, CAP_TICKET)
        self.assertFalse(result.valid)
        self.assertIn("capability-prep-unproven", {issue.code for issue in result.errors})

    def test_deprecated_capability_alias_warns_and_resolves(self):
        factory = CAP_FACTORY_STUB.replace(
            "  - capability: preview.live",
            "  - capability: repository.read\n    resource: RES-compute-sandbox\n"
            "    executor: [grok-build]\n    proof: HARNESS-001\n    restriction: none\n"
            "  - capability: repository.write\n    resource: RES-compute-sandbox\n"
            "    executor: [grok-build]\n    proof: HARNESS-001\n    restriction: none\n"
            "  - capability: preview.live",
        )
        ticket = CAP_TICKET.replace("- preview.live", "- repository.read-write")
        result = self._run(factory, ticket)
        self.assertTrue(result.valid, result.errors)
        self.assertIn("deprecated-capability-alias", {issue.code for issue in result.warnings})

    def test_shared_graph_without_downselected_graph_fails(self):
        ticket = CAP_TICKET.replace("retrieval_mode: direct-links", "retrieval_mode: shared-graph")
        result = self._run(CAP_FACTORY_STUB, ticket)
        self.assertFalse(result.valid)
        self.assertIn("graph-not-downselected", {issue.code for issue in result.errors})

    def test_shared_graph_with_graph_memory_passes(self):
        factory = CAP_FACTORY_STUB.replace("  memory: none", "  memory: RES-memory-repo-graph")
        ticket = CAP_TICKET.replace("retrieval_mode: direct-links", "retrieval_mode: shared-graph")
        result = self._run(factory, ticket)
        self.assertTrue(result.valid, result.errors)

    def test_direct_links_never_requires_a_graph(self):
        result = self._run(CAP_FACTORY_STUB, CAP_TICKET)
        self.assertNotIn("graph-not-downselected", {issue.code for issue in result.errors})


if __name__ == "__main__":
    unittest.main()
