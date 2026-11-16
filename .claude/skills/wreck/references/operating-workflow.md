# Operating Workflow Reference

Canonical step-by-step operating workflow for `wreck` across its five operating modes.

---

## 1. Mode Selection Rules

Infer the mode from the user's prompt without forcing a multi-step questionnaire:

1. **Mode 1 — Existing-Project Audit (Default for review requests):**
   - Triggered when the user asks to "audit", "review", "inspect", "find issues", or "WRECK this project" without explicitly authorizing code edits.
   - **Rule:** Do not modify any repository files. Produce a prioritized findings report.
2. **Mode 2 — Audit and Repair:**
   - Triggered when the user asks to "audit and fix", "repair", "fix the broken workflows", or "WRECK and clean up".
   - **Rule:** Complete reconnaissance, baseline checks, and audit findings first; then execute minimal, reversible repairs in dependency order and verify each repair group.
3. **Mode 3 — Build Without Slop (New Project / New Feature Guardrails):**
   - Triggered when creating a new project, page, API, or feature from scratch.
   - **Rule:** Follow Section 3 below to establish product context, design tokens, architecture boundaries, security controls, and vertical-slice verification before writing bulk code.
4. **Mode 4 — Targeted Review:**
   - Triggered when the user scopes the request to one domain (e.g., "UI/UX review", "Security audit of auth", "Database schema check").
   - **Rule:** Load only the relevant domain references and keep findings scoped to the requested area (escalating only `Critical` security/data-loss issues discovered incidentally).
5. **Mode 5 — Final Quality Gate:**
   - Triggered before shipping or cutting a release ("Release readiness", "Can we ship this?", "Final WRECK gate").
   - **Rule:** Verify all release criteria and output `assets/templates/release-readiness.md`.

---

## 2. Standard 13-Step Execution Loop (Modes 1, 2, 4, 5)

### Phase A: Reconnaissance & Baseline (Mandatory Before Any Findings or Edits)

1. **Restate Scope & Constraints:** State the active operating mode, target directories/workflows, and user constraints.
2. **Inspect Repository Structure:** Check manifests (`package.json`, `pyproject.toml`, `Cargo.toml`, `go.mod`, etc.), lockfiles, framework config, and directory layout. Follow the repository's actual stack—never impose an unrelated framework.
3. **Inspect Git State:** Run `git status` and `git diff` (where Git is available) to identify uncommitted user work. Record modified or untracked files so they are never overwritten or reverted.
4. **Identify Tooling:** Check which test runners, linters, typecheckers, build scripts, and browser/accessibility tools exist in the workspace.
5. **Establish Baseline:** Run relevant existing checks (unit tests, typecheck, lint, build).
   - Record pre-existing failures verbatim.
   - Inspect existing test files to confirm whether passing tests actually exercise the code or merely mock the unit under test.
6. **Map Key Workflows & Roles:** Trace primary user journeys and privilege boundaries (unauthenticated visitor, standard user, tenant admin, system operator) from entry point to persistence.

### Phase B: Audit & Challenge

7. **Domain Review:** Inspect each applicable quality domain using the loaded reference guides.
8. **Prioritize & Format Findings:** Record every finding using the 10-field `WRECK-<DOM>-<NNN>` schema (`references/audit-methodology.md`), ordered strictly by risk priority.

### Phase C: Safe Repair & Verification (Mode 2 Only)

9. **Plan Changes by Risk & Dependency:** Group fixes into small, coherent batches (e.g., Batch 1: Critical security & data integrity; Batch 2: Broken functional workflows; Batch 3: Accessibility & UI hierarchy). Pause for user approval if any change crosses a high-risk boundary (`references/repair-safety.md`).
10. **Implement Minimal Changes:** Edit only the lines and files necessary to fix the root cause. Do not reformat unrelated files or rewrite working architectures.
11. **Incremental Verification:** Run targeted unit/integration tests after each change batch, and write regression tests proving each repaired defect cannot silently return.
12. **Final Diff & Regression Check:** Run the full baseline test suite and inspect `git diff` to confirm zero unintended edits or regressions.
13. **Final Report:** Output the structured report (`references/reporting.md`) distinguishing `Passed`, `Failed`, `Needs review`, `Not checked`, and `Not applicable`.

---

## 3. New-Project Guardrails Workflow (Mode 3: Build Without Slop)

When building new features or bootstrapping a project:

1. **Product & User Context:** Identify the product purpose, target user personas, primary operational environment (e.g., high-density clinical workstation vs. consumer mobile storefront), and core workflows.
2. **Stack & Constraint Alignment:** Use the existing repository stack, or if empty, recommend a minimal, well-supported stack with explicit trade-offs.
3. **Design Direction & Tokens:** Define semantic color roles, typography scale, spacing scale, and state styles (`loading`, `empty`, `error`, `disabled`, `focus-visible`) fitted to the product before building components.
4. **Architecture & Data Ownership:** Define clear boundaries between UI/transport, domain logic, and persistence/external gateways. Enforce database constraints and transaction boundaries early.
5. **Security & Privacy by Default:** Define authentication, server-side object authorization (ownership checks), input schema validation, and secret configuration before exposing routes.
6. **Vertical-Slice Delivery:** Implement one complete workflow at a time (UI → validation → domain logic → persistence → error states → tests) rather than generating dozens of half-wired screens.
7. **Visual & Behavioral Verification:** Run tests and, when browser tools are available, inspect rendered layouts across desktop/mobile breakpoints and verify keyboard navigation.
8. **Decision Log:** Record key architectural decisions, trade-offs, and any unverified assumptions in the final report.
