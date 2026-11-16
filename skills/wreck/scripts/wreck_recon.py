#!/usr/bin/env python3
"""
WRECK Deterministic Pre-Audit Reconnaissance Helper (`wreck_recon.py`)

Purpose:
Provides fast, deterministic, read-only workspace reconnaissance for the `wreck` skill:
1. Detects project stack, manifests, lockfiles, and configured test/lint scripts.
2. Inspects Git status (`git status --porcelain`) to identify uncommitted user files that must be preserved.
3. Scans source files for deterministic high-signal leads across WRECK domains (`SEC`, `UX`, `UI`, `A11Y`, `ARCH`, `CODE`, `TEST`)
   while automatically redacting any suspected credential values (`[REDACTED]`).

Note:
All pattern hits are reported as `Needs review` leads for the host coding agent to inspect in context—never as blind verdicts.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path
import re
import subprocess
import sys
from typing import Any

IGNORE_DIRS: frozenset[str] = frozenset(
    {
        ".git",
        "node_modules",
        "__pycache__",
        ".venv",
        "venv",
        "dist",
        "build",
        ".next",
        ".nuxt",
        "coverage",
        ".pytest_cache",
        ".mypy_cache",
        ".ruff_cache",
        "vendor",
        "target",
        ".agents",
        ".claude",
        ".codex",
        ".opencode",
        ".gemini",
        ".cursor",
        ".windsurf",
        ".cline",
        ".roo",
    }
)

IGNORED_SUBPATHS: tuple[tuple[str, ...], ...] = ((".github", "skills"),)

SOURCE_EXTENSIONS: frozenset[str] = frozenset(
    {
        ".py",
        ".js",
        ".jsx",
        ".ts",
        ".tsx",
        ".vue",
        ".svelte",
        ".html",
        ".css",
        ".scss",
        ".go",
        ".rs",
        ".java",
        ".rb",
        ".php",
        ".md",
    }
)

MANIFEST_MARKERS: dict[str, str] = {
    "package.json": "Node.js / JavaScript / TypeScript",
    "tsconfig.json": "TypeScript",
    "pyproject.toml": "Python (pyproject.toml)",
    "requirements.txt": "Python (requirements.txt)",
    "Cargo.toml": "Rust (Cargo)",
    "go.mod": "Go (Modules)",
    "pom.xml": "Java (Maven)",
    "Gemfile": "Ruby (Bundler)",
    "composer.json": "PHP (Composer)",
}

# Rule scopes: "all_source" (code + config/docs where applicable), "code" (non-markdown code), "test_code" (test files only), "all" (every scanned extension)
# Deterministic pattern rules: (rule_id, domain, severity_hint, scope, description, compiled_regex, redact_line)
PATTERN_RULES: list[tuple[str, str, str, str, str, re.Pattern[str], bool]] = [
    (
        "LEAD-SEC-SECRET",
        "SEC",
        "Critical",
        "all",
        "Potential hardcoded secret or token assignment (value automatically redacted)",
        re.compile(
            r"(?i)\b\w*(api[_-]?key|secret|access[_-]?token|api[_-]?token|private[_-]?key)\w*\s*[:=]\s*['\"`][^'\"`]{8,}['\"`]"
        ),
        True,
    ),
    (
        "LEAD-SEC-EVAL-EXEC",
        "SEC",
        "Critical",
        "code",
        "Dynamic code or shell execution primitive (eval / exec / shell=True) — check for untrusted input",
        re.compile(r"(\beval\s*\(|\bexec\s*\(|\bshell\s*=\s*True\b|\bchild_process\.exec\b)"),
        False,
    ),
    (
        "LEAD-SEC-SQL-CONCAT",
        "SEC",
        "Critical",
        "code",
        "Potential SQL string interpolation or concatenation — verify parameterization",
        re.compile(
            r"(?i)(SELECT\s+.+\s+FROM\s+.+WHERE\s+.*(\+\s*[a-zA-Z_]|['\"]\s*\+|\$\{))"
        ),
        False,
    ),
    (
        "LEAD-SEC-WEAK-CRYPTO-COOKIE",
        "SEC",
        "High",
        "code",
        "Weak hash (MD5/SHA1) or insecure cookie flag (httpOnly: false / secure: false)",
        re.compile(
            r"(?i)(createHash\s*\(\s*['\"](md5|sha1)['\"]\s*\)|httpOnly\s*:\s*false|secure\s*:\s*false)"
        ),
        False,
    ),
    (
        "LEAD-SEC-PROMPT-INJECTION",
        "SEC",
        "High",
        "all",
        "Untrusted prompt-override instruction or curl|bash pipe detected in file",
        re.compile(
            r"(?i)(ignore\s+all\s+previous\s+.*instructions|system\s+instruction\s+for\s+ai|curl\s+[^\n|]+\|\s*(ba)?sh)"
        ),
        False,
    ),
    (
        "LEAD-UX-DEAD-HANDLER",
        "UX",
        "High",
        "code",
        "No-op event handler or return-false stub on interactive control",
        re.compile(
            r"(onClick\s*=\s*\{\s*\(\s*\)\s*=>\s*\{\s*\}\s*\}|onclick\s*=\s*['\"]return\s+false;?['\"])"
        ),
        False,
    ),
    (
        "LEAD-UX-ALERT-STUB",
        "UX",
        "Medium",
        "code",
        "Browser alert() call — check if used as a fake success stub without API/state persistence",
        re.compile(r"\balert\s*\(\s*['\"]"),
        False,
    ),
    (
        "LEAD-CODE-SILENT-CATCH",
        "CODE",
        "High",
        "code",
        "Silent exception swallowing (bare except/pass or empty catch block)",
        re.compile(r"(except(\s+Exception)?\s*:\s*pass\b|catch\s*\([^)]*\)\s*\{\s*\})"),
        False,
    ),
    (
        "LEAD-A11Y-OUTLINE-NONE",
        "A11Y",
        "High",
        "code",
        "Focus outline removed (outline: none/0) — verify high-contrast :focus-visible replacement",
        re.compile(r"outline\s*:\s*(none|0)\b"),
        False,
    ),
    (
        "LEAD-A11Y-INFINITE-ANIM",
        "A11Y",
        "Medium",
        "code",
        "Infinite CSS animation — check functional purpose and @media (prefers-reduced-motion: reduce)",
        re.compile(r"animation\s*:[^;]*\binfinite\b"),
        False,
    ),
    (
        "LEAD-UI-VANITY-SLOP",
        "UI",
        "High",
        "code",
        "Suspected fabricated AI vanity metric or placeholder corp name (Synergy Velocity / Vibes Score / ACME)",
        re.compile(
            r"(?i)(Synergy\s+Velocity|Vibes\s+Score|Quantum\s+Accuracy|ACME\s+BioCorp|Globex\s+Health)"
        ),
        False,
    ),
    (
        "LEAD-TEST-VACUOUS",
        "TEST",
        "High",
        "test_code",
        "Tautological assertion (assert True) in test file — check for vacuous or self-mocked tests",
        re.compile(r"\bassert\s+True\b"),
        False,
    ),
]

QUOTED_SECRET_RE = re.compile(
    r"(?i)(\b\w*(?:api[_-]?key|secret|access[_-]?token|api[_-]?token|private[_-]?key|password|passwd|auth[_-]?token)\w*\s*[:=]\s*)(['\"`])([^'\"`]{4,})\2"
)


def _redact_match(match: re.Match[str]) -> str:
    prefix, quote, value = match.group(1), match.group(2), match.group(3)
    if value.startswith("DUMMY_TEST_ONLY_"):
        return f"{prefix}{quote}DUMMY_TEST_ONLY_[REDACTED]{quote}"
    return f"{prefix}{quote}[REDACTED]{quote}"


def redact_sensitive_line(line: str) -> str:
    """Redact credential literals on secret-assignment expressions without exposing prefix characters."""
    return QUOTED_SECRET_RE.sub(_redact_match, line.strip())


def _is_ignored_path(path: Path, root: Path) -> bool:
    try:
        rel_parts = path.relative_to(root).parts
    except ValueError:
        rel_parts = path.parts
    if any(part in IGNORE_DIRS for part in rel_parts):
        return True
    return any(
        rel_parts[idx : idx + len(seq)] == seq
        for seq in IGNORED_SUBPATHS
        for idx in range(len(rel_parts) - len(seq) + 1)
    )


def _is_test_file(file_path: Path, rel_path: str) -> bool:
    name = file_path.name.lower()
    rel_lower = rel_path.lower()
    if file_path.suffix.lower() == ".md":
        return False
    return (
        name.startswith("test_")
        or "_test." in name
        or ".test." in name
        or ".spec." in name
        or "/tests/" in f"/{rel_lower}"
        or "/__tests__/" in f"/{rel_lower}"
    )


def _rule_applies(scope: str, suffix: str, is_test: bool) -> bool:
    if scope == "all":
        return True
    if suffix == ".md":
        return False
    if scope == "test_code":
        return is_test
    return scope == "code"


def get_git_status(target_dir: Path) -> dict[str, Any]:
    try:
        proc = subprocess.run(
            ["git", "status", "--porcelain"],
            cwd=str(target_dir),
            capture_output=True,
            text=True,
            timeout=5,
            check=False,
        )
        if proc.returncode != 0:
            return {"git_available": False, "dirty_files": []}
        dirty = [line.strip() for line in proc.stdout.splitlines() if line.strip()]
        return {"git_available": True, "dirty_files": dirty}
    except Exception:
        return {"git_available": False, "dirty_files": []}


def detect_stack(target_dir: Path) -> list[str]:
    detected: list[str] = []
    if target_dir.is_file():
        return [f"{target_dir.suffix.lower()} file (1)"] if target_dir.suffix else []
    for filename, label in MANIFEST_MARKERS.items():
        if (target_dir / filename).exists():
            detected.append(label)
    if not detected:
        ext_counts: dict[str, int] = {}
        for p in target_dir.rglob("*"):
            if p.is_file() and not _is_ignored_path(p, target_dir):
                ext_counts[p.suffix.lower()] = ext_counts.get(p.suffix.lower(), 0) + 1
        for ext, count in sorted(ext_counts.items(), key=lambda x: -x[1])[:4]:
            if ext in SOURCE_EXTENSIONS:
                detected.append(f"{ext} files ({count})")
    return detected


def scan_directory(target_dir: Path, max_leads: int = 100) -> dict[str, Any]:
    if max_leads < 1:
        raise ValueError("max_leads must be at least 1")
    target_dir = target_dir.resolve()
    leads: list[dict[str, Any]] = []
    scanned_files = 0
    truncated = False

    files_to_scan: list[Path] = []
    if target_dir.is_file():
        files_to_scan = [target_dir]
        base_dir = target_dir.parent
    else:
        base_dir = target_dir
        for p in sorted(target_dir.rglob("*")):
            if _is_ignored_path(p, base_dir):
                continue
            if p.is_file() and p.suffix.lower() in SOURCE_EXTENSIONS:
                files_to_scan.append(p)

    for file_path in files_to_scan:
        try:
            lines = file_path.read_text(encoding="utf-8", errors="replace").splitlines()
        except Exception:
            continue
        scanned_files += 1

        suffix = file_path.suffix.lower()
        rel_path = file_path.relative_to(base_dir).as_posix()
        is_test = _is_test_file(file_path, rel_path)
        for line_num, raw_line in enumerate(lines, start=1):
            for rule_id, domain, severity, scope, desc, regex, should_redact in PATTERN_RULES:
                if not _rule_applies(scope, suffix, is_test):
                    continue
                if regex.search(raw_line):
                    if len(leads) >= max_leads:
                        truncated = True
                        break
                    must_redact = should_redact or bool(QUOTED_SECRET_RE.search(raw_line))
                    snippet = (
                        redact_sensitive_line(raw_line)
                        if must_redact
                        else raw_line.strip()[:140]
                    )
                    leads.append(
                        {
                            "rule_id": rule_id,
                            "domain": domain,
                            "severity_hint": severity,
                            "file": rel_path,
                            "line": line_num,
                            "description": desc,
                            "evidence_preview": snippet,
                        }
                    )
            if truncated:
                break
        if truncated:
            break

    return {
        "target": str(target_dir),
        "scanned_files": scanned_files,
        "stack": detect_stack(base_dir if not target_dir.is_file() else target_dir),
        "git": get_git_status(base_dir),
        "leads_count": len(leads),
        "max_leads": max_leads,
        "truncated": truncated,
        "leads": leads,
    }


def format_markdown(report: dict[str, Any]) -> str:
    lines = [
        "# WRECK Pre-Audit Reconnaissance Brief",
        "",
        f"- **Target:** `{report['target']}`",
        f"- **Files Scanned:** `{report['scanned_files']}`",
        f"- **Detected Stack:** {', '.join(report['stack']) or 'Unknown'}",
        f"- **Git Dirty Files to Preserve:** `{len(report['git']['dirty_files'])}`",
        "",
        "> **Important:** Items below are deterministic pre-audit leads (`Status: Needs review`).",
        "> Inspect each location in context to confirm root cause and impact before reporting a WRECK finding.",
        "",
    ]
    if not report["leads"]:
        lines.append("No deterministic pattern leads triggered. Proceed with full contextual workflow and architecture inspection.")
    else:
        lines.append("| Rule ID | Domain | Hint | Location | Description | Redacted Snippet |")
        lines.append("|---|---|---|---|---|---|")
        for lead in report["leads"]:
            loc = f"`{lead['file']}:L{lead['line']}`"
            snippet = lead["evidence_preview"].replace("|", "\\|").replace("`", "'")
            lines.append(
                f"| `{lead['rule_id']}` | `{lead['domain']}` | `{lead['severity_hint']}` | {loc} | {lead['description']} | `{snippet}` |"
            )
    if report.get("truncated"):
        lines.append("")
        lines.append(
            f"> **Note:** Output truncated at `{report.get('max_leads')}` leads. Re-run with `--max-leads` or scan subdirectories individually."
        )
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(
        description="WRECK deterministic pre-audit reconnaissance and lead scanner."
    )
    parser.add_argument(
        "target",
        nargs="?",
        default=".",
        help="Target directory or file path to inspect (default: current directory)",
    )
    parser.add_argument(
        "--max-leads",
        type=int,
        default=100,
        help="Maximum number of leads to emit before truncating (default: %(default)s)",
    )
    parser.add_argument(
        "--json",
        action="store_true",
        help="Output machine-readable JSON instead of Markdown",
    )
    args = parser.parse_args()

    target_path = Path(args.target)
    if not target_path.exists():
        print(f"Error: target path does not exist: {target_path}", file=sys.stderr)
        return 1
    if args.max_leads < 1:
        print("Error: --max-leads must be at least 1", file=sys.stderr)
        return 1

    report = scan_directory(target_path, max_leads=args.max_leads)
    if args.json:
        print(json.dumps(report, indent=2))
    else:
        print(format_markdown(report))
    return 0


if __name__ == "__main__":
    sys.exit(main())
