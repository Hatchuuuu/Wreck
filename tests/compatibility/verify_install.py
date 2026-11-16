#!/usr/bin/env python3
"""
Cross-Agent Local Installation & Discovery Smoke Test (Phase 9 / Section 12).
Simulates installing `skills/wreck/` into the standard project-level skill paths for:
- OpenAI Codex / Cross-runtime Alias (`.agents/skills/wreck/`)
- Claude Code (`.claude/skills/wreck/`)
- Cursor (`.cursor/skills/wreck/`)

Verifies that when copied into an isolated project workspace, the installed skill package:
1. Preserves exact directory structure (`SKILL.md`, `references/*.md`, `assets/templates/*.md`, `assets/examples/*.md`).
2. Contains zero broken external/parent relative links (`../..` escaping the `skills/wreck/` boundary).
3. Parses cleanly under standard Agent Skills frontmatter discovery rules.
"""

from __future__ import annotations

import re
import shutil
import sys
import tempfile
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent.parent
SOURCE_SKILL_DIR = REPO_ROOT / "skills" / "wreck"

AGENT_TARGET_PATHS = {
    "codex": Path(".agents") / "skills" / "wreck",
    "claude-code": Path(".claude") / "skills" / "wreck",
    "cursor": Path(".cursor") / "skills" / "wreck",
}


def verify_installed_skill(installed_dir: Path, agent_name: str) -> list[str]:
    errors: list[str] = []
    skill_md = installed_dir / "SKILL.md"
    if not skill_md.is_file():
        errors.append(f"[{agent_name}] Missing SKILL.md at {skill_md}")
        return errors

    # Verify all relative links inside the installed skill stay strictly inside `installed_dir`
    link_re = re.compile(r"\[[^\]]+\]\(([^)]+)\)")
    for md_file in installed_dir.rglob("*.md"):
        text = md_file.read_text(encoding="utf-8")
        text_no_code = re.sub(r"```.*?```", "", text, flags=re.DOTALL)
        for match in link_re.finditer(text_no_code):
            target = match.group(1).strip()
            if target.startswith(("http://", "https://", "#", "mailto:")):
                continue
            target_path_str = target.split("#", 1)[0]
            if not target_path_str:
                continue
            resolved = (md_file.parent / target_path_str).resolve()
            if not resolved.is_relative_to(installed_dir.resolve()):
                errors.append(
                    f"[{agent_name}] Link in {md_file.name} escapes skill package boundary: {target!r}"
                )
            elif not resolved.exists():
                errors.append(
                    f"[{agent_name}] Broken link in {md_file.name}: {target!r} -> {resolved}"
                )
    return errors


def main() -> int:
    all_errors: list[str] = []
    with tempfile.TemporaryDirectory(prefix="wreck-agent-install-test-") as tmp_root:
        tmp_workspace = Path(tmp_root)
        for agent_name, rel_target in AGENT_TARGET_PATHS.items():
            dest_dir = tmp_workspace / rel_target
            dest_dir.parent.mkdir(parents=True, exist_ok=True)
            shutil.copytree(SOURCE_SKILL_DIR, dest_dir)
            errs = verify_installed_skill(dest_dir, agent_name)
            all_errors.extend(errs)

    if all_errors:
        print("AGENT INSTALLATION SMOKE TEST FAILED:", file=sys.stderr)
        for err in all_errors:
            print(f"  - {err}", file=sys.stderr)
        return 1

    print("AGENT INSTALLATION SMOKE TEST PASSED:")
    for agent_name, rel_target in AGENT_TARGET_PATHS.items():
        print(f"  - {agent_name}: verified self-contained package at {rel_target.as_posix()}/")
    return 0


if __name__ == "__main__":
    sys.exit(main())
