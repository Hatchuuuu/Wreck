#!/usr/bin/env python3
"""
WRECK Universal Multi-Agent Skill Installer (`install_skill.py`)

Installs the single `wreck` skill package (`skills/wreck/`) into project-level or global
skill directories for Claude Code, OpenAI Codex, OpenCode, Gemini CLI / Antigravity,
Cursor, GitHub Copilot, Windsurf, Cline, and Roo Code.

Usage:
  # Install into current project for a specific agent (or comma-separated list):
  python skills/wreck/scripts/install_skill.py --agent claude,codex,opencode,gemini,cursor --target-dir /path/to/project

  # Install into current project for all major supported agents:
  python skills/wreck/scripts/install_skill.py --agent all --target-dir /path/to/project

  # Install globally into user home directory (~/.claude/skills/wreck, ~/.agents/skills/wreck, etc.):
  python skills/wreck/scripts/install_skill.py --agent claude,codex,opencode,gemini --global
"""

from __future__ import annotations

import argparse
from pathlib import Path
import shutil
import sys

SKILL_PACKAGE_DIR = Path(__file__).resolve().parent.parent

# Mapping of agent identifier -> (project_relative_paths, global_home_relative_paths)
AGENT_PATHS: dict[str, tuple[list[Path], list[Path]]] = {
    "universal": (
        [Path(".agents/skills/wreck")],
        [Path(".agents/skills/wreck")],
    ),
    "claude": (
        [Path(".claude/skills/wreck")],
        [Path(".claude/skills/wreck")],
    ),
    "codex": (
        [Path(".agents/skills/wreck"), Path(".codex/skills/wreck")],
        [Path(".agents/skills/wreck"), Path(".codex/skills/wreck")],
    ),
    "opencode": (
        [Path(".opencode/skills/wreck"), Path(".agents/skills/wreck")],
        [Path(".config/opencode/skills/wreck"), Path(".agents/skills/wreck")],
    ),
    "gemini": (
        [Path(".gemini/skills/wreck"), Path(".agents/skills/wreck")],
        [Path(".gemini/skills/wreck"), Path(".gemini/config/skills/wreck"), Path(".agents/skills/wreck")],
    ),
    "cursor": (
        [Path(".cursor/skills/wreck")],
        [Path(".cursor/skills/wreck")],
    ),
    "copilot": (
        [Path(".github/skills/wreck"), Path(".agents/skills/wreck")],
        [Path(".copilot/skills/wreck")],
    ),
    "windsurf": (
        [Path(".windsurf/skills/wreck")],
        [Path(".codeium/windsurf/skills/wreck")],
    ),
    "cline": (
        [Path(".cline/skills/wreck")],
        [Path(".cline/skills/wreck")],
    ),
    "roo": (
        [Path(".roo/skills/wreck")],
        [Path(".roo/skills/wreck")],
    ),
}

ALIASES: dict[str, str] = {
    "claude-code": "claude",
    "openai-codex": "codex",
    "gemini-cli": "gemini",
    "antigravity": "gemini",
    "github-copilot": "copilot",
    "roo-code": "roo",
}


def resolve_agents(raw_agent_arg: str) -> list[str]:
    tokens = [t.strip().lower() for t in raw_agent_arg.split(",") if t.strip()]
    if "all" in tokens:
        return list(AGENT_PATHS.keys())
    resolved: list[str] = []
    for t in tokens:
        canonical = ALIASES.get(t, t)
        if canonical not in AGENT_PATHS:
            valid = ", ".join(["all", *AGENT_PATHS.keys(), *ALIASES.keys()])
            raise ValueError(f"Unknown agent {t!r}. Supported values: {valid}")
        if canonical not in resolved:
            resolved.append(canonical)
    return resolved


def install_for_agents(
    agents: list[str],
    base_dir: Path,
    is_global: bool = False,
) -> list[Path]:
    src_resolved = SKILL_PACKAGE_DIR.resolve()
    base_resolved = base_dir.resolve()
    if base_resolved.exists() and not base_resolved.is_dir():
        raise ValueError(f"Target path is not a directory: {base_dir}")

    installed_locations: list[Path] = []
    seen_destinations: set[Path] = set()

    for agent in agents:
        proj_paths, global_paths = AGENT_PATHS[agent]
        rel_paths = global_paths if is_global else proj_paths
        for rel in rel_paths:
            # Resolve parent first so symlinked skill directories are unlinked directly
            # instead of dereferencing through an existing symlink target.
            dest_dir = base_resolved / rel
            dest = dest_dir.parent.resolve() / dest_dir.name
            if dest in seen_destinations:
                continue
            seen_destinations.add(dest)
            if dest == src_resolved:
                installed_locations.append(dest)
                continue
            if dest.is_relative_to(src_resolved):
                raise ValueError(
                    f"Refusing to install skill package inside itself: {dest}"
                )
            if dest.is_symlink() or dest.is_file():
                dest.unlink()
            elif dest.exists():
                shutil.rmtree(dest)
            dest.parent.mkdir(parents=True, exist_ok=True)
            shutil.copytree(
                SKILL_PACKAGE_DIR,
                dest,
                ignore=shutil.ignore_patterns("__pycache__", "*.pyc", ".DS_Store"),
            )
            installed_locations.append(dest)
    return installed_locations


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Install the WRECK skill package into Claude Code, Codex, OpenCode, Gemini, Cursor, Copilot, Windsurf, Cline, or Roo Code."
    )
    parser.add_argument(
        "--agent",
        "-a",
        default="universal,claude,codex,opencode,gemini,cursor",
        help="Comma-separated agent list (claude, codex, opencode, gemini, cursor, copilot, windsurf, cline, roo, universal, or all). Default: %(default)s.",
    )
    parser.add_argument(
        "--target-dir",
        "-t",
        default=".",
        help="Target project directory when installing at project scope (default: current directory).",
    )
    parser.add_argument(
        "--global",
        "-g",
        dest="is_global",
        action="store_true",
        help="Install into the current user's global home directory (~/) instead of a project directory.",
    )
    args = parser.parse_args()

    try:
        agents = resolve_agents(args.agent)
        base_dir = Path.home() if args.is_global else Path(args.target_dir).resolve()
        installed = install_for_agents(agents, base_dir=base_dir, is_global=args.is_global)
    except ValueError as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1

    scope_label = "GLOBAL (~)" if args.is_global else f"PROJECT ({base_dir})"
    print(f"WRECK skill installed successfully [{scope_label}]:")
    for loc in installed:
        print(f"  - {loc}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
