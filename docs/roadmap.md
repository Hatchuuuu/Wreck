# WRECK Product Roadmap

This roadmap tracks implemented and verified capabilities against planned future work. A checkbox is marked `[x]` only when the deliverable is committed to the repository and verified by tests or evaluation runs.

---

## `v0.1.0` — Working Alpha (Completed)

- [x] **Single installable skill package (`skills/wreck/SKILL.md`)** passing Agent Skills frontmatter and structure validation.
- [x] **Core orchestration workflow (`references/operating-workflow.md`)** supporting all 5 operating modes (Existing-project audit, Audit and repair, Build without slop, Targeted review, Final quality gate).
- [x] **Audit methodology & 10-field finding contract (`references/audit-methodology.md`)** with severity (`Critical`–`Informational`), confidence (`High`–`Low`), and 7-tier risk prioritization.
- [x] **Complete domain reference library (`skills/wreck/references/`):**
  - [x] `anti-ai-slop-design.md`, `ui-ux-functionality.md`, `security-engineering.md`, `architecture-and-code-quality.md`, `testing-and-reliability.md`, `accessibility-and-performance.md`, `repair-safety.md`, and `reporting.md`.
- [x] **Standardized report templates & sample findings (`skills/wreck/assets/`):**
  - [x] `templates/audit-report.md`, `templates/repair-plan.md`, `templates/design-review.md`, `templates/release-readiness.md`, and `examples/sample-findings.md`.
- [x] **Initial controlled evaluation suite (`tests/fixtures/01`–`06`) & baseline vs. WRECK benchmark runs.**
- [x] **Deterministic package & repository CI validator (`tests/validate_skill.py` & `.github/workflows/validate.yml`).**

---

## `v0.5.0` — Feature-Complete Milestone (Completed)

- [x] **Multi-file full-stack fixture & repaired verification (`07-fullstack-api-and-ui` & `07-fullstack-api-and-ui-repaired`)** testing `2N+1` query reduction (`11` queries → `1` query via `conn.set_trace_callback`), BOLA/IDOR defense, Stored XSS escaping, and working CSV export preservation.
- [x] **Tool-unavailable scenario fixture & Mode 5 evaluation (`08-tool-unavailable-env`)** verifying strict `Not checked` honesty when Live Chromium, OWASP ZAP DAST, 50M-row PostgreSQL, and k6 load clusters are unavailable.
- [x] **Mode 3 ("Build without slop") greenfield benchmark & showcase (`09-mode3-build-without-slop`)** with `7/7` passing unit and negative tests (`blood_bank_matcher.py`).
- [x] **Genuine Before-and-After Demonstration ([docs/before-and-after.md](before-and-after.md) & `01-design-slop-repaired`)** with automated WCAG 2.2 AA/AAA contrast (`1.32:1` → `12.05:1`) and anti-slop verification tests.
- [x] **Complete standalone Example Audit Report ([skills/wreck/assets/examples/example-audit-report.md](../skills/wreck/assets/examples/example-audit-report.md)).**
- [x] **Automated cross-agent installation & link-containment smoke test (`tests/compatibility/verify_install.py` & `skills/wreck/scripts/install_skill.py`)** verifying all 9 supported coding agent ecosystems plus the universal `.agents/skills/wreck/` alias across project and global install scopes.
- [x] **Deterministic pre-audit reconnaissance helper (`skills/wreck/scripts/wreck_recon.py` & `tests/test_wreck_recon.py`)** with stack detection, Git dirty-file tracking, high-signal pattern leads, and full `[REDACTED]` secret masking.

---

## `v1.0.0` — Stable Production Release (Current Release — Completed)

- [x] **Pre-populated 10 native project agent skill directories** (`.agents/`, `.claude/`, `.codex/`, `.opencode/`, `.gemini/`, `.cursor/`, `.github/skills/`, `.windsurf/`, `.cline/`, `.roo/`) with automated CI byte-for-byte sync validation (`tests/validate_skill.py`).
- [x] **Multi-linter zero-error verification** across Meta Pyrefly (`pyrefly.toml`), Pyright (`pyrightconfig.json`), and TypeScript (`tests/tsconfig.json`).
- [x] **Bespoke forensic engineering documentation & SVG telemetry boards** (`docs/assets/*.svg`).
- [x] **Tagged `v1.0.0` stable release** verified on GitHub Actions CI.
