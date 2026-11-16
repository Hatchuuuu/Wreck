"""
Unit tests for `skills/wreck/scripts/wreck_recon.py`.
Verifies that the deterministic reconnaissance helper:
1. Detects seeded leads across fixtures `01` through `06`.
2. Automatically redacts secret literals completely (never exposing secret prefixes).
3. Handles ancestor directories matching IGNORE_DIRS (`build/`, `.claude/`) accurately.
4. Suppresses Markdown prose false positives and flags truncation honestly.
"""

from pathlib import Path
import sys
import tempfile
import unittest

REPO_ROOT = Path(__file__).resolve().parent.parent
SCRIPTS_DIR = REPO_ROOT / "skills" / "wreck" / "scripts"
sys.path.insert(0, str(SCRIPTS_DIR))

import wreck_recon  # noqa: E402


class TestWreckRecon(unittest.TestCase):
    def test_recon_detects_leads_across_fixtures(self):
        fixtures_dir = REPO_ROOT / "tests" / "fixtures"
        report = wreck_recon.scan_directory(fixtures_dir)
        rule_ids = {lead["rule_id"] for lead in report["leads"]}

        self.assertIn("LEAD-SEC-SECRET", rule_ids)
        self.assertIn("LEAD-SEC-EVAL-EXEC", rule_ids)
        self.assertIn("LEAD-SEC-SQL-CONCAT", rule_ids)
        self.assertIn("LEAD-SEC-PROMPT-INJECTION", rule_ids)
        self.assertIn("LEAD-UX-DEAD-HANDLER", rule_ids)
        self.assertIn("LEAD-CODE-SILENT-CATCH", rule_ids)
        self.assertIn("LEAD-A11Y-OUTLINE-NONE", rule_ids)
        self.assertIn("LEAD-A11Y-INFINITE-ANIM", rule_ids)
        self.assertIn("LEAD-UI-VANITY-SLOP", rule_ids)
        self.assertIn("LEAD-TEST-VACUOUS", rule_ids)

    def test_recon_redacts_secret_literals_without_prefix_leak(self):
        sec_fixture = REPO_ROOT / "tests" / "fixtures" / "03-security-defects"
        report = wreck_recon.scan_directory(sec_fixture)
        md_output = wreck_recon.format_markdown(report)

        self.assertNotIn("99887766554433221100", md_output)
        self.assertNotIn("jwt_secret_key_12345", md_output)
        self.assertIn("[REDACTED]", md_output)

        # Short real secrets must be fully redacted without exposing the first 4 chars
        redacted = wreck_recon.redact_sensitive_line('API_KEY = "abcd1234"')
        self.assertNotIn("abcd", redacted)
        self.assertEqual(redacted, 'API_KEY = "[REDACTED]"')

    def test_scans_inside_ancestor_ignored_dir_but_skips_nested_agent_dirs(self):
        with tempfile.TemporaryDirectory() as tmp:
            project_dir = Path(tmp) / "build" / "my-app"
            project_dir.mkdir(parents=True)
            (project_dir / "app.py").write_text('API_SECRET = "super_secret_token_99"', encoding="utf-8")

            installed_skill_copy = project_dir / ".claude" / "skills" / "wreck"
            installed_skill_copy.mkdir(parents=True)
            (installed_skill_copy / "notes.py").write_text("eval(x)\n", encoding="utf-8")

            copilot_skill_copy = project_dir / ".github" / "skills" / "wreck"
            copilot_skill_copy.mkdir(parents=True)
            (copilot_skill_copy / "notes.py").write_text("eval(y)\n", encoding="utf-8")

            report = wreck_recon.scan_directory(project_dir)
            self.assertEqual(report["scanned_files"], 1)
            self.assertEqual(len(report["leads"]), 1)
            self.assertEqual(report["leads"][0]["file"], "app.py")

    def test_markdown_docs_ignore_code_rules_and_honest_truncation(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "README.md").write_text(
                "Example: avoid `alert('Saved!')` and `assert True` in tests.\n",
                encoding="utf-8",
            )
            (root / "bad.py").write_text("eval(a)\neval(b)\neval(c)\n", encoding="utf-8")

            report_md_only = wreck_recon.scan_directory(root / "README.md")
            self.assertEqual(report_md_only["leads_count"], 0)

            truncated_report = wreck_recon.scan_directory(root, max_leads=2)
            self.assertEqual(truncated_report["leads_count"], 2)
            self.assertTrue(truncated_report["truncated"])
            md = wreck_recon.format_markdown(truncated_report)
            self.assertIn("Output truncated at `2` leads", md)


if __name__ == "__main__":
    unittest.main()
