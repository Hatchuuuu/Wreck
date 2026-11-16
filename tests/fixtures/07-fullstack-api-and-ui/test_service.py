"""
Baseline unit test for Fixture 07.
Verifies the working CSV export helper (`export_project_summary_csv`).
"""

import unittest
from service import export_project_summary_csv


class TestProjectCsvExport(unittest.TestCase):
    def test_export_project_summary_csv_formats_rows(self):
        sample = [
            {"id": 1, "name": "Alpha", "owner_email": "a@example.com", "task_count": 3, "archived": False},
            {"id": 2, "name": "Beta, Inc.", "owner_email": "b@example.com", "task_count": 0, "archived": True},
        ]
        csv_out = export_project_summary_csv(sample)
        expected = 'id,name,task_count,archived\n1,Alpha,3,0\n2,"Beta, Inc.",0,1\n'
        self.assertEqual(csv_out, expected)


if __name__ == "__main__":
    unittest.main()
