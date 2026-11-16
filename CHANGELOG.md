# Changelog

All notable changes to WRECK will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [1.0.0] - 2026-11-16

### Added

- **Pre-Populated Multi-Agent Skill Mirrors & CI Byte-Sync Guard (`tests/validate_skill.py`):**
  - Pre-populated all 10 native project agent directories (`.agents/skills/wreck/`, `.claude/skills/wreck/`, `.codex/skills/wreck/`, `.opencode/skills/wreck/`, `.gemini/skills/wreck/`, `.cursor/skills/wreck/`, `.github/skills/wreck/`, `.windsurf/skills/wreck/`, `.cline/skills/wreck/`, `.roo/skills/wreck/`) with automated CI byte-for-byte parity verification against `skills/wreck/`.
- **Forensic Engineering Visual Identity & Telemetry Boards (`docs/assets/*.svg` & `README.md`):**
  - Added `wreck-hero.svg` and redesigned all technical schematic boards (`card-release-overview.svg`, `card-agents.svg`, `card-benchmarks.svg`, `card-workflow.svg`, `card-before-after.svg`, `card-domains.svg`, `hero-cta-pills.svg`, `wreck-logo.svg`).
- **Workspace Typecheck & Language Server Configurations (`pyrefly.toml`, `pyrightconfig.json`, `tests/tsconfig.json`).**

## [0.5.0] - 2026-11-16

### Added

- **Before & After Demonstration (`docs/before-and-after.md` & `tests/fixtures/01-design-slop-repaired/`):**
  - Complete repaired Clinical Specimen Dashboard implementation and automated verification suite (`test_repaired_design.py`) proving WCAG 2.2 AA/AAA contrast improvement (`1.32:1` → `8.94:1`), removal of fabricated KPIs/logos, `:focus-visible` outlines, `tabular-nums`, and `@media (prefers-reduced-motion: reduce)`.
- **Full-Stack Performance, Security & Preservation Fixture (`07-fullstack-api-and-ui` & `07-fullstack-api-and-ui-repaired`):**
  - Added Scenario S7 and repaired test suite (`test_service.py`) using `sqlite3.Connection.set_trace_callback` to prove `2N+1` queries are reduced to `1` `SELECT` query while enforcing BOLA/IDOR ownership, escaping Stored XSS, wiring accessible HTML controls, and preserving `export_project_summary_csv`.
- **Tool-Unavailable Release Gate Scenario (`08-tool-unavailable-env`):**
  - Added Scenario S8 (`release_candidate.py` & `RELEASE_CHECKLIST.md`) evaluating strict `Not checked` verification honesty for unexecuted browser reflow, DAST, 50M-row PostgreSQL, and k6 load checks alongside local `Decimal` fee-rounding defect detection.
- **Mode 3 ("Build Without Slop") Greenfield Showcase (`09-mode3-build-without-slop`):**
  - Added `blood_bank_matcher.py` and `test_blood_bank_matcher.py` (`7/7` unit tests passing) demonstrating Mode 3 guardrails and refusal of fabricated `"99.9% AI Synergy Score"` headers and floating-point clinical volume math.
- **Standalone Example Audit Report (`skills/wreck/assets/examples/example-audit-report.md`).**
- **Deterministic Pre-Audit Reconnaissance Helper (`skills/wreck/scripts/wreck_recon.py` & `tests/test_wreck_recon.py`):**
  - Fast read-only workspace reconnaissance generating stack fingerprints, dirty Git file lists, and redacted domain leads (`SEC`, `UX`, `UI`, `A11Y`, `CODE`, `TEST`) with `--max-leads` and `--json` support.
- **Zero-Dependency Multi-Agent Installer & Cross-Agent Verification (`skills/wreck/scripts/install_skill.py` & `tests/compatibility/verify_install.py`):**
  - Automated project- and global-scope installation and link-containment verification across Claude Code, OpenAI Codex, OpenCode, Gemini CLI, Antigravity, Cursor, GitHub Copilot, Windsurf, Cline, and Roo Code (plus the shared `.agents/skills/wreck/` alias).
- **Stage 2 Evaluation Log (`tests/evaluation-runs/stage2-mode2-mode3-s8.md`).**

## [0.1.0] - 2026-11-16

### Added

- **Single installable Agent Skill (`skills/wreck/SKILL.md`)** implementing the five core WRECK capabilities: Detect, Challenge, Repair, Prevent, and Verify.
- **Operating modes:** Existing-project audit, Audit and repair, Build without slop, Targeted review, and Final quality gate.
- **Domain reference library (`skills/wreck/references/`):**
  - `operating-workflow.md`, `audit-methodology.md`, `anti-ai-slop-design.md`, `ui-ux-functionality.md`, `security-engineering.md`, `architecture-and-code-quality.md`, `testing-and-reliability.md`, `accessibility-and-performance.md`, `repair-safety.md`, and `reporting.md`.
- **Report templates and examples (`skills/wreck/assets/`):**
  - `templates/audit-report.md`, `templates/repair-plan.md`, `templates/design-review.md`, `templates/release-readiness.md`, and `examples/sample-findings.md`.
- **Initial Evaluation suite (`tests/fixtures/01`–`06`), RED/GREEN evaluation runs, and deterministic validator (`tests/validate_skill.py`).**
