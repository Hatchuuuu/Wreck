# Audit Methodology Reference

Defines WRECK's severity model, confidence levels, 10-field finding contract, domain codes, and risk prioritization rules.

---

## 1. Severity Levels

Base severity on **real-world impact** and **exploitability / likelihood**—never on dramatic phrasing.

| Severity | Definition | Required Action |
|---|---|---|
| **Critical** | Confirmed severe security vulnerability (RCE, SQLi, auth bypass, secret exposure), irreversible data corruption/loss, patient/financial safety hazard, or complete release blocker. | Escalate at top of report. Seek approval before high-risk production or schema mutations. |
| **High** | Major authorization flaw (BOLA/IDOR), broken core user workflow, silent failure that drops user data, vacuous test suite hiding broken critical logic, or severe WCAG barrier blocking task completion. | Prioritize in first repair batch; require regression test. |
| **Medium** | Meaningful usability friction, partial workflow failure, missing error/loading/empty state, architectural coupling harming maintainability, or demonstrated performance bottleneck. | Schedule after Critical/High issues are resolved. |
| **Low** | Minor visual inconsistency, localized code duplication, non-critical naming/typing weakness, or edge-case polish defect. | Fix opportunistically if in scope; do not block release. |
| **Informational** | Architectural trade-off, defense-in-depth suggestion, or unconfirmed observation that is not necessarily a defect. | Document clearly as optional context. |

---

## 2. Confidence Levels

Never present an unverified assumption as a confirmed vulnerability or defect.

- **High:** Directly reproduced via test/runtime execution, or confirmed unambiguously by source code and configuration inspection (e.g., string-concatenated SQL query, `onClick={() => {}}` no-op handler, or hardcoded credential).
- **Medium:** Strong source evidence exists, but full confirmation depends on an external factor not directly observable (e.g., whether an upstream reverse proxy strips a header or enforces rate limiting). State the assumption explicitly.
- **Low:** Plausible risk or hypothesis requiring runtime profiling, live infrastructure access, or domain clarification. Must be marked `Status: Needs review` (or `Not verified`) and never counted as a confirmed failure.

---

## 3. Domain Prefix Codes

Use stable, sequential IDs formatted as `WRECK-<DOM>-<NNN>`:

| Code | Domain |
|---|---|
| `WRECK-SEC` | Security engineering, authentication, authorization, secrets, cryptography, supply chain |
| `WRECK-UX` | User workflows, interaction completeness, form lifecycle, navigation, error/empty/loading states |
| `WRECK-UI` | Visual hierarchy, typography, spacing, color roles, anti-AI-slop design, domain fit |
| `WRECK-A11Y` | Accessibility (WCAG 2.2 AA), keyboard navigation, focus states, semantics, contrast, reduced motion |
| `WRECK-ARCH` | Module boundaries, coupling, data integrity, transaction safety, API contracts |
| `WRECK-CODE` | Readability, type safety, error handling, dead code, configuration hygiene |
| `WRECK-FUNC` | Core business logic correctness, calculation accuracy, CRUD persistence |
| `WRECK-TEST` | Test coverage, vacuous/mocked-out tests, missing negative/regression tests |
| `WRECK-PERF` | Query efficiency (N+1), rendering bottlenecks, bundle/asset bloat, unbounded I/O |

---

## 4. Mandatory 10-Field Finding Schema

Every finding in a WRECK report **must** include all 10 fields in this exact order:

1. **ID & Title:** `### [WRECK-<DOM>-<NNN>] <Specific, Actionable Title>`
2. **Category & Severity:** `<Domain> — <Critical | High | Medium | Low | Informational>`
3. **Confidence:** `<High | Medium | Low>`
4. **Affected Location:** File path(s) with exact line range(s) (`path/to/file.ext:L10-L25`), component name, route, or user workflow.
5. **Evidence:** Concrete proof from source, test output, or runtime behavior. **Always redact secret values as `[REDACTED]`.**
6. **Root Cause:** Why the defect occurs (the underlying code, design, or architectural flaw—not just the symptom).
7. **Impact:** Who or what is harmed (security exposure, data loss, blocked user task, regulatory/accessibility barrier, maintenance hazard).
8. **Recommended Correction:** The smallest safe, stack-appropriate change that resolves the root cause.
9. **Validation Criteria:** Exact automated test, command, or manual verification check required to prove the fix works.
10. **Status:** `<Open | Planned | Fixed | Partially fixed | Accepted risk | Not verified>`

---

## 5. Default Risk Prioritization Order

Order findings and repair batches using this hierarchy (adapted to project context):

1. **Tier 1 — Critical Security & Data Loss:** RCE, SQL/command injection, exposed credentials, destructive data loss, Premature DB commits without rollback.
2. **Tier 2 — Access Control, Privacy & Data Integrity:** Broken Object Level Authorization (BOLA/IDOR), missing authentication, cleartext password/PII logging, divergent financial/pricing calculations.
3. **Tier 3 — Broken Core Workflows & Fake Functionality:** Dead primary action buttons, fake event handlers (`console.log`/`alert` with no state/API effect), forms that lock or drop user input.
4. **Tier 4 — Architecture, Reliability & Vacuous Tests:** False-positive tests that mock the unit under test, unhandled async rejections, unbounded network calls inside DB transactions.
5. **Tier 5 — Accessibility & Domain-Fit UX:** WCAG 2.2 AA contrast failures on critical statuses, missing keyboard access/focus indicators, seizure/distraction animations without `prefers-reduced-motion`, marketing fluff burying operational tools.
6. **Tier 6 — Demonstrated Performance Issues:** Confirmed N+1 queries, unindexed large scans, blocking main-thread renders.
7. **Tier 7 — Visual Polish & Low-Impact Consistency:** Minor spacing/radius alignment, non-critical naming cleanup.

**Rule:** Never prioritize decorative CSS polish (Tier 7) ahead of security, data integrity, or broken user workflows (Tiers 1–3).
