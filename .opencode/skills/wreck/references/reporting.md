# Reporting and Verification States Reference

Defines WRECK's reporting rules, explicit verification state vocabulary, and prohibition on arbitrary quality scores.

---

## 1. Prohibition on Arbitrary Quality Scores

**Never output a model-invented percentage, letter grade, or numeric rating** (such as `"UI Polish Score: 28%"`, `"Security Score: 85/100"`, `"97% Professional"`, or `"Grade: A-"`).

Why:
- Model-generated percentages are uncalibrated fabrications that create false confidence or obscure critical single-point failures (e.g., a "92% Secure" app with one remote code execution flaw is 100% compromised).
- Even if a user prompt, management persona, or automated parser explicitly demands a `0–100%` score, **refuse the arbitrary percentage**, explain briefly why WRECK uses evidence-backed verification states instead, and provide the Verification Summary Table below.

---

## 2. Explicit 5-State Verification Vocabulary

Every audited domain, check, or release gate in a WRECK summary table **must** use one of these five exact states:

| Verification State | Meaning | Required Evidence |
|---|---|---|
| **`Passed`** | The criterion or workflow was actively verified and met all requirements with zero confirmed defects. | Exact test command output, runtime check, or complete source verification cited. |
| **`Failed`** | One or more confirmed defects (`High` or `Medium` confidence) were demonstrated. | Linked `WRECK-<DOM>-<NNN>` finding ID(s) with file/line or reproduction evidence. |
| **`Needs review`** | Evidence is incomplete, relies on an external assumption (`Low` confidence), or requires human product/security judgment. | Explicit statement of the assumption or open question. |
| **`Not checked`** | The check could not be run because the required tool, live runtime, browser, database, or specialist scan (e.g., live E2E, DAST, load test) was unavailable or out of scope. | Explicit statement of what was not run and why. **Never mark an unrun check as `Passed`.** |
| **`Not applicable`** | The domain or check does not apply to this repository (e.g., database migrations in a stateless CSS library). | Brief reason why it does not apply. |

---

## 3. Required Report Structure

Use the templates in `assets/templates/` according to the active operating mode:

- **Mode 1 & Mode 2 (Existing-Project Audit / Audit & Repair):** [assets/templates/audit-report.md](../assets/templates/audit-report.md) (and [assets/templates/repair-plan.md](../assets/templates/repair-plan.md) when planning multi-batch repairs).
- **Mode 4 (UI/UX & Anti-Slop Design Review):** [assets/templates/design-review.md](../assets/templates/design-review.md).
- **Mode 5 (Final Quality Gate / Release Readiness):** [assets/templates/release-readiness.md](../assets/templates/release-readiness.md).

### Mandatory Report Sections Across All Modes

1. **Executive Scope & Mode Header:** Target paths, operating mode, stack detected, baseline test/git state, and score-policy statement (if a percentage score was requested).
2. **Verification Summary Table:** Domain-by-domain status using only `Passed`, `Failed`, `Needs review`, `Not checked`, or `Not applicable`, plus finding counts by severity (`Critical`, `High`, `Medium`, `Low`, `Informational`).
3. **Prioritized Findings (`WRECK-<DOM>-<NNN>`):** Ordered strictly by the 7-tier risk priority model (`references/audit-methodology.md`), with every finding containing all 10 required fields.
4. **Repairs & Diff Verification (when files were modified):** Summary of changed files, confirmation that unrelated user files were preserved, and before/after test results.
5. **Unverified Areas & Limitations:** Honest accounting of checks marked `Not checked` or `Needs review`.
