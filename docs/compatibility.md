# Agent Compatibility and Installation Guide

WRECK is packaged as a standard Agent Skill directory (`skills/wreck/`) with a required `SKILL.md` entry point, domain references in `references/`, and report templates in `assets/`.

---

## 1. Installation Methods

### Option A: Using the Community `skills` CLI

Replace `<GITHUB_OWNER>` with the repository owner or organization:

```bash
# Install for OpenAI Codex
npx skills add <GITHUB_OWNER>/WRECK --skill wreck -a codex

# Install for Claude Code
npx skills add <GITHUB_OWNER>/WRECK --skill wreck -a claude-code

# Install for Cursor
npx skills add <GITHUB_OWNER>/WRECK --skill wreck -a cursor
```

### Option B: Manual Project-Level Installation

Copy the `skills/wreck/` folder into your coding agent's project-level skill directory:

| Host Coding Agent | Project-Level Skill Path | Cross-Runtime / User Path |
|---|---|---|
| **OpenAI Codex** | `.agents/skills/wreck/` | `~/.agents/skills/wreck/` |
| **Claude Code** | `.claude/skills/wreck/` | `~/.claude/skills/wreck/` |
| **Cursor** | `.cursor/skills/wreck/` | `~/.cursor/skills/wreck/` |
| **Gemini / Antigravity** | `.agents/skills/wreck/` | `~/.gemini/config/skills/wreck/` |

---

## 2. Compatibility Matrix

WRECK marks an agent environment as **Verified** only after a real installation, skill-discovery check, reference-loading check, and scenario evaluation have been executed and logged.

| Host Agent | Package Validation | Skill Discovery | Explicit Invocation | Reference Loading | Workflow Evaluation | Status |
|---|---|---|---|---|---|---|
| **Antigravity / Gemini Agent** | Passed (`validate_skill.py`) | Verified | Verified (`084b6ede`) | Verified (`references/*.md`) | Verified (Tasks 1–6 in `tests/evaluation-runs/`) | **Verified (`v0.1.0`)** |
| **OpenAI Codex** | Passed (`validate_skill.py`) | Standard `.agents/skills/wreck/` | Pending live host run | Standard relative markdown links | Pending live host run | **Package-compatible (Live run pending)** |
| **Claude Code** | Passed (`validate_skill.py`) | Standard `.claude/skills/wreck/` | Pending live host run | Standard relative markdown links | Pending live host run | **Package-compatible (Live run pending)** |
| **Cursor** | Passed (`validate_skill.py`) | Standard `.cursor/skills/wreck/` | Pending live host run | Standard relative markdown links | Pending live host run | **Package-compatible (Live run pending)** |

---

## 3. Portability & Client Differences

- **Zero proprietary runtime dependencies:** `skills/wreck/` uses only standard YAML frontmatter (`name`, `description`, `license`) and portable relative Markdown links (`references/...`, `assets/...`).
- **Tool availability adaptation:** Not all coding agents have browser automation or live database access enabled by default. When a tool is unavailable, WRECK instructs the host agent to mark dynamic checks (such as `Live Browser E2E` or `Dynamic Penetration Testing`) as **`Not checked`** rather than failing or fabricating results.
- **Verification checklist for new agents:** See [tests/compatibility/compatibility-matrix.md](../tests/compatibility/compatibility-matrix.md) for the step-by-step protocol to promote an agent from *Package-compatible* to *Verified*.
