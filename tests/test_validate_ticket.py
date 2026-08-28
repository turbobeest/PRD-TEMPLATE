from __future__ import annotations

import importlib.util
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "scripts" / "validate_ticket.py"
TICKET_TEMPLATE = ROOT / "LINEAR-TICKET-TEMPLATE.md"
EXAMPLE = ROOT / "examples" / "TKT-EXAMPLE.md"
LITE = ROOT / "examples" / "TKT-LITE-EXAMPLE.md"
PROFILES = ROOT / "HARNESS-PROFILES.md"
PROCESS = ROOT / "TICKET-DEVELOPMENT-PROCESS.md"
FACTORY = ROOT / "FACTORY.example.md"
AGENTS = ROOT / "AGENTS.example.md"
CLAUDE = ROOT / "CLAUDE.example.md"


def load_validator():
    spec = importlib.util.spec_from_file_location("validate_ticket", SCRIPT)
    assert spec and spec.loader
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


validator = load_validator()


class ValidateTicketTests(unittest.TestCase):
    def test_canonical_ticket_template_passes(self):
        result = validator.validate(TICKET_TEMPLATE)
        self.assertTrue(result.valid, result.errors)

    def test_example_ticket_passes(self):
        result = validator.validate(EXAMPLE)
        self.assertTrue(result.valid, result.errors)

    def test_lite_ticket_passes_without_sdd_cathedral(self):
        result = validator.validate(LITE)
        self.assertTrue(result.valid, result.errors)
        self.assertEqual("lite", validator._intensity(LITE.read_text(encoding="utf-8"), validator._execution_block(LITE.read_text(encoding="utf-8"))))

    def test_harness_profiles_pass(self):
        result = validator.validate_harness_profiles(PROFILES)
        self.assertTrue(result.valid, result.errors)

    def test_process_doc_and_factory_record_pass(self):
        process = validator.validate_process_doc(PROCESS)
        factory = validator.validate_factory_record(FACTORY)
        self.assertTrue(process.valid, process.errors)
        self.assertTrue(factory.valid, factory.errors)

    def test_short_overlays_pass(self):
        agents = validator.validate_overlay(
            AGENTS, tokens=validator.AGENTS_TOKENS, max_lines=validator.MAX_AGENTS_LINES, kind="agents"
        )
        claude = validator.validate_overlay(
            CLAUDE, tokens=validator.CLAUDE_TOKENS, max_lines=validator.MAX_CLAUDE_LINES, kind="claude"
        )
        self.assertTrue(agents.valid, agents.errors)
        self.assertTrue(claude.valid, claude.errors)

    def test_missing_execution_block_fails(self):
        text = TICKET_TEMPLATE.read_text(encoding="utf-8").replace("execution:", "runtime:", 1)
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "missing-execution.md"
            path.write_text(text, encoding="utf-8")
            result = validator.validate(path)
        self.assertFalse(result.valid)
        self.assertIn("missing-execution-block", {issue.code for issue in result.errors})

    def test_missing_results_proven_heading_fails(self):
        text = TICKET_TEMPLATE.read_text(encoding="utf-8").replace(
            "## 14. Results-proven analysis", "## 14. Evidence", 1
        )
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "missing-heading.md"
            path.write_text(text, encoding="utf-8")
            result = validator.validate(path)
        self.assertFalse(result.valid)
        self.assertIn("missing-heading", {issue.code for issue in result.errors})

    def test_grok_build_local_tui_warns(self):
        text = EXAMPLE.read_text(encoding="utf-8").replace(
            "user_communication: chat-preview", "user_communication: local-tui", 1
        )
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "wrong-comms.md"
            path.write_text(text, encoding="utf-8")
            result = validator.validate(path)
        self.assertTrue(result.valid, result.errors)
        self.assertIn("grok-build-communication", {issue.code for issue in result.warnings})

    def test_cli_json_and_profiles(self):
        completed = subprocess.run(
            [
                sys.executable,
                str(SCRIPT),
                "--json",
                str(TICKET_TEMPLATE),
                str(EXAMPLE),
                "--profiles",
                str(PROFILES),
                "--process",
                str(PROCESS),
                "--factory",
                str(FACTORY),
                "--agents",
                str(AGENTS),
                "--claude",
                str(CLAUDE),
            ],
            cwd=ROOT,
            check=False,
            capture_output=True,
            text=True,
        )
        payload = json.loads(completed.stdout)
        self.assertEqual(0, completed.returncode, completed.stderr)
        self.assertTrue(all(item["valid"] for item in payload))


