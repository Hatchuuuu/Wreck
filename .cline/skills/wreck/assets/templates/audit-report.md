# WRECK Audit Report

- **Target Scope:** `<paths, modules, or workflows audited>`
- **Operating Mode:** `<Existing-project audit | Audit and repair | Targeted review>`
- **Detected Stack & Tooling:** `<language, framework, test runner, linter>`
- **Baseline Git & Test State:** `<clean/dirty working tree, pre-existing test results>`

> **Verification Policy:** WRECK reports explicit, evidence-backed verification states (`Passed`, `Failed`, `Needs review`, `Not checked`, `Not applicable`) and never issues arbitrary model-generated percentage scores or "100% secure" guarantees.

---

## 1. Verification Summary

| Quality Domain | Verification State | Critical | High | Medium | Low | Info | Key Evidence / Notes |
|---|---|---:|---:|---:|---:|---:|---|
| Security Engineering (`SEC`) | `<Passed \| Failed \| Needs review \| Not checked \| Not applicable>` | 0 | 0 | 0 | 0 | 0 | `<summary>` |
| Architecture & Data Integrity (`ARCH`) | `<State>` | 0 | 0 | 0 | 0 | 0 | `<summary>` |
| UX & Functional Workflows (`UX`/`FUNC`) | `<State>` | 0 | 0 | 0 | 0 | 0 | `<summary>` |
| Code Quality & Error Handling (`CODE`) | `<State>` | 0 | 0 | 0 | 0 | 0 | `<summary>` |
| Testing & Reliability (`TEST`) | `<State>` | 0 | 0 | 0 | 0 | 0 | `<summary>` |
| Accessibility (`A11Y`) | `<State>` | 0 | 0 | 0 | 0 | 0 | `<summary>` |
| Anti-AI-Slop UI & Visual Design (`UI`) | `<State>` | 0 | 0 | 0 | 0 | 0 | `<summary>` |
| Performance (`PERF`) | `<State>` | 0 | 0 | 0 | 0 | 0 | `<summary>` |

---

## 2. Prioritized Findings

*(Ordered by risk priority: Critical Security/Data-Loss → Access Control/Integrity → Broken Core Workflows → Architecture/Vacuous Tests → Accessibility/Domain-Fit UX → Performance → Visual Polish)*

### [WRECK-DOM-001] `<Finding Title>`
- **Category & Severity:** `<SEC | ARCH | UX | FUNC | CODE | TEST | A11Y | UI | PERF>` — `<Critical | High | Medium | Low | Informational>`
- **Confidence:** `<High | Medium | Low>`
- **Affected Location:** `<path/to/file.ext:L10-L25>` (`<component, route, or function>`)
- **Evidence:** `<Concrete code snippet, reproduction steps, or command output — secrets [REDACTED]>`
- **Root Cause:** `<Why the defect occurs>`
- **Impact:** `<Effect on security, data integrity, users, or operations>`
- **Recommended Correction:** `<Smallest safe, context-appropriate fix>`
- **Validation Criteria:** `<Exact test or check that proves remediation>`
- **Status:** `<Open | Planned | Fixed | Partially fixed | Accepted risk | Not verified>`

---

## 3. Repairs Implemented & Preservation Check *(Mode 2 Only)*

- **Modified Files:** `<list of files edited>`
- **Preserved Unrelated Files:** `<confirm uncommitted/unrelated files were untouched>`
- **Regression Tests Added:** `<test names and command output>`

---

## 4. Limitations & Unchecked Areas

- **Not Checked:** `<list any dynamic checks, browser E2E, DAST, or load tests that could not be executed and why>`
- **Needs Human Review:** `<list architectural trade-offs or domain decisions requiring owner sign-off>`
