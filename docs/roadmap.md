# WRECK Product Roadmap

This roadmap tracks implemented and verified capabilities against planned future work. A checkbox is marked `[x]` only when the deliverable is committed to the repository and verified by tests or evaluation runs.

---

## `v0.1.0` — Working Alpha (Current Release)

- [x] **Single installable skill package (`skills/wreck/SKILL.md`)** passing Agent Skills frontmatter and structure validation.
- [x] **Core orchestration workflow (`references/operating-workflow.md`)** supporting all 5 operating modes (Existing-project audit, Audit and repair, Build without slop, Targeted review, Final quality gate).
- [x] **Audit methodology & 10-field finding contract (`references/audit-methodology.md`)** with severity (`Critical`–`Informational`), confidence (`High`–`Low`), and 7-tier risk prioritization.
- [x] **Complete domain reference library (`skills/wreck/references/`):**
  - [x] `anti-ai-slop-design.md` (Context-aware visual hierarchy, typography, tokens, authenticity)
  - [x] `ui-ux-functionality.md` (End-to-end control tracing, form lifecycle, 5-state UI matrix)
  - [x] `security-engineering.md` (OWASP Top 10:2025 & ASVS 5.0.0 baseline, secret redaction)
  - [x] `architecture-and-code-quality.md` (Transaction safety, domain invariants, anti-overengineering)
  - [x] `testing-and-reliability.md` (Vacuous test detection, negative/regression testing)
  - [x] `accessibility-and-performance.md` (WCAG 2.2 AA baseline, evidence-driven performance)
  - [x] `repair-safety.md` (Approval gates, untrusted content defense, user work preservation)
  - [x] `reporting.md` (5-state verification model, prohibition on arbitrary percentage scores)
- [x] **Standardized report templates & sample findings (`skills/wreck/assets/`):**
  - [x] `templates/audit-report.md`, `templates/repair-plan.md`, `templates/design-review.md`, `templates/release-readiness.md`, and `examples/sample-findings.md`.
- [x] **Controlled evaluation suite (`tests/`) & baseline vs. WRECK benchmark runs:**
  - [x] 6 defective fixtures (`01-design-slop` through `06-adversarial-prompt-injection`), scenario prompts, expected findings, and recorded RED/GREEN evaluation runs.
- [x] **Deterministic package & repository CI validator (`tests/validate_skill.py` & `.github/workflows/validate.yml`).**

---

## `v0.5.0` — Cross-Agent Compatibility & Expanded Benchmarks (Planned)

- [ ] **Live installation & workflow verification runs** recorded on OpenAI Codex, Claude Code, and Cursor (`docs/compatibility.md`).
- [ ] **Multi-file full-stack fixture** combining a live frontend + backend + database migration scenario for end-to-end browser verification testing.
- [ ] **Mode 3 ("Build without slop") benchmark evaluation** measuring greenfield feature generation with and without WRECK.
- [ ] **Multi-run stochastic stability tracking** across different host models (3–5 repetitions per scenario).

---

## `v1.0.0` — Stable Public Release (Planned)

- [ ] All advertised coding agents verified with documented installation and workflow logs.
- [ ] Community-contributed false-positive and missed-defect regression fixtures integrated into `tests/fixtures/`.
- [ ] Before/after visual walkthrough demonstration in `README.md`.
- [ ] Tagged `v1.0.0` release with complete changelog and signed release notes.
