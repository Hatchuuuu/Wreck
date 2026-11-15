## Summary

State clearly what problem, false positive, or missed-defect scenario this pull request addresses.

## Scope & Quality Checklist

- [ ] **Single-skill scope preserved:** Changes stay within the `skills/wreck/` Agent Skill model (no standalone app, server, or extra skill directories added).
- [ ] **Concise `SKILL.md`:** Detailed domain checklists live in `skills/wreck/references/*.md`, not duplicated in `SKILL.md`.
- [ ] **Evidence & verification discipline:** No arbitrary `0–100%` score prompts, unverified security/compatibility claims, or real secrets introduced.
- [ ] **Evaluation scenario included:** If changing core audit or repair rules, updated or added a scenario/fixture in `tests/`.
- [ ] **Validation passing:** Ran `python tests/validate_skill.py` locally with `0` errors.

## Verification Evidence

Paste the output of `python tests/validate_skill.py` and any relevant subagent evaluation notes below:

```text

```
