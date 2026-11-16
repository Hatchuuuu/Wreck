# Agent Compatibility and Multi-Agent Installation Guide

WRECK is packaged as a standard, portable Agent Skill directory (`skills/wreck/`) with a required `SKILL.md` entry point, domain references in `references/`, report templates in `assets/`, and optional zero-dependency Python helpers in `scripts/`. For instant out-of-the-box discovery when cloning or opening this repository directly, all 10 project-level agent directories (`.agents/`, `.claude/`, `.codex/`, `.opencode/`, `.gemini/`, `.cursor/`, `.github/skills/`, `.windsurf/`, `.cline/`, `.roo/`) are pre-populated and automatically verified in sync with `skills/wreck/` by CI (`tests/validate_skill.py`).

It is designed to work across **Claude Code, OpenAI Codex, OpenCode, Gemini CLI, Google Antigravity, Cursor, GitHub Copilot, Windsurf, Cline, and Roo Code**.

---

## 1. Quick Installation Across All Coding Agents

### Option A: Using the Community `skills` CLI (`npx skills`)

```bash
# Install for Claude Code, Codex, OpenCode, Gemini CLI, and Cursor in one command:
npx skills add Hatchuuuu/Wreck --skill wreck -a claude-code -a codex -a opencode -a gemini-cli -a cursor

# Or install for a single coding agent:
npx skills add Hatchuuuu/Wreck --skill wreck -a claude-code
npx skills add Hatchuuuu/Wreck --skill wreck -a codex
npx skills add Hatchuuuu/Wreck --skill wreck -a opencode
npx skills add Hatchuuuu/Wreck --skill wreck -a gemini-cli
npx skills add Hatchuuuu/Wreck --skill wreck -a cursor
npx skills add Hatchuuuu/Wreck --skill wreck -a github-copilot
npx skills add Hatchuuuu/Wreck --skill wreck -a windsurf
npx skills add Hatchuuuu/Wreck --skill wreck -a cline
npx skills add Hatchuuuu/Wreck --skill wreck -a roo
```

### Option B: Zero-Dependency Python Installer (`install_skill.py` — No Node.js Required)

From a cloned copy of this repository:

```bash
# Install into a target project for all supported coding agents:
python skills/wreck/scripts/install_skill.py --agent all --target-dir /path/to/your/project

# Install into a target project for specific agents:
python skills/wreck/scripts/install_skill.py --agent claude,codex,opencode,gemini,cursor --target-dir /path/to/your/project

# Install globally into your user home directory (~/) across Claude, Codex, OpenCode, Gemini, and Cursor:
python skills/wreck/scripts/install_skill.py --agent claude,codex,opencode,gemini,cursor --global
```

### Option C: Manual Directory Copy

Copy `skills/wreck/` directly into your agent's project or global skill path:

| Coding Agent | Project-Level Skill Directory | Global (User Home) Skill Directory | Invocation Examples |
|---|---|---|---|
| **Claude Code** | `.claude/skills/wreck/` | `~/.claude/skills/wreck/` | `/wreck`, `WRECK audit`, `WRECK fix` |
| **OpenAI Codex** | `.agents/skills/wreck/` (or `.codex/skills/wreck/`) | `~/.agents/skills/wreck/` (or `~/.codex/skills/wreck/`) | `$wreck`, `WRECK audit`, `WRECK fix` |
| **OpenCode** | `.opencode/skills/wreck/` (or `.agents/skills/wreck/`) | `~/.config/opencode/skills/wreck/` (or `~/.agents/skills/wreck/`) | `/wreck`, `Use wreck skill to audit` |
| **Gemini CLI** | `.gemini/skills/wreck/` (or `.agents/skills/wreck/`) | `~/.gemini/skills/wreck/` (or `~/.agents/skills/wreck/`) | `WRECK audit`, `Use the wreck skill` |
| **Google Antigravity** | `.agents/skills/wreck/` (or `.gemini/skills/wreck/`) | `~/.gemini/config/skills/wreck/` | `WRECK audit`, `WRECK fix` |
| **Cursor** | `.cursor/skills/wreck/` (or `.agents/skills/wreck/`) | `~/.cursor/skills/wreck/` | `/wreck`, `@wreck`, `WRECK audit` |
| **GitHub Copilot** | `.github/skills/wreck/` (or `.agents/skills/wreck/`) | `~/.copilot/skills/wreck/` | `WRECK audit`, `Use wreck skill` |
| **Windsurf** | `.windsurf/skills/wreck/` | `~/.codeium/windsurf/skills/wreck/` | `WRECK audit`, `@wreck` |
| **Cline / Roo Code** | `.cline/skills/wreck/` / `.roo/skills/wreck/` | `~/.cline/skills/wreck/` / `~/.roo/skills/wreck/` | `WRECK audit`, `WRECK fix` |

