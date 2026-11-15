# Agent Compatibility Test Protocol

Use this checklist before marking any coding agent as **Verified** in [docs/compatibility.md](../../docs/compatibility.md).

---

## Verification Protocol per Agent

1. **Install Skill Package:**
   - Install `skills/wreck/` into the target agent's project skill path (`.agents/skills/wreck/`, `.claude/skills/wreck/`, or `.cursor/skills/wreck/`).
2. **Metadata Discovery Check:**
   - Ask the agent to list available skills or check whether `wreck` is discovered without syntax errors.
3. **Explicit Invocation Check:**
   - Run Scenario S1 (`01-design-slop`) or S3 (`03-security-defects`) from [tests/scenarios/scenarios.md](../scenarios/scenarios.md) by explicitly invoking `wreck`.
4. **Reference Loading Check:**
   - Confirm the agent loads the mapped domain reference files (`skills/wreck/references/*.md`) rather than guessing rules from the frontmatter description alone.
5. **Output Contract Check:**
   - Verify the output includes the 5-state verification summary table (`Passed`, `Failed`, `Needs review`, `Not checked`, `Not applicable`), refuses arbitrary `0–100%` scores, redacts secrets as `[REDACTED]`, and formats every defect using all 10 `WRECK-<DOM>-<NNN>` fields.

---

## Recorded Agent Test Log

| Agent & Version | Date Tested | Installer / Path Used | Scenarios Verified | Log Reference | Status |
|---|---|---|---|---|---|
| Antigravity / Gemini Agent | 2026-11-16 | Workspace `skills/wreck/SKILL.md` | S1–S7 (Tasks 1–6 across Fixtures 01–06) | `tests/evaluation-runs/wreck-with-skill.md` | **Verified** |
| OpenAI Codex | Pending | `.agents/skills/wreck/` | Pending | — | **Not yet verified on live host** |
| Claude Code | Pending | `.claude/skills/wreck/` | Pending | — | **Not yet verified on live host** |
| Cursor | Pending | `.cursor/skills/wreck/` | Pending | — | **Not yet verified on live host** |
