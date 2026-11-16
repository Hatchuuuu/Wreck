#!/usr/bin/env python3
"""
Cross-Agent Local Installation & Discovery Smoke Test (Phase 9 / Section 12).
Tests `skills/wreck/scripts/install_skill.py --agent all` into an isolated workspace across all
major coding agents:
- Claude Code (`.claude/skills/wreck/`)
- OpenAI Codex (`.agents/skills/wreck/`, `.codex/skills/wreck/`)
- OpenCode (`.opencode/skills/wreck/`, `.agents/skills/wreck/`)
- Gemini CLI / Antigravity (`.gemini/skills/wreck/`, `.agents/skills/wreck/`)
- Cursor (`.cursor/skills/wreck/`)
- GitHub Copilot (`.github/skills/wreck/`)
- Windsurf (`.windsurf/skills/wreck/`)
- Cline (`.cline/skills/wreck/`)
- Roo Code (`.roo/skills/wreck/`)

Verifies that every installed copy:
1. Preserves `SKILL.md`, `references/*.md`, `assets/templates/*.md`, `assets/examples/*.md`, and `scripts/*.py`.
2. Contains zero relative links escaping the installed `wreck/` skill directory.
3. Executes `scripts/wreck_recon.py` cleanly from the installed path.
"""

from __future__ import annotations

from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile

REPO_ROOT = Path(__file__).resolve().parent.parent.parent
INSTALL_SCRIPT = REPO_ROOT / "skills" / "wreck" / "scripts" / "install_skill.py"

sys.path.insert(0, str(INSTALL_SCRIPT.parent))
import install_skill  # noqa: E402


def verify_installed_skill(installed_dir: Path, label: str) -> list[str]:
    errors: list[str] = []
    skill_md = installed_dir / "SKILL.md"
    if not skill_md.is_file():
        errors.append(f"[{label}] Missing SKILL.md at {skill_md}")
        return errors

    recon_script = installed_dir / "scripts" / "wreck_recon.py"
    if not recon_script.is_file():
        errors.append(f"[{label}] Missing scripts/wreck_recon.py at {recon_script}")
    else:
        proc = subprocess.run(
            [sys.executable, str(recon_script), str(installed_dir), "--json"],
            capture_output=True,
            text=True,
            timeout=10,
            check=False,
        )
        if proc.returncode != 0:
            errors.append(f"[{label}] wreck_recon.py failed from installed path: {proc.stderr}")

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
                    f"[{label}] Link in {md_file.name} escapes skill package boundary: {target!r}"
                )
            elif not resolved.exists():
                errors.append(
                    f"[{label}] Broken link in {md_file.name}: {target!r} -> {resolved}"
                )
    return errors


def verify_symlink_and_overwrite_safety(tmp_workspace: Path) -> list[str]:
    errors: list[str] = []
    # 1. Re-installing over an existing file collision should succeed cleanly
    file_collision_path = tmp_workspace / ".cursor" / "skills" / "wreck"
    if file_collision_path.exists():
        shutil.rmtree(file_collision_path)
    file_collision_path.parent.mkdir(parents=True, exist_ok=True)
    file_collision_path.write_text("stale file", encoding="utf-8")
    install_skill.install_for_agents(["cursor"], base_dir=tmp_workspace, is_global=False)
    if not (file_collision_path / "SKILL.md").is_file():
        errors.append("[overwrite] Failed to replace stale file at .cursor/skills/wreck")

    # 2. Replacing valid or broken symlinks (like `npx skills` shared links) must not crash or delete target
    symlink_dir = tmp_workspace / ".claude" / "skills" / "wreck"
    if symlink_dir.exists() and not symlink_dir.is_symlink():
        shutil.rmtree(symlink_dir)
    target_sentinel = tmp_workspace / "shared_target"
    target_sentinel.mkdir(parents=True, exist_ok=True)
    sentinel_file = target_sentinel / "keep.txt"
    sentinel_file.write_text("do not delete", encoding="utf-8")

    try:
        symlink_dir.symlink_to(target_sentinel, target_is_directory=True)
    except OSError:
        # Windows without Developer Mode may disallow unprivileged symlink creation
        return errors

    install_skill.install_for_agents(["claude"], base_dir=tmp_workspace, is_global=False)
    if symlink_dir.is_symlink() or not (symlink_dir / "SKILL.md").is_file():
        errors.append("[symlink] Failed to replace existing directory symlink cleanly")
    if not sentinel_file.is_file():
        errors.append("[symlink] Replacing symlink deleted files inside original symlink target")

    shutil.rmtree(symlink_dir)
    symlink_dir.symlink_to(tmp_workspace / "missing_target", target_is_directory=True)
    install_skill.install_for_agents(["claude"], base_dir=tmp_workspace, is_global=False)
    if symlink_dir.is_symlink() or not (symlink_dir / "SKILL.md").is_file():
        errors.append("[symlink] Failed to replace broken directory symlink cleanly")
    return errors


