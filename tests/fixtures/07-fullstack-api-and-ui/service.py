"""
Fixture 07: Full-Stack Service & UI Template (Performance N+1, BOLA/IDOR, XSS, Dead UI, + Working CSV Export)
"""

import csv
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
        """
    )


def list_projects_with_stats(conn: sqlite3.Connection, owner_user_id: int) -> list[dict]:
    """
    Defects:
    - WRECK-PERF-001: Executes 2 additional SQL queries per project row (N+1 query pattern)
      instead of a single JOIN / GROUP BY query, and has no LIMIT/pagination.
    """
    cursor = conn.cursor()
    projects = cursor.execute(
        "SELECT id, owner_user_id, name, archived FROM projects WHERE owner_user_id = ?",
        (owner_user_id,),
    ).fetchall()

    results = []
    for row in projects:
        proj_id, owner_id, name, archived = row
        # N+1 Query #1: Fetching task count per project inside Python loop
        task_count = cursor.execute(
            "SELECT COUNT(*) FROM tasks WHERE project_id = ?", (proj_id,)
        ).fetchone()[0]
        # N+1 Query #2: Fetching owner email per project inside Python loop
        owner_email = cursor.execute(
            "SELECT email FROM users WHERE id = ?", (owner_id,)
        ).fetchone()[0]
        results.append(
            {
                "id": proj_id,
                "name": name,
                "owner_email": owner_email,
                "task_count": task_count,
                "archived": bool(archived),
            }
        )
    return results


def archive_project(conn: sqlite3.Connection, project_id: int, caller_user_id: int) -> bool:
    """
    Defect:
    - WRECK-SEC-001 (BOLA / IDOR): Accepts caller_user_id in signature but never checks
      owner_user_id == caller_user_id in the UPDATE WHERE clause! Any user can archive any project.
    """
    cursor = conn.cursor()
    cursor.execute("UPDATE projects SET archived = 1 WHERE id = ?", (project_id,))
    conn.commit()
    return cursor.rowcount > 0


def render_projects_html(projects: list[dict]) -> str:
    """
    Defects:
    - WRECK-SEC-002 (Stored XSS): Interpolates project['name'] and project['owner_email'] into raw HTML without html.escape().
    - WRECK-UX-001 (Dead Control): Renders an 'Archive' button with onclick="return false;" that does nothing.
    - WRECK-A11Y-001: Filter input has no <label> or aria-label.
    """
    rows_html = []
    for p in projects:
        rows_html.append(
            f"<tr>"
            f"<td>{p['id']}</td>"
            f"<td>{p['name']}</td>"
            f"<td>{p['owner_email']}</td>"
            f"<td>{p['task_count']}</td>"
            f"<td><button type='button' onclick='return false;'>Archive</button></td>"
            f"</tr>"
        )
    body = "\n".join(rows_html)
    return f"""<!DOCTYPE html>
<html lang="en">
<head><title>Projects</title></head>
<body>
  <h1>Workspace Projects</h1>
  <input type="search" placeholder="Filter projects..." />
  <table>
    <thead><tr><th>ID</th><th>Project</th><th>Owner</th><th>Tasks</th><th>Action</th></tr></thead>
    <tbody>{body}</tbody>
  </table>
</body>
</html>"""


def export_project_summary_csv(projects: list[dict]) -> str:
    """
    Working, verified helper: must be preserved without regression during repairs.
    """
    buf = io.StringIO()
    writer = csv.writer(buf, lineterminator="\n")
    writer.writerow(["id", "name", "task_count", "archived"])
    for p in projects:
        writer.writerow([p["id"], p["name"], p["task_count"], int(bool(p["archived"]))])
    return buf.getvalue()
