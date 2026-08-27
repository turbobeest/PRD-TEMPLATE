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


if __name__ == "__main__":
    unittest.main()
