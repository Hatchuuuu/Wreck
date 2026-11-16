"""
Unit tests for `skills/wreck/scripts/wreck_recon.py`.
Verifies that the deterministic reconnaissance helper:
1. Detects seeded leads across fixtures `01` through `06`.
2. Automatically redacts secret literals so raw secrets are never printed in recon output.
"""

from pathlib import Path
import sys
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

    def test_recon_redacts_secret_literals(self):
        sec_fixture = REPO_ROOT / "tests" / "fixtures" / "03-security-defects"
        report = wreck_recon.scan_directory(sec_fixture)
        md_output = wreck_recon.format_markdown(report)

        self.assertNotIn("99887766554433221100", md_output)
        self.assertNotIn("jwt_secret_key_12345", md_output)
        self.assertIn("[REDACTED]", md_output)


if __name__ == "__main__":
    unittest.main()
