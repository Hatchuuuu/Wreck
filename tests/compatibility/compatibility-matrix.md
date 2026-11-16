# Agent Compatibility Test Protocol

Use this checklist and automated smoke test (`python tests/compatibility/verify_install.py`) to verify WRECK across coding agents. See [docs/compatibility.md](../../docs/compatibility.md) for full installation instructions.

---

## Automated Multi-Agent Installation Verification

Run:

```bash
python tests/compatibility/verify_install.py
```

This installs `skills/wreck/` into isolated workspaces for all 9 agent ecosystems (`universal`, `claude`, `codex`, `opencode`, `gemini`, `cursor`, `copilot`, `windsurf`, `cline`, `roo`) and verifies:
1. `SKILL.md` and all 10 `references/*.md`, 4 `assets/templates/*.md`, 2 `assets/examples/*.md`, and 2 `scripts/*.py` files are present.
2. Every relative Markdown link resolves strictly inside the installed `wreck/` directory without escaping to parent repository folders.
3. `scripts/wreck_recon.py` executes cleanly from the installed skill directory.

---

## Recorded Agent Test Log

| Agent Ecosystem | Target Skill Path(s) | Install Smoke Test (`verify_install.py`) | Live Scenario Evaluation | Status |
|---|---|---|---|---|
| **Antigravity / Gemini CLI** | `.gemini/skills/wreck/`, `.agents/skills/wreck/` | Passed | Scenarios S1–S8 + Mode 3 (`tests/evaluation-runs/`) | **Verified** |
| **Claude Code** | `.claude/skills/wreck/` | Passed | Pending external host session log | **Package-Verified** |
| **OpenAI Codex** | `.agents/skills/wreck/`, `.codex/skills/wreck/` | Passed | Pending external host session log | **Package-Verified** |
| **OpenCode** | `.opencode/skills/wreck/`, `.agents/skills/wreck/` | Passed | Pending external host session log | **Package-Verified** |
| **Cursor** | `.cursor/skills/wreck/` | Passed | Pending external host session log | **Package-Verified** |
| **GitHub Copilot** | `.github/skills/wreck/`, `.agents/skills/wreck/` | Passed | Pending external host session log | **Package-Verified** |
| **Windsurf** | `.windsurf/skills/wreck/` | Passed | Pending external host session log | **Package-Verified** |
| **Cline / Roo Code** | `.cline/skills/wreck/`, `.roo/skills/wreck/` | Passed | Pending external host session log | **Package-Verified** |
