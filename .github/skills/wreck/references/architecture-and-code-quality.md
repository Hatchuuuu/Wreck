# Architecture and Code Quality Reference

Guidance for evaluating module boundaries, coupling, data integrity, error handling, and maintainability—without overengineering or rewriting working systems.

---

## 1. Anti-Overengineering Doctrine

1. **Respect the project's existing stack and scale:** Never propose splitting a small monolith or single-file module into microservices, adding distributed message queues, or introducing heavy enterprise patterns (abstract factory hierarchies, CQRS/event-sourcing frameworks) when clean local functions and module boundaries solve the problem.
2. **Smallest effective correction:** If a 100-line checkout function mixes HTTP parsing, pricing math, SQLite mutations, and payment calls, decompose it into clean, testable functions/modules within the same codebase (`pricing.py`, `inventory_repo.py`, `payment_client.py`)—do not propose a 5-service distributed Saga unless the system already operates at multi-team distributed scale.
3. **Preserve working code:** Do not rewrite working, tested modules merely because another syntax style or library is fashionable.

---

## 2. High-Signal Architectural & Code-Quality Defects

### 2.1 Data Integrity & Transaction Boundaries

- **Premature commits / partial state corruption:** Flag routines that mutate and commit database state inside a loop or *before* external operations (e.g., decrementing stock and calling `conn.commit()` per item before charging a payment gateway, with no rollback or reservation recovery on failure).
- **Holding DB locks across network I/O:** Flag database transactions or connections kept open during un-timed external HTTP/RPC calls (`urllib.request.urlopen`, `fetch`, `requests.post` without `timeout`).
- **Missing domain invariants:** Check that stock/balance updates verify non-negative constraints (`stock >= qty`, `quantity > 0`), preserve existing fields (e.g., not wiping `reserved` stock during a catalog import), and handle missing records (`row is None`) safely.

### 2.2 Duplicated & Divergent Business Logic

- **Split-brain calculations:** Flag business rules (discounts, tax, fee rounding, permission checks) duplicated across UI preview and backend execution, especially when boundary conditions (`>` vs `>=`) or rounding modes (`int()` truncation vs float `round()`) diverge.
- **Floating-point currency math:** Flag floating-point arithmetic (`price * 0.9`) used on monetary values without explicit integer-cent math (`(cents * 90) // 100`) or `Decimal` quantization.

### 2.3 Separation of Concerns & Coupling

- **God functions / components:** Flag functions or UI components that combine transport parsing, domain validation, persistence queries, external API calls, and HTML/view formatting in one unit that cannot be unit-tested without mocking the entire world.
- **Leaky abstractions & circular dependencies:** Check that domain logic does not depend directly on UI/HTTP request objects.

### 2.4 Error Handling & Observability

- **Silent error swallowing:** Flag bare `except: pass`, `except Exception: pass`, or empty `catch (err) {}` blocks that hide malformed input, network failures, or corrupted state.
- **Unbounded external calls:** Flag HTTP/database/socket calls missing explicit timeouts or error recovery.
- **Hardcoded environment assumptions:** Flag hardcoded filesystem paths (`/var/uploads`, `C:\Users\...`), localhost ports, or environment-specific URLs embedded in business logic.


---

## 3. Concurrency, Idempotency & Language-Specific Pitfalls

- **Check-Then-Act Race Conditions (TOCTOU):**
  - Flag code that reads a balance or stock count (`SELECT stock FROM products WHERE sku = ?`), checks `if stock >= qty:` in application memory, and later runs `UPDATE products SET stock = ?` without an atomic conditional predicate (`UPDATE products SET stock = stock - ? WHERE sku = ? AND stock >= ?`) or row-level lock (`SELECT ... FOR UPDATE`).
- **Missing Idempotency on Financial / Order Mutations:**
  - Check whether retrying a checkout, webhook, or payment request creates duplicate charges or duplicate records.
- **Python Mutable Default Arguments:**
  - Flag `def add_item(item: str, bucket: list[str] = []):` or shared class-level mutable dicts/lists that leak state across requests or users.
- **JavaScript / TypeScript Floating-Point & Async Pitfalls:**
  - Flag unhandled `Array.prototype.forEach(async (...) => ...)` (which does not await promises and swallows rejections; require `for...of` with `await` or `Promise.all`).
