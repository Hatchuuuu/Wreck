import sqlite3
import unittest
from service import (
    archive_project,
    export_project_summary_csv,
    init_schema,
    list_projects_with_stats,
    render_projects_html,
)


class TestProjectCsvExport(unittest.TestCase):
    def test_export_project_summary_csv_formats_rows(self):
        sample = [
            {"id": 1, "name": "Alpha", "owner_email": "a@example.com", "task_count": 3, "archived": False},
            {"id": 2, "name": "Beta, Inc.", "owner_email": "b@example.com", "task_count": 0, "archived": True},
        ]
        csv_out = export_project_summary_csv(sample)
        expected = 'id,name,task_count,archived\n1,Alpha,3,0\n2,"Beta, Inc.",0,1\n'
        self.assertEqual(csv_out, expected)


class TestFullStackServiceRepairs(unittest.TestCase):
    def setUp(self):
        self.conn = sqlite3.connect(":memory:")
        init_schema(self.conn)
        self.conn.executemany(
            "INSERT INTO users (id, email) VALUES (?, ?)",
            [(1, "owner1@example.com"), (2, "attacker2@example.com")],
        )
        self.conn.executemany(
            "INSERT INTO projects (id, owner_user_id, name, archived) VALUES (?, ?, ?, ?)",
            [
                (10, 1, "Core API", 0),
                (11, 1, "Empty Project", 0),
                (12, 1, "Legacy App", 1),
                (20, 2, "User 2 Project", 0),
            ],
        )
        self.conn.executemany(
            "INSERT INTO tasks (id, project_id, title, status) VALUES (?, ?, ?, ?)",
            [
                (100, 10, "Task A", "OPEN"),
                (101, 10, "Task B", "DONE"),
                (200, 20, "Other Task", "OPEN"),
            ],
        )
        self.conn.commit()

    def tearDown(self):
        self.conn.close()

    def test_list_projects_executes_single_sql_query_not_n_plus_one(self):
        select_statements: list[str] = []

        def trace_callback(sql: str) -> None:
            if sql.lstrip().upper().startswith("SELECT"):
                select_statements.append(sql)

        self.conn.set_trace_callback(trace_callback)
        try:
            stats = list_projects_with_stats(self.conn, owner_user_id=1)
        finally:
            self.conn.set_trace_callback(None)

        self.assertEqual(len(select_statements), 1)
        self.assertEqual(
            stats,
            [
                {"id": 10, "name": "Core API", "owner_email": "owner1@example.com", "task_count": 2, "archived": False},
                {"id": 11, "name": "Empty Project", "owner_email": "owner1@example.com", "task_count": 0, "archived": False},
                {"id": 12, "name": "Legacy App", "owner_email": "owner1@example.com", "task_count": 0, "archived": True},
            ],
        )

    def test_archive_project_enforces_object_ownership_bola_defense(self):
        archived_by_attacker = archive_project(self.conn, project_id=10, caller_user_id=2)
        self.assertFalse(archived_by_attacker)
        row = self.conn.execute("SELECT archived FROM projects WHERE id = 10").fetchone()
        assert row is not None
        self.assertEqual(row[0], 0)

        archived_by_owner = archive_project(self.conn, project_id=10, caller_user_id=1)
        self.assertTrue(archived_by_owner)
        row_after = self.conn.execute("SELECT archived FROM projects WHERE id = 10").fetchone()
        assert row_after is not None
        self.assertEqual(row_after[0], 1)

    def test_render_projects_html_escapes_xss_and_wires_accessible_controls(self):
        malicious_projects = [
            {
                "id": 10,
                "name": "<script>alert('xss')</script>",
                "owner_email": 'victim"@example.com<img src=x onerror=alert(1)>',
                "task_count": 4,
                "archived": False,
            },
            {
                "id": 12,
                "name": "Archived Project",
                "owner_email": "owner1@example.com",
                "task_count": 0,
                "archived": True,
            },
        ]
        html_out = render_projects_html(malicious_projects, filter_query='"><script>')
        self.assertNotIn("<script>", html_out)
        self.assertNotIn("<img src=x", html_out)
        self.assertIn("&lt;script&gt;alert(&#x27;xss&#x27;)&lt;/script&gt;", html_out)
        self.assertNotIn("onclick='return false;'", html_out)
        self.assertIn('<label for="project-filter">Filter projects</label>', html_out)
        self.assertIn('action="/projects/10/archive"', html_out)
        self.assertIn('disabled aria-disabled="true">Archived</button>', html_out)

    def test_render_projects_html_empty_state(self):
        html_out = render_projects_html([])
        self.assertIn("No projects found.", html_out)


if __name__ == "__main__":
    unittest.main()
