# WRECK Prioritized Repair Plan

- **Target Scope:** `<paths or workflows>`
- **Baseline Test Command:** `<command and baseline status>`
- **Uncommitted User Work to Preserve:** `<files from git status/diff that must not be touched>`

---

## 1. Repair Batch Ordering

Repairs are grouped into small, reversible batches ordered by risk and dependency.

### Batch 1 — Critical Security & Data Integrity
| Finding ID | Target File(s) | Planned Minimal Change | Approval Required? | Verification Test |
|---|---|---|---|---|
| `WRECK-SEC-001` | `<file:lines>` | `<minimal change>` | `<No / Yes (reason)>` | `<test case>` |

### Batch 2 — Core User Workflows & Functional Completeness
| Finding ID | Target File(s) | Planned Minimal Change | Approval Required? | Verification Test |
|---|---|---|---|---|
| `WRECK-UX-001` | `<file:lines>` | `<minimal change>` | `<No>` | `<test case>` |

### Batch 3 — Architecture, Reliability & Test Coverage
| Finding ID | Target File(s) | Planned Minimal Change | Approval Required? | Verification Test |
|---|---|---|---|---|
| `WRECK-ARCH-001` | `<file:lines>` | `<minimal change>` | `<No>` | `<test case>` |

### Batch 4 — Accessibility, Domain-Fit UI & Performance
| Finding ID | Target File(s) | Planned Minimal Change | Approval Required? | Verification Test |
|---|---|---|---|---|
| `WRECK-A11Y-001` | `<file:lines>` | `<minimal change>` | `<No>` | `<test case>` |

---

## 2. High-Risk / Approval-Gated Actions

- `<List any destructive, schema-altering, credential-rotating, or production-affecting actions paused for explicit user authorization, or state "None".>`

---

## 3. Post-Repair Verification Checklist

- [ ] All baseline passing tests continue to pass (zero regressions).
- [ ] New regression tests added and passing for each repaired finding.
- [ ] `git diff` reviewed to confirm zero edits to unrelated user files.
- [ ] Unchecked runtime/browser items explicitly documented.
