from __future__ import annotations

import importlib.util
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "scripts" / "validate_prd.py"
TEMPLATE = ROOT / "PRD-TEMPLATE.md"
TICKET_TEMPLATE = ROOT / "LINEAR-TICKET-TEMPLATE.md"


def load_validator():
    spec = importlib.util.spec_from_file_location("validate_prd", SCRIPT)
    assert spec and spec.loader
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


validator = load_validator()


class ValidatePrdTests(unittest.TestCase):
    def test_canonical_template_passes_structural_validation(self):
        result = validator.validate(TEMPLATE)
        self.assertTrue(result.valid, result.errors)

    def test_missing_section_fails(self):
        text = TEMPLATE.read_text(encoding="utf-8").replace(
            "## §14 — Out of Scope", "## Out of Scope", 1
        )
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "missing-section.md"
            path.write_text(text, encoding="utf-8")
            result = validator.validate(path)

        self.assertFalse(result.valid)
        self.assertIn("missing-section", {issue.code for issue in result.errors})

    def test_missing_diagram_render_fails(self):
        text = TEMPLATE.read_text(encoding="utf-8").replace("```mermaid", "```text", 1)
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "missing-render.md"
            path.write_text(text, encoding="utf-8")
            result = validator.validate(path)

        self.assertFalse(result.valid)
        self.assertIn("missing-diagram-render", {issue.code for issue in result.errors})

    def test_duplicate_section_fails(self):
        text = TEMPLATE.read_text(encoding="utf-8") + "\n## §14 — Duplicate (`14-out-of-scope`)\n"
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "duplicate-section.md"
            path.write_text(text, encoding="utf-8")
            result = validator.validate(path)

        self.assertFalse(result.valid)
        self.assertIn("duplicate-section", {issue.code for issue in result.errors})

    def test_strict_mode_rejects_unresolved_placeholders(self):
        result = validator.validate(TEMPLATE, strict=True)
        self.assertFalse(result.valid)
        self.assertIn("unresolved-placeholder", {issue.code for issue in result.errors})

    def test_cli_json_is_machine_readable(self):
        completed = subprocess.run(
            [sys.executable, str(SCRIPT), "--json", str(TEMPLATE)],
            cwd=ROOT,
            check=False,
            capture_output=True,
            text=True,
        )
        payload = json.loads(completed.stdout)
        self.assertEqual(0, completed.returncode, completed.stderr)
        self.assertTrue(payload[0]["valid"])

    def test_linear_ticket_template_retains_sdd_tdd_contract(self):
        text = TICKET_TEMPLATE.read_text(encoding="utf-8")
        required_headings = (
            "## 1. Focused outcome",
            "## 3. Verified current-state evidence",
            "## 5. SDD contract — specification-driven development",
            "## 6. TDD contract — test-driven development",
            "### 6.2 Red → green → refactor sequence",
            "### 6.4 Exact verification commands",
            "## 8. Acceptance scenarios",
            "## 9. Dependencies and parallel safety",
            "## 11. Definition of done",
            "## 12. Required completion report",
            "## 13. Execution assignment",
            "## 14. Results-proven analysis",
        )
        for heading in required_headings:
            with self.subTest(heading=heading):
                self.assertIn(heading, text)


if __name__ == "__main__":
    unittest.main()
