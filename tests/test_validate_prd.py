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


class ProductBriefTests(unittest.TestCase):
    def _validate_text(self, text: str, strict: bool = False):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "prd.md"
            path.write_text(text, encoding="utf-8")
            return validator.validate(path, strict=strict)

    def test_template_pins_product_brief(self):
        result = validator.validate(TEMPLATE)
        self.assertTrue(result.valid, result.errors)
        self.assertNotIn("missing-product-brief", {issue.code for issue in result.warnings})

    def test_missing_product_brief_warns_in_default_mode(self):
        text = TEMPLATE.read_text(encoding="utf-8").replace("  product_brief:", "  product_brief_removed:", 1)
        result = self._validate_text(text)
        self.assertTrue(result.valid, result.errors)
        self.assertIn("missing-product-brief", {issue.code for issue in result.warnings})

    def test_strict_mode_refuses_non_go_brief(self):
        text = TEMPLATE.read_text(encoding="utf-8").replace(
            "    go_no_go: go | no-go | deferred", "    go_no_go: no-go", 1
        )
        result = self._validate_text(text, strict=True)
        self.assertFalse(result.valid)
        self.assertIn("product-brief-not-go", {issue.code for issue in result.errors})

    def test_strict_mode_refuses_mutable_brief_revision(self):
        result = self._validate_text(TEMPLATE.read_text(encoding="utf-8"), strict=True)
        self.assertFalse(result.valid)
        codes = {issue.code for issue in result.errors}
        self.assertIn("mutable-product-brief", codes)  # placeholder revision/hash in the template
        self.assertIn("product-brief-not-go", codes)   # placeholder decision is not `go`

    def test_strict_mode_flags_contradictory_status(self):
        text = TEMPLATE.read_text(encoding="utf-8")
        text = text.replace('    revision: "<semver or date>"', '    revision: "1.0"', 1)
        text = text.replace('    content_hash: "<git blob / sha256 / immutable doc revision>"', '    content_hash: "abc123"', 1)
        text = text.replace("    status: draft | review | go | no-go", "    status: draft", 1)
        text = text.replace("    go_no_go: go | no-go | deferred", "    go_no_go: go", 1)
        result = self._validate_text(text, strict=True)
        self.assertIn("contradictory-product-brief", {issue.code for issue in result.errors})


if __name__ == "__main__":
    unittest.main()