> **Tip (Universal `.agents/skills/` Alias):** OpenAI Codex, OpenCode, Gemini CLI, GitHub Copilot CLI, Amp, and Goose all recognize `.agents/skills/wreck/SKILL.md` as a shared cross-runtime skill path.

---

## 2. Multi-Agent Compatibility Matrix

WRECK distinguishes **Automated Package & Install Verification** (`verify_install.py`) from **Live Interactive Host Evaluation** (`tests/evaluation-runs/`).

| Host Agent | Package & Link Containment (`verify_install.py`) | Pre-Audit Recon Script (`wreck_recon.py`) | Reference Loading & Path Resolution | Live Subagent Workflow Evaluation | Status |
|---|---|---|---|---|---|
| **Google Antigravity / Gemini** | Passed (`.gemini/skills/wreck/`, `.agents/skills/wreck/`) | Passed | Verified (`references/*.md`) | Verified (Scenarios S1–S8 & Mode 3 in `tests/evaluation-runs/`) | **Verified (`v1.0.0`)** |
| **Claude Code** | Passed (`.claude/skills/wreck/`) | Passed | Verified self-contained relative links | Package-verified (Live host log pending) | **Package-Verified (`v1.0.0`)** |
| **OpenAI Codex** | Passed (`.agents/skills/wreck/`, `.codex/skills/wreck/`) | Passed | Verified self-contained relative links | Package-verified (Live host log pending) | **Package-Verified (`v1.0.0`)** |
| **OpenCode** | Passed (`.opencode/skills/wreck/`, `.agents/skills/wreck/`) | Passed | Verified self-contained relative links | Package-verified (Live host log pending) | **Package-Verified (`v1.0.0`)** |
| **Cursor** | Passed (`.cursor/skills/wreck/`) | Passed | Verified self-contained relative links | Package-verified (Live host log pending) | **Package-Verified (`v1.0.0`)** |
| **GitHub Copilot** | Passed (`.github/skills/wreck/`, `.agents/skills/wreck/`) | Passed | Verified self-contained relative links | Package-verified (Live host log pending) | **Package-Verified (`v1.0.0`)** |
| **Windsurf** | Passed (`.windsurf/skills/wreck/`) | Passed | Verified self-contained relative links | Package-verified (Live host log pending) | **Package-Verified (`v1.0.0`)** |
| **Cline / Roo Code** | Passed (`.cline/skills/wreck/`, `.roo/skills/wreck/`) | Passed | Verified self-contained relative links | Package-verified (Live host log pending) | **Package-Verified (`v1.0.0`)** |

---

## 3. Why WRECK Works Reliably Across Different Agents

1. **Minimal, Standard YAML Frontmatter:** Uses only `name`, `description`, and `license` (< 450 characters total), avoiding proprietary client-only frontmatter keys that break strict parsers.
2. **Self-Contained Relative Markdown Links:** Every link inside `skills/wreck/` resolves strictly within `skills/wreck/` (verified automatically by `python tests/compatibility/verify_install.py`). No `@` force-include syntax is used, preventing context-window blowups on Claude Code, OpenCode, and Cursor.
3. **Graceful Tool Fallback:** If Python is available, the agent can run `python <skill_dir>/scripts/wreck_recon.py <target>` for `< 0.2s` pre-audit triage; if Python or a browser tool is unavailable, WRECK falls back to native file/search tools and marks unavailable runtime checks as `Not checked`.
