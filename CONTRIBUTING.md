# Contributing to WRECK

Thank you for helping improve WRECK. Our goal is to make AI coding agents more rigorous, honest, and effective at detecting and repairing low-quality software ("AI slop") without overengineering or breaking working code.

## Non-Negotiable Scope Discipline

Before proposing a change, ensure it fits WRECK's core boundaries:

1. **WRECK is one installable skill (`skills/wreck/`).** Do not split WRECK into separate skills per domain, and do not add a web app, CLI wrapper, server, or SaaS integration.
2. **Evidence before judgment.** Guidance added to `skills/wreck/` must require concrete evidence (file path, line range, runtime output, or reproduction steps) before claiming a defect exists.
3. **Context-specific quality.** Never hardcode rules that force one visual aesthetic, framework, or architectural pattern onto every repository.
4. **No arbitrary scores.** Do not introduce prompt instructions that tell the agent to output made-up percentages (e.g., "Security Score: 94/100"). Use explicit verification states: `Passed`, `Failed`, `Needs review`, `Not checked`, or `Not applicable`.

## How to Contribute

### 1. Reporting False Positives or Missed Defects

The highest-value contributions are reproducible cases where WRECK either:

- **Missed a real defect** (false negative) in an AI-generated or existing codebase.
- **Flagged a valid pattern as a defect** (false positive) or forced an inappropriate style/architecture change.
- **Failed to preserve existing working behavior** during a repair.

When opening an issue, include a minimal code snippet or fixture and the prompt used.

### 2. Improving Skill Instructions and References

We follow a **Test-Driven Documentation (RED → GREEN → REFACTOR)** workflow for skill changes:

1. **RED (Baseline failure):** Demonstrate the failure mode or rationalization in a scenario or fixture (`tests/fixtures/` and `tests/scenarios/`).
2. **GREEN (Minimal instruction change):** Keep `skills/wreck/SKILL.md` concise and focused on orchestration, rules, and routing. Put detailed domain checklists in `skills/wreck/references/*.md`.
3. **REFACTOR (Verify compliance):** Run the scenario with the updated skill and verify that the agent identifies the seeded issue, cites evidence, avoids false positives, and reports honestly.

### 3. Pull Request Checklist

Before submitting a pull request:

- [ ] State clearly what problem or failure mode the change solves.
- [ ] Keep `skills/wreck/SKILL.md` concise; place domain-specific checklists in `skills/wreck/references/`.
- [ ] Avoid duplicating rules across multiple files—link to the canonical reference instead.
- [ ] Include or update an evaluation scenario in `tests/` when changing core audit or repair behavior.
- [ ] Run `python tests/validate_skill.py` to verify skill metadata, required sections, file links, and fixture integrity.
- [ ] Ensure no real secrets, proprietary code, or unsupported compatibility claims are included.

## License

By contributing to WRECK, you agree that your contributions will be licensed under the [Apache License 2.0](LICENSE).
