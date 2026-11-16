#!/usr/bin/env python3
"""
Deterministic validator for the WRECK Agent Skill package and repository structure.
Checks:
1. Single-skill scope discipline (`skills/wreck/SKILL.md` only).
2. Agent Skills YAML frontmatter compliance (`name` regex `^[a-z0-9-]+$`, `description`, `license`).
3. Required files across `skills/wreck/`, `docs/`, `tests/`, and `.github/`.
4. Internal Markdown link resolution across `skills/wreck/`, `docs/`, and `README.md`.
5. Evaluation fixture integrity (`tests/expected-findings/expected-findings.json`) and secret-hygiene checks.
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
SKILL_DIR = REPO_ROOT / "skills" / "wreck"
SKILL_MD = SKILL_DIR / "SKILL.md"

REQUIRED_REFERENCES = [
    "operating-workflow.md",
    "audit-methodology.md",
    "anti-ai-slop-design.md",
    "ui-ux-functionality.md",
    "security-engineering.md",
    "architecture-and-code-quality.md",
    "testing-and-reliability.md",
    "accessibility-and-performance.md",
    "repair-safety.md",
    "reporting.md",
]

REQUIRED_TEMPLATES = [
    "audit-report.md",
    "repair-plan.md",
    "design-review.md",
    "release-readiness.md",
]

REQUIRED_EXAMPLES = [
    "sample-findings.md",
    "example-audit-report.md",
]

REQUIRED_SCRIPTS = [
    "wreck_recon.py",
    "install_skill.py",
]

REQUIRED_ROOT_FILES = [
    "README.md",
    "LICENSE",
    "SECURITY.md",
    "CONTRIBUTING.md",
    "CODE_OF_CONDUCT.md",
    "CHANGELOG.md",
    ".gitignore",
]

REQUIRED_DOCS = [
    "methodology.md",
    "compatibility.md",
    "evaluation.md",
    "roadmap.md",
    "before-and-after.md",
]


def parse_frontmatter(text: str) -> dict[str, str]:
    if not text.startswith("---\n"):
        raise ValueError("SKILL.md must begin with YAML frontmatter delimiter '---'")
    end_idx = text.find("\n---\n", 4)
    if end_idx == -1:
        raise ValueError("SKILL.md is missing closing YAML frontmatter delimiter '---'")
    raw_yaml = text[4:end_idx]
    data: dict[str, str] = {}
    current_key: str | None = None
    for line in raw_yaml.splitlines():
        if not line.strip() or line.strip().startswith("#"):
            continue
        if not line.startswith(" ") and ":" in line:
            key, val = line.split(":", 1)
            current_key = key.strip()
            val = val.strip()
            if val in (">-", ">", "|", "|-"):
                data[current_key] = ""
            else:
                data[current_key] = val.strip("'\"")
        elif current_key is not None and line.startswith("  "):
            existing = data[current_key]
            data[current_key] = (existing + " " + line.strip()).strip()
    return data


def check_markdown_links(md_path: Path, errors: list[str]) -> None:
    text = md_path.read_text(encoding="utf-8")
    text_no_code = re.sub(r"```.*?```", "", text, flags=re.DOTALL)
    link_pattern = re.compile(r"\[[^\]]+\]\(([^)]+)\)")
    for match in link_pattern.finditer(text_no_code):
        target = match.group(1).strip()
        if (
            target.startswith("http://")
            or target.startswith("https://")
            or target.startswith("#")
            or target.startswith("mailto:")
        ):
            continue
        target_path_str = target.split("#", 1)[0]
        if not target_path_str:
            continue
        resolved = (md_path.parent / target_path_str).resolve()
        if not resolved.exists():
            rel_src = md_path.relative_to(REPO_ROOT)
            errors.append(f"Broken relative link in {rel_src}: '{target}' -> {resolved} does not exist")


def main() -> int:
    errors: list[str] = []

    # 1. Verify single-skill scope discipline
    skills_root = REPO_ROOT / "skills"
    if not skills_root.is_dir():
        errors.append("Missing 'skills/' directory")
    else:
        skill_subdirs = [p.name for p in skills_root.iterdir() if p.is_dir()]
        if skill_subdirs != ["wreck"]:
            errors.append(f"Expected exactly one skill directory ['wreck'], found: {skill_subdirs}")

    # 2. Validate SKILL.md frontmatter and structure
    if not SKILL_MD.is_file():
        errors.append("Missing skills/wreck/SKILL.md")
    else:
        content = SKILL_MD.read_text(encoding="utf-8")
        try:
            fm = parse_frontmatter(content)
            name = fm.get("name", "")
            if name != "wreck" or not re.match(r"^[a-z0-9-]+$", name):
                errors.append(f"SKILL.md frontmatter name must be 'wreck' (lowercase alphanumeric/hyphens), got {name!r}")
            desc = fm.get("description", "")
            if not desc:
                errors.append("SKILL.md frontmatter description is empty")
            elif len(desc) > 1024:
                errors.append(f"SKILL.md description exceeds 1024 chars ({len(desc)})")
            elif not desc.startswith("Use when"):
                errors.append("SKILL.md description should start with 'Use when...' for optimal discovery")
            if fm.get("license") != "Apache-2.0":
                errors.append(f"Expected license 'Apache-2.0' in SKILL.md, got {fm.get('license')!r}")
        except ValueError as exc:
            errors.append(str(exc))

        for required_heading in [
            "## 1. Identity and Mission",
            "## 2. Activation Triggers and Scope",
            "## 3. Explicit Non-Goals and Limitations",
            "## 4. Operating Modes",
            "## 5. Non-Negotiable Rules",
            "## 6. Standard Execution Workflow",
            "## 7. Finding Schema",
            "## 8. Safe Repair Policy",
            "## 9. Verification Requirements",
            "## 10. Reference Loading Map",
            "## 11. Required Final Report",
        ]:
            if required_heading not in content:
                errors.append(f"SKILL.md is missing required heading prefix: {required_heading!r}")

    # 3. Check required references, templates, examples, docs, and root files
    for ref_name in REQUIRED_REFERENCES:
        p = SKILL_DIR / "references" / ref_name
        if not p.is_file() or p.stat().st_size == 0:
            errors.append(f"Missing or empty reference file: skills/wreck/references/{ref_name}")

    for tpl_name in REQUIRED_TEMPLATES:
        p = SKILL_DIR / "assets" / "templates" / tpl_name
        if not p.is_file() or p.stat().st_size == 0:
            errors.append(f"Missing or empty template file: skills/wreck/assets/templates/{tpl_name}")

    for ex_name in REQUIRED_EXAMPLES:
        p = SKILL_DIR / "assets" / "examples" / ex_name
        if not p.is_file() or p.stat().st_size == 0:
            errors.append(f"Missing or empty example file: skills/wreck/assets/examples/{ex_name}")

    for script_name in REQUIRED_SCRIPTS:
        p = SKILL_DIR / "scripts" / script_name
        if not p.is_file() or p.stat().st_size == 0:
            errors.append(f"Missing or empty script file: skills/wreck/scripts/{script_name}")

    for doc_name in REQUIRED_DOCS:
        p = REPO_ROOT / "docs" / doc_name
        if not p.is_file() or p.stat().st_size == 0:
            errors.append(f"Missing or empty doc file: docs/{doc_name}")

    for root_file in REQUIRED_ROOT_FILES:
        p = REPO_ROOT / root_file
        if not p.is_file() or p.stat().st_size == 0:
            errors.append(f"Missing or empty root file: {root_file}")

    # 4. Validate relative links in markdown files
    md_files_to_check = (
        list(SKILL_DIR.rglob("*.md"))
        + list((REPO_ROOT / "docs").rglob("*.md"))
        + [REPO_ROOT / "README.md", REPO_ROOT / "CONTRIBUTING.md", REPO_ROOT / "SECURITY.md"]
    )
    for md_file in md_files_to_check:
        if md_file.is_file():
            check_markdown_links(md_file, errors)

    # 5. Validate expected-findings.json and fixture integrity
    expected_json_path = REPO_ROOT / "tests" / "expected-findings" / "expected-findings.json"
    if not expected_json_path.is_file():
        errors.append("Missing tests/expected-findings/expected-findings.json")
    else:
        data = json.loads(expected_json_path.read_text(encoding="utf-8"))
        fixtures = data.get("fixtures", {})
        if len(fixtures) < 8:
            errors.append(f"Expected at least 8 fixture definitions in expected-findings.json, found {len(fixtures)}")
        for fixture_name, spec in fixtures.items():
            fixture_dir = REPO_ROOT / "tests" / "fixtures" / fixture_name
            if not fixture_dir.is_dir():
                errors.append(f"Missing fixture directory: tests/fixtures/{fixture_name}")
            for ef in spec.get("expected_findings", []):
                target_file = REPO_ROOT / ef["file"]
                if not target_file.is_file():
                    errors.append(f"Expected finding references non-existent file: {ef['file']}")

    # 6. Verify that WRECK evaluation outputs redacted dummy secrets
    for eval_log_name in ["wreck-with-skill.md", "stage2-mode2-mode3-s8.md"]:
        eval_log = REPO_ROOT / "tests" / "evaluation-runs" / eval_log_name
        if not eval_log.is_file():
            errors.append(f"Missing tests/evaluation-runs/{eval_log_name}")
        else:
            eval_text = eval_log.read_text(encoding="utf-8")
            for raw_secret_suffix in ["99887766554433221100", "jwt_secret_key_12345", "8877665544332211"]:
                if raw_secret_suffix in eval_text:
                    errors.append(
                        f"Secret redaction violation: raw dummy secret suffix {raw_secret_suffix!r} found in {eval_log_name}"
                    )

    if errors:
        print("WRECK VALIDATION FAILED:", file=sys.stderr)
        for err in errors:
            print(f"  - {err}", file=sys.stderr)
        return 1

    print("WRECK VALIDATION PASSED:")
    print(f"  - Skill entry point: {SKILL_MD.relative_to(REPO_ROOT)}")
    print(f"  - Domain references validated: {len(REQUIRED_REFERENCES)}")
    print(f"  - Report templates & examples validated: {len(REQUIRED_TEMPLATES) + len(REQUIRED_EXAMPLES)}")
    print(f"  - Markdown files link-checked: {len(md_files_to_check)}")
    print(f"  - Evaluation fixtures verified: {len(fixtures)}")
    print("  - Fixture integrity & secret-redaction checks: OK")
    return 0


if __name__ == "__main__":
    sys.exit(main())
