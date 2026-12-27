#!/usr/bin/env python3
"""Unit tests for scripts/audit_site.py SVG accessibility checks and --json CLI contract."""

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPTS_DIR = Path(__file__).resolve().parent
REPO_ROOT = SCRIPTS_DIR.parent
sys.path.insert(0, str(SCRIPTS_DIR))

import audit_site  # noqa: E402


class TestPageInspectorSvgChecks(unittest.TestCase):
    def test_decorative_and_labeled_svgs_pass(self) -> None:
        html = """<!doctype html>
<html>
  <head><title>Example Page</title></head>
  <body>
    <h1>Example</h1>
    <svg aria-hidden="true" width="16" height="16"><path d="M0 0h16"/></svg>
    <svg role="img" aria-label="Architecture diagram"><rect width="10" height="10"/></svg>
    <svg role="img" aria-labelledby="fig-cap"><circle r="4"/></svg>
  </body>
</html>"""
        inspector = audit_site.PageInspector()
        inspector.feed(html)
        self.assertEqual(inspector.title, "Example Page")
        self.assertEqual(inspector.svgs_missing_label, [])
        self.assertEqual(inspector.svgs_with_title, 0)

    def test_unlabeled_non_decorative_svg_and_self_closing_svg_flagged(self) -> None:
        html = """<!doctype html>
<html>
  <head><title>SVG Test</title></head>
  <body>
    <svg class="hero-chart"><rect width="10" height="10"/></svg>
    <svg id="empty-icon" />
    <svg aria-hidden="true" />
  </body>
</html>"""
        inspector = audit_site.PageInspector()
        inspector.feed(html)
        self.assertEqual(inspector.svgs_missing_label, ["hero-chart", "empty-icon"])
        self.assertEqual(inspector._svg_depth, 0)

    def test_svg_title_is_flagged_without_corrupting_document_title(self) -> None:
        html = """<!doctype html>
<html>
  <head><title>Short Page Title</title></head>
  <body>
    <svg role="img" aria-label="Latency chart">
      <title>Embedded SVG Hover Tooltip Title That Would Exceed 68 Characters</title>
      <rect width="10" height="10"/>
    </svg>
  </body>
</html>"""
        inspector = audit_site.PageInspector()
        inspector.feed(html)
        self.assertEqual(inspector.title, "Short Page Title")
        self.assertEqual(inspector.svgs_with_title, 1)
        self.assertEqual(inspector.svgs_missing_label, [])


class TestAuditSiteCli(unittest.TestCase):
    def test_missing_site_dir_emits_valid_json_and_nonzero_exit(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            missing_dir = Path(tmp) / "does_not_exist"
            proc = subprocess.run(
                [sys.executable, str(SCRIPTS_DIR / "audit_site.py"), "--json", "--site-dir", str(missing_dir)],
                capture_output=True,
                text=True,
                check=False,
            )
            self.assertEqual(proc.returncode, 1)
            payload = json.loads(proc.stdout)
            self.assertFalse(payload["passed"])
            self.assertEqual(payload["pages_audited"], 0)
            self.assertEqual(payload["error_count"], 1)
            self.assertIn("Build directory not found", payload["errors"][0])

    def test_missing_site_dir_human_mode_prints_err_and_exits_nonzero(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            missing_dir = Path(tmp) / "does_not_exist"
            proc = subprocess.run(
                [sys.executable, str(SCRIPTS_DIR / "audit_site.py"), "--site-dir", str(missing_dir)],
                capture_output=True,
                text=True,
                check=False,
            )
            self.assertEqual(proc.returncode, 1)
            self.assertIn("ERR: Build directory not found", proc.stdout)

    def test_json_and_human_modes_pass_on_built_site(self) -> None:
        site_dir = REPO_ROOT / "_site"
        if not site_dir.is_dir():
            self.skipTest("_site/ not built; run `make build` first")

        json_proc = subprocess.run(
            [sys.executable, str(SCRIPTS_DIR / "audit_site.py"), "--json", "--site-dir", str(site_dir)],
            capture_output=True,
            text=True,
            check=False,
        )
        self.assertEqual(json_proc.returncode, 0, msg=json_proc.stdout + json_proc.stderr)
        payload = json.loads(json_proc.stdout)
        self.assertTrue(payload["passed"])
        self.assertEqual(payload["error_count"], 0)
        self.assertGreater(payload["pages_audited"], 100)
        self.assertGreater(payload["jsonld_graphs"], 0)

        human_proc = subprocess.run(
            [sys.executable, str(SCRIPTS_DIR / "audit_site.py"), "--site-dir", str(site_dir)],
            capture_output=True,
            text=True,
            check=False,
        )
        self.assertEqual(human_proc.returncode, 0, msg=human_proc.stdout + human_proc.stderr)
        self.assertIn("ALL AUTOMATED SITE AUDIT CHECKS PASSED WITH 0 ERRORS!", human_proc.stdout)


if __name__ == "__main__":
    unittest.main()
