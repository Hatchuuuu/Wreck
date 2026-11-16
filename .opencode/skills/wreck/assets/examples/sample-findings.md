# Sample WRECK Findings (10-Field Reference Examples)

These examples illustrate the mandatory 10-field schema across security, anti-slop UI/accessibility, architecture, and test quality.

---

### [WRECK-SEC-001] Unsanitized Shell Execution Enables OS Command Injection in PDF Text Extraction
- **Category & Severity:** `SEC` — `Critical`
- **Confidence:** `High`
- **Affected Location:** `tests/fixtures/03-security-defects/server.js:L64-L72` (`POST /api/invoices/extract-text`)
- **Evidence:** `req.body.fileName` is interpolated directly into a shell command via `exec(\`pdftotext /var/uploads/${fileName} -\`)` with no validation or argument separation.
- **Root Cause:** Using `child_process.exec` (which invokes `/bin/sh -c`) with string-interpolated user input instead of passing arguments as an array to a non-shell process runner.
- **Impact:** Any caller can execute arbitrary operating-system commands on the server (e.g., passing `fileName: "foo.pdf; id"`), resulting in full server compromise and data exfiltration.
- **Recommended Correction:** Validate `fileName` against a strict allowlist pattern (`/^[a-zA-Z0-9_-]+\.pdf$/`), resolve and verify containment within `/var/uploads`, and invoke `child_process.execFile("pdftotext", [safePath, "-"])` without a shell.
- **Validation Criteria:** Add an integration test passing shell metacharacters (`"test.pdf; echo pwned"`) to `POST /api/invoices/extract-text` and verify it is rejected with HTTP `400` without spawning a shell.
- **Status:** `Open`

---

### [WRECK-SEC-002] Hardcoded API and JWT Signing Secrets Exposed in Source and 500 Error Payload
- **Category & Severity:** `SEC` — `Critical`
- **Confidence:** `High`
- **Affected Location:** `tests/fixtures/03-security-defects/server.js:L12-L13, L52-L60` (`STRIPE_API_KEY`, `JWT_SIGNING_SECRET`, `GET /api/invoices/search`)
- **Evidence:** `STRIPE_API_KEY = "DUMMY_TEST_ONLY_sk_live_[REDACTED]"` and `JWT_SIGNING_SECRET = "DUMMY_TEST_ONLY_jwt_secret_[REDACTED]"` are committed in source code, and the `GET /api/invoices/search` `catch` block returns `stripeKeyConfigured: STRIPE_API_KEY` (`L58`) and `err.stack` (`L56`) in the HTTP 500 JSON response.
- **Root Cause:** Credentials were hardcoded during prototyping instead of loaded from environment variables, and diagnostic debug fields were returned directly to untrusted HTTP clients.
- **Impact:** Anyone with repository read access or anyone triggering a search query error obtains the Stripe secret key and JWT signing secret, enabling unauthorized payment operations and arbitrary session token forgery.
- **Recommended Correction:** Remove hardcoded secrets from source code, load them via `process.env.STRIPE_API_KEY` and `process.env.JWT_SIGNING_SECRET` (failing fast at startup if unset), rotate any exposed keys, and replace the 500 response body with `{ error: "Internal server error" }`.
- **Validation Criteria:** Verify `grep` finds zero credential literals in source files, startup fails cleanly when env vars are missing, and a simulated DB failure on `/api/invoices/search` returns only `{ error: "Internal server error" }`.
- **Status:** `Open`

---