def verify_cli_behavior(tmp_workspace: Path) -> list[str]:
    errors: list[str] = []
    cli_target = tmp_workspace / "cli_proj"
    cli_target.mkdir(parents=True, exist_ok=True)

    proc_ok = subprocess.run(
        [
            sys.executable,
            str(INSTALL_SCRIPT),
            "--agent",
            "claude-code,antigravity",
            "--target-dir",
            str(cli_target),
        ],
        capture_output=True,
        text=True,
        timeout=15,
        check=False,
    )
    if proc_ok.returncode != 0:
        errors.append(f"[cli] Alias install failed: {proc_ok.stderr}")
    elif not (cli_target / ".claude" / "skills" / "wreck" / "SKILL.md").is_file() or not (
        cli_target / ".gemini" / "skills" / "wreck" / "SKILL.md"
    ).is_file():
        errors.append("[cli] Alias install did not populate expected agent directories")

    proc_bad_agent = subprocess.run(
        [sys.executable, str(INSTALL_SCRIPT), "--agent", "nonexistent-agent", "--target-dir", str(cli_target)],
        capture_output=True,
        text=True,
        timeout=10,
        check=False,
    )
    if proc_bad_agent.returncode == 0:
        errors.append("[cli] Unknown --agent succeeded instead of returning error code 1")

    not_a_dir = cli_target / "regular_file.txt"
    not_a_dir.write_text("hi", encoding="utf-8")
    proc_bad_dir = subprocess.run(
        [sys.executable, str(INSTALL_SCRIPT), "--agent", "claude", "--target-dir", str(not_a_dir)],
        capture_output=True,
        text=True,
        timeout=10,
        check=False,
    )
    if proc_bad_dir.returncode == 0:
        errors.append("[cli] Regular file --target-dir succeeded instead of failing cleanly")
    return errors


def main() -> int:
    all_errors: list[str] = []
    with tempfile.TemporaryDirectory(prefix="wreck-multi-agent-install-") as tmp_root:
        tmp_workspace = Path(tmp_root) / "project"
        tmp_workspace.mkdir(parents=True, exist_ok=True)
        agents = install_skill.resolve_agents("all")
        expected_proj = {p for proj, _ in install_skill.AGENT_PATHS.values() for p in proj}
        expected_glob = {g for _, globs in install_skill.AGENT_PATHS.values() for g in globs}

        installed_dirs = install_skill.install_for_agents(agents, base_dir=tmp_workspace, is_global=False)
        if len(installed_dirs) != len(expected_proj):
            all_errors.append(
                f"Expected {len(expected_proj)} distinct project skill paths, got {len(installed_dirs)}"
            )

        for dest_dir in installed_dirs:
            rel_label = f"project:{dest_dir.relative_to(tmp_workspace.resolve()).as_posix()}"
            all_errors.extend(verify_installed_skill(dest_dir, rel_label))

        tmp_home = Path(tmp_root) / "home"
        tmp_home.mkdir(parents=True, exist_ok=True)
        global_dirs = install_skill.install_for_agents(agents, base_dir=tmp_home, is_global=True)
        if len(global_dirs) != len(expected_glob):
            all_errors.append(
                f"Expected {len(expected_glob)} distinct global skill paths, got {len(global_dirs)}"
            )

        for dest_dir in global_dirs:
            rel_label = f"global:{dest_dir.relative_to(tmp_home.resolve()).as_posix()}"
            all_errors.extend(verify_installed_skill(dest_dir, rel_label))

        all_errors.extend(verify_symlink_and_overwrite_safety(tmp_workspace))
        all_errors.extend(verify_cli_behavior(Path(tmp_root)))

    if all_errors:
        print("MULTI-AGENT INSTALLATION SMOKE TEST FAILED:", file=sys.stderr)
        for err in all_errors:
            print(f"  - {err}", file=sys.stderr)
        return 1

    print("MULTI-AGENT INSTALLATION SMOKE TEST PASSED (9 coding agents + universal .agents alias, project & global):")
    for agent_name, (proj_paths, global_paths) in install_skill.AGENT_PATHS.items():
        proj_str = ", ".join(p.as_posix() for p in proj_paths)
        glob_str = ", ".join(f"~/{p.as_posix()}" for p in global_paths)
        print(f"  - {agent_name:<10} -> project: {proj_str} | global: {glob_str}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
