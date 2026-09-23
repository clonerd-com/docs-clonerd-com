"""Dependency-free source and compiler checks shared by hosted and local CI.

This checks the standalone documentation project, not the application backend.
Published HTML drift and browser behavior are separate checks; the HTML test
here verifies compiler output coverage and deterministic rendering only.
"""
from __future__ import annotations

import json
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "docs"))

from compiler.autogrammar import validate_view_logic_dsl
from compiler.code2dsl import extract_view_logic_dsl
from compiler.dsl2md import compile_dsl_to_markdown
from compiler.i18n import SUPPORTED_LOCALES
from compiler.md2html import compile_dsl_to_html


class DocumentationChecks(unittest.TestCase):
    def test_python_sources_parse(self):
        for source in sorted((ROOT / "docs").rglob("*.py")):
            with self.subTest(source=source.relative_to(ROOT)):
                compile(source.read_bytes(), str(source), "exec")

    def test_catalog_and_committed_markdown_are_current(self):
        result = subprocess.run(
            [sys.executable, "-B", "docs/generate_view_docs.py", "--check"],
            cwd=ROOT, capture_output=True, text=True, timeout=60,
        )
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_extracted_catalog_is_valid(self):
        doc = extract_view_logic_dsl(ROOT)
        self.assertTrue(doc.views)
        self.assertEqual(validate_view_logic_dsl(doc), [])
        stored = json.loads((ROOT / "docs/dsl/view-logic.dsl.json").read_text())
        self.assertEqual(stored, doc.to_dict())

    def test_localized_markdown_covers_every_view(self):
        doc = extract_view_logic_dsl(ROOT)
        for locale in SUPPORTED_LOCALES:
            with self.subTest(locale=locale):
                outputs = compile_dsl_to_markdown(doc, locale=locale)
                self.assertEqual(len(outputs), len(doc.views) + 1)
                for view_id in doc.views:
                    self.assertTrue(any(
                        path.endswith(f"views/{view_id}.md") and content.strip()
                        for path, content in outputs.items()
                    ), view_id)

    def test_html_compilation_is_complete_and_deterministic(self):
        doc = extract_view_logic_dsl(ROOT)
        outputs = compile_dsl_to_html(doc)
        self.assertEqual(set(outputs), {
            "views/index.html", *(f"views/{view_id}/index.html" for view_id in doc.views)
        })
        self.assertEqual(outputs, compile_dsl_to_html(doc))
        for path, content in outputs.items():
            with self.subTest(path=path):
                self.assertIn("<!DOCTYPE html>", content)
                self.assertIn("</html>", content)
                self.assertTrue((ROOT / "public" / path).is_file())


if __name__ == "__main__":
    unittest.main(verbosity=2)
