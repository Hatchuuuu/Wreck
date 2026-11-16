# UI, UX, and Functional Completeness Reference

Methodology for auditing end-to-end user workflows, interactive controls, form lifecycles, and application state management.

---

## 1. The Iron Rule of Functional Verification

**A control is not "working" merely because it renders on screen or has an `onClick` / `onSubmit` attribute attached.**

AI-generated interfaces frequently include realistic-looking buttons, search bars, filter pills, and forms that are either completely disconnected or wired to placeholder stubs (`() => {}`, `console.log(...)`, `alert("Saved!")`).

For every interactive element in scope, trace the complete chain:

```text
UI Trigger → Event Handler → Input Validation → State / API Call → Persistence → UI State Update (Loading / Success / Error)
```

If any link in this chain is missing or stubbed, report a `WRECK-UX` or `WRECK-FUNC` finding.

---

## 2. High-Priority UX & Functionality Failure Modes

### 2.1 Dead and Fake Controls

- **No-op handlers:** `onClick={() => {}}`, `onSubmit={(e) => e.preventDefault()}` with no action.
- **Deceptive success stubs:** Handlers that log to `console.log` or trigger `alert("Order cancelled successfully!")` / `toast.success(...)` without mutating state or calling a backend endpoint.
- **Unwired inputs:** Search inputs or filter dropdowns that update local state (`const [query, setQuery] = useState("")`), while the rendered list maps over the raw unfiltered array (`items.map(...)`).
- **Dead links and routes:** `<a href="#">`, buttons without `type="button"` inside forms (causing accidental form submission), or navigation links pointing to unimplemented routes.

### 2.2 Broken Form Lifecycles

Inspect every form for:

1. **Input validation:** Are required fields, formats, and domain constraints (e.g., `quantity > 0`, valid dates, non-empty strings) validated both client-side and server-side?
2. **Submission locking & recovery:** Is `isSubmitting` set to `true` during async submission, and is it **guaranteed** to reset in a `finally` block (or error path) so a failed network call never leaves the submit button permanently disabled?
3. **HTTP status handling:** Does `fetch()` check `if (!res.ok)` before assuming success? (`fetch` only rejects on network failure, not on HTTP `400`, `401`, `403`, `422`, or `500`!)
4. **Post-mutation synchronization:** After creating, updating, or deleting a record, does the UI update local state, invalidate/refetch the query cache, or redirect appropriately?
5. **Preserving user input on error:** If submission fails, does the form retain what the user typed rather than wiping their work?

### 2.3 Missing UI States (The 5-State Matrix)

Every data-driven view or component must handle:

| State | What to Check | Common AI-Slop Failure |
|---|---|---|
| **1. Loading** | Initial fetch and in-flight mutations show clear, non-jarring progress indicators. | Blank white screen or layout jump when data arrives. |
| **2. Empty** | Zero records or zero search matches explain why and offer a clear next action (e.g., "No matching orders—clear filters"). | Empty `<table>` header floating with no rows or message. |
| **3. Populated (Ideal & Edge)** | Handles long names, missing optional fields, large numbers, and pagination cleanly. | Overflowing text or crash on `null` optional property. |
| **4. Error** | Network/server failures display an actionable error message and retry option. | Unhandled promise rejection in `useEffect` (`fetch().then(...)` with no `.catch()`) leaving UI broken. |
| **5. Disabled / Unauthorized** | Unavailable actions explain why or are hidden according to role permissions. | Active button that silently fails with `403` in the console. |

---

## 3. Multi-Step & Role-Based Workflow Checks

- **State consistency across views:** If an item is edited or cancelled in a detail modal or table row, do summary counters and parent lists reflect the change?
- **Destructive action safeguards:** Do destructive actions (Delete, Cancel Order, Revoke Access) require confirmation or provide an undo path?
- **Keyboard & focus management in modals/menus:** When a dialog opens, does focus move inside it, trap appropriately, and return to the trigger on `Escape` / close?


---

## 4. Framework-Specific UI/UX & State Slop Patterns

When auditing modern frontend stacks, check for these high-frequency AI-generated defects:

- **React / Next.js:**
  - **SSR Hydration Mismatches:** Rendering `new Date().toLocaleTimeString()`, `Math.random()`, or `window.innerWidth` directly during initial render without a client mount guard.
  - **Unprotected Server Actions (`"use server"`):** Treating Next.js Server Actions as private helpers instead of public HTTP POST endpoints (omitting authentication, CSRF/origin checks, Zod/schema validation, and object-ownership checks).
  - **Accidental Form Submits:** `<button onClick={...}>` inside a `<form>` missing `type="button"`, causing clicks on secondary actions (e.g., "Clear", "Cancel", "Add Tag") to submit the form.
  - **Race Conditions in `useEffect` Fetches:** Firing async `fetch()` calls when filter/search state changes without an `AbortController` or stale-response flag, causing older slow responses to overwrite newer fast responses.
- **Vue / Svelte / Web Components:**
  - Mutating props directly instead of emitting events, or using array loop indices (`key={index}`) as keys on dynamic reorderable/deletable lists (corrupting component state on row deletion).
