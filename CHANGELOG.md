# Changelog

All notable changes to WRECK will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [0.1.0] - 2026-11-16

### Added

- **Single installable Agent Skill (`skills/wreck/SKILL.md`)** implementing the five core WRECK capabilities: Detect, Challenge, Repair, Prevent, and Verify.
- **Operating modes:** Existing-project audit, Audit and repair, Build without slop, Targeted review, and Final quality gate.
- **Domain reference library (`skills/wreck/references/`):**
  - `operating-workflow.md` — Reconnaissance, baseline checks, routing, and incremental change execution.
  - `audit-methodology.md` — Severity (`Critical` to `Informational`), confidence (`High`, `Medium`, `Low`), `WRECK-<DOM>-<NNN>` schema, and priority order.
  - `anti-ai-slop-design.md` — Context-aware visual hierarchy, typography, spacing, color, motion, and anti-slop pattern detection.
  - `ui-ux-functionality.md` — End-to-end user workflow inspection, dead-control detection, form validation, and state coverage.
  - `security-engineering.md` — OWASP Top 10:2025 and OWASP ASVS 5.0.0-aligned security review and safe remediation guidance.
  - `architecture-and-code-quality.md` — Module boundaries, coupling, data integrity, error handling, and anti-overengineering rules.
  - `testing-and-reliability.md` — Meaningful assertions, negative/authorization tests, regression tests, and anti-mocking-away-behavior rules.
  - `accessibility-and-performance.md` — WCAG 2.2 AA baseline checks and evidence-driven performance analysis.
  - `repair-safety.md` — Safe-by-default repair boundaries, untrusted content handling, secret redaction, and approval gates.
  - `reporting.md` — Explicit verification states (`Passed`, `Failed`, `Needs review`, `Not checked`, `Not applicable`) and anti-arbitrary-score rules.
- **Report templates and examples (`skills/wreck/assets/`):**
  - `templates/audit-report.md`, `templates/repair-plan.md`, `templates/design-review.md`, `templates/release-readiness.md`, and `examples/sample-findings.md`.
- **Evaluation suite (`tests/`):**
  - Controlled fixtures covering design slop, dead UX/fake functionality, security vulnerabilities, poor architecture, mixed-quality code preservation, adversarial prompt injection, and tool-unavailable scenarios.
  - Expected findings, scenario prompts, baseline vs. WRECK evaluation runs, and deterministic package validator (`tests/validate_skill.py`).
- **Project documentation (`docs/`) and GitHub governance (`.github/`):**
  - `docs/methodology.md`, `docs/compatibility.md`, `docs/evaluation.md`, `docs/roadmap.md`, and CI validation workflow.
