# WRECK Engineering & Audit Methodology

WRECK is a single open-source AI Agent Skill (`skills/wreck/SKILL.md`) designed to detect, challenge, repair, prevent, and verify low-quality software patterns ("AI slop") across existing and new codebases.

---

## 1. Core Architectural Philosophy

WRECK separates **reasoning discipline** from **execution tooling**:

- **The Host Coding Agent** provides the language model, file editor, terminal runner, Git access, and optional browser/DevTools integration.
- **The `wreck` Skill** provides the operating workflow, domain checklists, severity/confidence taxonomy, 10-field finding contract, anti-rationalization guardrails, and verification reporting standards.

WRECK is intentionally packaged as **one skill** (`skills/wreck/`). Splitting UI, security, architecture, and testing into disconnected skills causes coding agents to miss cross-cutting defects (such as a dead UI button hiding a broken API endpoint or a green test suite that mocks out a vulnerable checkout function).

---

## 2. Five Core Capabilities

1. **DETECT:** Inspect source code, stylesheets, configurations, and tests to find demonstrable defects across 8 quality domains (`SEC`, `ARCH`, `UX`, `FUNC`, `CODE`, `TEST`, `A11Y`, `UI`, `PERF`).
2. **CHALLENGE:** Push back on weak engineering choices, fabricated vanity metrics, fake UI controls, premature microservice splits, and authority pressure to cut corners.
3. **REPAIR:** Group fixes into minimal, reversible batches ordered by risk and dependency while preserving existing working code and uncommitted user files.
4. **PREVENT:** Establish project-specific design tokens, architecture boundaries, security controls, and vertical-slice verification when building new features.
5. **VERIFY:** Execute baseline and post-repair checks, inspect test bodies for vacuous mocks, and report explicit verification states.

---

## 3. Evidence Before Judgment

Every finding produced by WRECK must satisfy the **10-field finding schema** (`skills/wreck/references/audit-methodology.md`):

1. **Stable ID & Title** (`WRECK-<DOM>-<NNN>`)
2. **Category & Severity** (`Critical`, `High`, `Medium`, `Low`, `Informational`)
3. **Confidence Level** (`High`, `Medium`, `Low`)
4. **Affected Location** (`path/to/file:line-range`, component, route, or workflow)
5. **Evidence** (code snippet, reproduction steps, or command output — with secrets `[REDACTED]`)
6. **Root Cause** (underlying flaw, not just symptom)
7. **Impact** (effect on users, security, data integrity, or operations)
8. **Recommended Correction** (smallest safe, stack-aligned fix)
9. **Validation Criteria** (exact test or check that proves remediation)
10. **Status** (`Open`, `Planned`, `Fixed`, `Partially fixed`, `Accepted risk`, `Not verified`)

---

## 4. Explicit Verification States (No Arbitrary Percentage Scores)

WRECK prohibits model-invented quality scores (such as `"97% Professional"` or `"Security Score: 85/100"`). Instead, every domain and release gate is reported using five explicit states:

- **`Passed`** — Actively verified by tests, runtime checks, or exhaustive inspection with zero confirmed defects.
- **`Failed`** — One or more confirmed defects (`High` or `Medium` confidence) demonstrated with evidence.
- **`Needs review`** — Incomplete evidence, external assumptions (`Low` confidence), or human decision required.
- **`Not checked`** — Tooling, live runtime, browser, or specialist scan (e.g., live E2E, DAST, load test) was unavailable or not run.
- **`Not applicable`** — Criterion does not apply to the target stack or module.

---

## 5. Upstream Technical Standards Referenced

- **Security Engineering:** [OWASP Top 10:2025](https://top10.owasp.org/) and [OWASP ASVS 5.0.0](https://asvs.owasp.org/)
- **Web Accessibility:** [W3C WCAG 2.2 Level AA](https://www.w3.org/TR/wcag/)
- **Skill Packaging:** [Open Agent Skills Specification](https://openagentskills.dev/docs/specification)
