# WRECK Final Quality Gate — Release Readiness Report

- **Release Target / Scope:** `<application, service, or branch>`
- **Review Date:** `<YYYY-MM-DD>`
- **Release Gate Verdict:** `<READY | READY WITH ACCEPTED RISKS | BLOCKED — DO NOT SHIP>`

> **Integrity Rule:** Checks that were not executed in this environment are marked **`Not checked`**. WRECK never marks unrun tests (`Live Browser E2E`, `Dynamic Penetration Test`, `Load Testing`) as `Passed` and never certifies an application as "100% secure."

---

## 1. Release Gate Matrix

| Gate Category | Verification State | Blocker Count (`Critical`/`High`) | Evidence / Command Executed |
|---|---|---:|---|
| Static Security & Secret Hygiene (`SEC`) | `<Passed \| Failed \| Needs review \| Not checked>` | 0 | `<evidence>` |
| Authentication & Authorization Controls (`SEC`) | `<State>` | 0 | `<evidence>` |
| Data Integrity & Transaction Safety (`ARCH`) | `<State>` | 0 | `<evidence>` |
| Core User Workflows & Error States (`UX`/`FUNC`) | `<State>` | 0 | `<evidence>` |
| Unit & Integration Test Suite (`TEST`) | `<State>` | 0 | `<evidence>` |
| Accessibility Baseline — WCAG 2.2 AA (`A11Y`) | `<State>` | 0 | `<evidence>` |
| Build, Lint & Type Verification (`CODE`) | `<State>` | 0 | `<evidence>` |
| Live Browser E2E Verification | `<Passed \| Failed \| Not checked>` | 0 | `<State exact browser run or mark Not checked>` |
| Dynamic Security / Penetration Testing (DAST) | `<Passed \| Failed \| Not checked>` | 0 | `<State scan output or mark Not checked>` |
| Performance & Load Verification (`PERF`) | `<Passed \| Failed \| Not checked>` | 0 | `<State benchmark output or mark Not checked>` |

---

## 2. Release-Blocking Findings (`Critical` & `High`)

*(Include full 10-field `WRECK-<DOM>-<NNN>` entries for all open blockers)*

---

## 3. Non-Blocking Findings & Accepted Risks (`Medium` & `Low`)

*(Include 10-field `WRECK-<DOM>-<NNN>` entries or summary references)*

---

## 4. Unverified Checks & Required Pre-Launch Actions

- **Unchecked Gates Requiring Execution Before Production:** `<explicit list of Not checked items>`
- **Specialist / Human Sign-Off Required:** `<security penetration test, legal/privacy review, production migration backup check>`