class StageAndMigrationTests(unittest.TestCase):
    def _validate_text(self, text: str, stage: str = "draft"):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "ticket.md"
            path.write_text(text, encoding="utf-8")
            return validator.validate(path, stage=stage)

    def test_invalid_intensity_fails_instead_of_defaulting(self):
        text = EXAMPLE.read_text(encoding="utf-8").replace(
            "intensity: standard", "intensity: extreme", 1
        )
        result = self._validate_text(text)
        self.assertFalse(result.valid)
        self.assertIn("invalid-intensity", {issue.code for issue in result.errors})

    def test_placeholder_intensity_fails_at_sync(self):
        result = validator.validate(TICKET_TEMPLATE, stage="sync")
        codes = {issue.code for issue in result.errors}
        self.assertFalse(result.valid)
        self.assertIn("unresolved-intensity", codes)
        self.assertIn("unresolved-executor", codes)

    def test_template_still_passes_at_draft(self):
        result = validator.validate(TICKET_TEMPLATE, stage="draft")
        self.assertTrue(result.valid, result.errors)

    def test_sync_requires_freeze_and_closure_blocks(self):
        text = EXAMPLE.read_text(encoding="utf-8")
        text = text.replace("freeze:", "freeze_removed:", 1).replace("closure:", "closure_removed:", 1)
        result = self._validate_text(text, stage="sync")
        codes = {issue.code for issue in result.errors}
        self.assertFalse(result.valid)
        self.assertIn("missing-freeze-block", codes)
        self.assertIn("missing-closure-block", codes)

    def test_execute_requires_frozen_status_and_pins(self):
        result = self._validate_text(EXAMPLE.read_text(encoding="utf-8"), stage="execute")
        self.assertFalse(result.valid)
        self.assertIn("not-frozen", {issue.code for issue in result.errors})

    def test_execute_passes_when_frozen_with_pins(self):
        text = EXAMPLE.read_text(encoding="utf-8").replace("status: draft", "status: frozen", 1)
        result = self._validate_text(text, stage="execute")
        self.assertTrue(result.valid, result.errors)

    def test_execute_fails_on_placeholder_pin(self):
        text = EXAMPLE.read_text(encoding="utf-8").replace("status: draft", "status: frozen", 1)
        text = text.replace('exact_prompt_digest: "example-sha256"', 'exact_prompt_digest: "<sha256>"', 1)
        result = self._validate_text(text, stage="execute")
        self.assertFalse(result.valid)
        self.assertIn("missing-freeze-pin", {issue.code for issue in result.errors})

    def test_close_requires_valid_actor(self):
        text = EXAMPLE.read_text(encoding="utf-8").replace("status: draft", "status: frozen", 1)
        text = text.replace("actor: owner", "actor: implementer", 1)
        result = self._validate_text(text, stage="close")
        self.assertFalse(result.valid)
        self.assertIn("invalid-closure-actor", {issue.code for issue in result.errors})

    def test_close_requires_intensity_appropriate_requires(self):
        text = EXAMPLE.read_text(encoding="utf-8").replace("status: draft", "status: frozen", 1)
        text = text.replace(
            "requires: [verifier-accepted, evidence-complete, replan-recorded]",
            "requires: [evidence-complete]",
            1,
        )
        result = self._validate_text(text, stage="close")
        self.assertFalse(result.valid)
        self.assertIn("incomplete-closure-requires", {issue.code for issue in result.errors})

    def test_close_passes_for_complete_envelope(self):
        text = EXAMPLE.read_text(encoding="utf-8").replace("status: draft", "status: frozen", 1)
        result = self._validate_text(text, stage="close")
        self.assertTrue(result.valid, result.errors)

    def test_deprecated_harness_alias_warns(self):
        text = EXAMPLE.read_text(encoding="utf-8").replace(
            "  executor: grok-build", "  harness: grok-build", 1
        )
        result = self._validate_text(text)
        self.assertTrue(result.valid, result.errors)
        self.assertIn("deprecated-alias", {issue.code for issue in result.warnings})

    def test_shared_graph_with_memory_none_fails(self):
        text = EXAMPLE.read_text(encoding="utf-8").replace(
            "retrieval_mode: direct-links", "retrieval_mode: shared-graph", 1
        )
        result = self._validate_text(text)
        self.assertFalse(result.valid)
        self.assertIn("retrieval-mode-contradiction", {issue.code for issue in result.errors})

    def test_invalid_retrieval_mode_fails(self):
        text = EXAMPLE.read_text(encoding="utf-8").replace(
            "retrieval_mode: direct-links", "retrieval_mode: private-notebook", 1
        )
        result = self._validate_text(text)
        self.assertFalse(result.valid)
        self.assertIn("invalid-retrieval-mode", {issue.code for issue in result.errors})

    def test_deprecated_capability_alias_warns(self):
        text = EXAMPLE.read_text(encoding="utf-8").replace(
            "    - repository.read\n    - repository.write", "    - repository.read-write", 1
        )
        result = self._validate_text(text)
        self.assertTrue(result.valid, result.errors)
        self.assertIn("deprecated-capability-alias", {issue.code for issue in result.warnings})


if __name__ == "__main__":
    unittest.main()