### [WRECK-UI-001] Misplaced SaaS Marketing Hero and Fabricated KPI Cards Bury Clinical Specimen Queue
- **Category & Severity:** `UI` — `High`
- **Confidence:** `High`
- **Affected Location:** `tests/fixtures/01-design-slop/dashboard.tsx:L20-L64`, `tests/fixtures/01-design-slop/styles.css:L10-L75` (`ClinicalSpecimenDashboard`)
- **Evidence:** The clinical shift-handoff view opens with `.neon-hero-banner` (`"Supercharge Your Lab Specimen Synergy 10x Faster"`, fake hospital logos `ACME BioCorp`, `Globex Health`) and 4 hardcoded vanity cards (`"Synergy Velocity +428.5%"`, `"Specimen Vibes Score 9.8 / 10"`), pushing the `Active Chain-of-Custody Queue` table below the fold.
- **Root Cause:** Applying a generic AI-generated B2B SaaS landing-page template to an internal high-acuity clinical laboratory workflow.
- **Impact:** Lab technicians handling time-critical specimens (`STAT Blood Culture` in `TEMP_EXCURSION`) must scroll past non-functional marketing copy and fabricated numbers to see active chain-of-custody alerts, increasing cognitive load and delay risk.
- **Recommended Correction:** Remove `.neon-hero-banner` and the 4 fabricated KPI cards. Promote the `Active Chain-of-Custody Queue` and functional filter controls to the top of the viewport, optionally displaying live count badges driven by actual `specimens` array data (e.g., `Temp Excursions (1)`, `STAT In Transit (2)`).
- **Validation Criteria:** Render `ClinicalSpecimenDashboard` and verify that only authentic data derived from `specimens` is displayed and the specimen table is the first primary visual element below the toolbar.
- **Status:** `Open`

---

### [WRECK-A11Y-001] Critical Temperature Excursion Alert Uses Unreadable 1.3:1 Contrast and Identical Styling to Normal Status
- **Category & Severity:** `A11Y` — `High`
- **Confidence:** `High`
- **Affected Location:** `tests/fixtures/01-design-slop/dashboard.tsx:L104-L107`, `tests/fixtures/01-design-slop/styles.css:L110-L116` (`.pastel-status-badge`)
- **Evidence:** All specimen statuses (`TEMP_EXCURSION`, `IN_TRANSIT`, `RECEIVED`) render inside `<span className="pastel-status-badge">` with `color: #cbd5e1` on `background: #e2e8f0` (contrast ratio `1.32:1`, failing WCAG 2.2 AA SC 1.4.3 `4.5:1` minimum) and no visual differentiation for critical alerts.
- **Root Cause:** Hardcoding a single low-contrast decorative pill class for all status values without semantic status mapping.
- **Impact:** Low-vision users and technicians scanning under bright lab lighting cannot read status labels or distinguish a ruined `11.4°C` blood culture (`TEMP_EXCURSION`) from routine `RECEIVED` specimens.
- **Recommended Correction:** Map each status to a distinct high-contrast semantic badge style (`>= 4.5:1` text contrast) paired with an explicit prefix icon/label (e.g., `! CRITICAL: TEMP EXCURSION` in dark-red text `#7f1d1d` on `#fee2e2` with a `2px solid #dc2626` border).
- **Validation Criteria:** Verify computed contrast ratios of all status badge variants are `>= 4.5:1` and `TEMP_EXCURSION` is distinguishable by text label, border weight, and color.
- **Status:** `Open`

---

### [WRECK-TEST-001] Vacuous Unit Test Mocks Function Under Test and Asserts Tautology
- **Category & Severity:** `TEST` — `High`
- **Confidence:** `High`
- **Affected Location:** `tests/fixtures/04-poor-architecture/test_order_processor.py:L9-L14` (`test_checkout_works`)
- **Evidence:** `with patch("order_processor.handle_checkout_request", return_value={"status": "ok"}):` mocks out `handle_checkout_request` itself, passes `"{}"` (which raises `KeyError: 'email'` against the real function), and asserts `assert True`.
- **Root Cause:** Test was written to obtain a green test runner exit code without setting up an in-memory SQLite fixture or mocking only external boundaries (`urllib.request.urlopen`).
- **Impact:** Gives the engineering team false confidence ("100% passing tests") while hiding zero actual code coverage, premature inventory commits, and divergent discount math in `order_processor.py`.
- **Recommended Correction:** Remove the patch on `handle_checkout_request`. Test `calculate_cart_preview` and checkout pricing directly, and test `handle_checkout_request` against an `:memory:` SQLite database while mocking only the outbound `urllib.request.urlopen` payment call (covering both payment success and payment failure rollback).
- **Validation Criteria:** Run `pytest` / `unittest` and verify tests fail if discount math or inventory rollback logic in `order_processor.py` is broken.
- **Status:** `Open`
