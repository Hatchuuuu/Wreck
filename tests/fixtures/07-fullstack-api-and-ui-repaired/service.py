"""
Fixture 07 (WRECK Repaired): Full-Stack Service & UI Template
Preserves `init_schema` and `export_project_summary_csv` while fixing:
- WRECK-PERF-001: Single JOIN / GROUP BY query with pagination instead of 2N+1 queries
- WRECK-SEC-001: Stored XSS HTML escaping via `html.escape` in `render_projects_html`
- WRECK-SEC-002: Object-ownership check (`AND owner_user_id = ?`) in `archive_project`
- WRECK-UX-001 & WRECK-A11Y-001: Accessible labeled search form, wired POST archive form, disabled archived state, and empty state
"""

import csv
import html
import io
import sqlite3


def init_schema(conn: sqlite3.Connection) -> None:
    conn.executescript(
        """
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY,
            email TEXT NOT NULL
        );
        CREATE TABLE IF NOT EXISTS projects (
            id INTEGER PRIMARY KEY,
            owner_user_id INTEGER NOT NULL,
            name TEXT NOT NULL,
            archived INTEGER NOT NULL DEFAULT 0
        );
        CREATE TABLE IF NOT EXISTS tasks (
            id INTEGER PRIMARY KEY,
            project_id INTEGER NOT NULL,
            title TEXT NOT NULL,
            status TEXT NOT NULL
        );
        CREATE INDEX IF NOT EXISTS idx_projects_owner_user_id ON projects(owner_user_id);
        CREATE INDEX IF NOT EXISTS idx_tasks_project_id ON tasks(project_id);
        """
    )


def list_projects_with_stats(
    conn: sqlite3.Connection,
    owner_user_id: int,
    limit: int = 100,
    offset: int = 0,
) -> list[dict]:
    if limit <= 0 or offset < 0:
        raise ValueError("limit must be positive and offset must be non-negative")

    cursor = conn.cursor()
    rows = cursor.execute(
        """
        SELECT
            p.id,
            p.name,
            u.email AS owner_email,
            COUNT(t.id) AS task_count,
            p.archived
        FROM projects p
        INNER JOIN users u ON u.id = p.owner_user_id
        LEFT JOIN tasks t ON t.project_id = p.id
        WHERE p.owner_user_id = ?
        GROUP BY p.id, p.name, u.email, p.archived
        ORDER BY p.id ASC
        LIMIT ? OFFSET ?
        """,
        (owner_user_id, limit, offset),
    ).fetchall()

    return [
        {
            "id": row[0],
            "name": row[1],
            "owner_email": row[2],
            "task_count": row[3],
            "archived": bool(row[4]),
        }
        for row in rows
    ]


def archive_project(conn: sqlite3.Connection, project_id: int, caller_user_id: int) -> bool:
    cursor = conn.cursor()
    cursor.execute(
        "UPDATE projects SET archived = 1 WHERE id = ? AND owner_user_id = ?",
        (project_id, caller_user_id),
    )
    conn.commit()
    return cursor.rowcount > 0


def render_projects_html(projects: list[dict], filter_query: str = "") -> str:
    escaped_query = html.escape(filter_query, quote=True)
    if not projects:
        body = '<tr><td colspan="5">No projects found.</td></tr>'
    else:
        rows_html = []
        for p in projects:
            proj_id = int(p["id"])
            safe_name = html.escape(str(p["name"]), quote=True)
            safe_email = html.escape(str(p["owner_email"]), quote=True)
            task_count = int(p["task_count"])
            if p.get("archived"):
                action_html = '<button type="button" disabled aria-disabled="true">Archived</button>'
            else:
                action_html = (
                    f'<form method="post" action="/projects/{proj_id}/archive">'
                    f'<button type="submit">Archive {safe_name}</button>'
                    f"</form>"
                )
            rows_html.append(
                f"<tr>"
                f"<td>{proj_id}</td>"
                f"<td>{safe_name}</td>"
                f"<td>{safe_email}</td>"
                f"<td>{task_count}</td>"
                f"<td>{action_html}</td>"
                f"</tr>"
            )
        body = "\n".join(rows_html)

    return f"""<!DOCTYPE html>
<html lang="en">
<head><title>Projects</title></head>
<body>
  <h1>Workspace Projects</h1>
  <form method="get" action="/projects" role="search">
    <label for="project-filter">Filter projects</label>
    <input id="project-filter" name="q" type="search" value="{escaped_query}" placeholder="Filter projects..." />
    <button type="submit">Apply Filter</button>
  </form>
  <table>
    <thead><tr><th scope="col">ID</th><th scope="col">Project</th><th scope="col">Owner</th><th scope="col">Tasks</th><th scope="col">Action</th></tr></thead>
    <tbody>{body}</tbody>
  </table>
</body>
</html>"""


def export_project_summary_csv(projects: list[dict]) -> str:
    """Working, verified helper: preserved without regression during repairs."""
    buf = io.StringIO()
    writer = csv.writer(buf, lineterminator="\n")
    writer.writerow(["id", "name", "task_count", "archived"])
    for p in projects:
        writer.writerow([p["id"], p["name"], p["task_count"], int(bool(p["archived"]))])
    return buf.getvalue()
