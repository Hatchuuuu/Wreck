# Testing and Reliability Reference

Standards for evaluating existing test suites, detecting vacuous/false-positive tests, and authoring meaningful regression and negative tests.

---

## 1. The Iron Rule of Test Verification

**A green test run proves nothing until you inspect what the tests actually execute and assert.**

AI-generated projects frequently contain tests that pass 100% only because they mock out the exact function under test, swallow exceptions, or assert tautologies (`expect(true).toBe(true)`, `assert res is not None`).

---

## 2. Detecting Vacuous & False-Positive Tests (`WRECK-TEST`)

Always inspect test files for these anti-patterns:

1. **Mocking the unit under test:**
   - Example: `with patch("order_processor.handle_checkout_request", return_value={"status": "ok"}):` followed by calling `handle_checkout_request()`. This tests `unittest.mock`, not the application code (0% real coverage).
2. **Tautological or existence-only assertions:**
   - Asserting only `assert True`, `assert result is not None`, or `expect(component).toBeDefined()` without checking output values, state transitions, or side effects.
3. **Happy-path-only coverage:**
   - Testing only valid inputs while omitting boundary values (`10000` cents threshold), negative/zero quantities, malformed rows, unauthorized callers (`401`/`403`), and downstream network/DB failures.
4. **Weakened or skipped tests:**
   - Tests marked `.skip`, `@unittest.skip`, `xit`, or wrapped in `try/except: pass` to hide regressions.

---

## 3. Writing Meaningful Verification & Regression Tests

When adding or repairing tests in WRECK Mode 2 (Audit and Repair) or Mode 3 (Build Without Slop):

- **Use the project's existing test runner** (`pytest`, `unittest`, `vitest`, `jest`, `go test`, `cargo test`) and conventions.
- **Test real behavior at the right boundary:**
  - **Unit tests:** Pure domain logic (pricing, discount thresholds, stock allocation, input parsing) with zero mocks.
  - **Integration tests:** Database queries, transaction rollbacks (e.g., using in-memory SQLite `:memory:` or test transactions), and API route handlers with real validation and authorization checks.
  - **Negative & security tests:** Prove that invalid quantities raise `ValueError`, malformed CSV rows are rejected or reported, path traversal (`../../etc/passwd`) raises an error, and unauthorized deletes return `403`.
- **Never weaken a test to get green:** Do not delete failing assertions, broaden expected exceptions to bare `Exception`, or mock away the broken code path. Fix the underlying defect instead.
