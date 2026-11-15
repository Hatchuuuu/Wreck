# Accessibility and Performance Reference

Evidence-driven guidance for web/application accessibility (**WCAG 2.2 Level AA** baseline) and runtime performance review.

---

## 1. Accessibility Review Baseline (WCAG 2.2 AA)

Evaluate user interfaces against these concrete, high-impact WCAG 2.2 criteria:

### 1.1 Perceivable — Contrast, Color & Distinction

- **Text Contrast (SC 1.4.3):** Normal text (`< 18pt` or `< 14pt bold`) must have a contrast ratio of at least **4.5:1** against its background; large text must have at least **3:1**. Flag low-contrast combinations (e.g., `#64748b` on `#475569`, or `#cbd5e1` on `#e2e8f0`).
- **Non-Text Contrast (SC 1.4.11):** Interactive control boundaries, status badges, and focus indicators must achieve at least **3:1** contrast against adjacent colors.
- **Use of Color (SC 1.4.1):** Never rely on color alone (or worse, identical styling) to distinguish critical states (such as `TEMP_EXCURSION` vs. `RECEIVED`). Pair semantic high-contrast colors with distinct icons, borders, and explicit text labels.

### 1.2 Operable — Keyboard, Focus, Motion & Target Size

- **Keyboard Accessibility (SC 2.1.1):** Every interactive action must use native semantic elements (`<button>`, `<a href="...">`, `<input>`) or complete ARIA role + `tabIndex={0}` + `onKeyDown` (`Enter`/`Space`) handling. Flag clickable `<div className="fake-action-link">` or `<span>` elements that keyboard users cannot reach or activate.
- **Focus Visible & Not Obscured (SC 2.4.7, 2.4.11):** Never remove focus outlines (`outline: none` / `outline: 0`) without providing a high-contrast `:focus-visible` indicator.
- **Pause, Stop, Hide & Motion from Interactions (SC 2.2.2, 2.3.3):** Flag perpetual animations (`infinite` bounce, pulse, or floating orbs) that run longer than 5 seconds without a pause control, and require `@media (prefers-reduced-motion: reduce)` to disable non-essential motion.
- **Target Size (SC 2.5.8):** Interactive controls should meet at least `24x24` CSS pixels (or have equivalent spacing).

### 1.3 Understandable & Robust — Labels, Errors & Reflow

- **Labels or Instructions (SC 3.3.2) & Name, Role, Value (SC 4.1.2):** Every `<input>`, `<select>`, and `<textarea>` must have an programmatic label (`<label htmlFor="...">` or `aria-label`). Placeholders alone are not accessible labels.
- **Error Identification (SC 3.3.1):** Form errors must be programmatically associated with the invalid field (`aria-invalid="true"`, `aria-describedby`) and announced (`role="alert"` or `aria-live="polite"`).
- **Reflow (SC 1.4.10):** Layouts must adapt cleanly down to `320px` width (or `400%` zoom on `1280px` desktop) without requiring two-dimensional scrolling for non-tabular content. Flag fixed multi-column pixel grids (`repeat(4, 340px)`).

---

## 2. Evidence-Driven Performance Review (`WRECK-PERF`)

Avoid speculative micro-optimizations. Report performance findings only when supported by concrete code or runtime evidence:

- **Database & I/O:** N+1 queries inside loops, synchronous blocking network calls inside request threads or open DB transactions, missing pagination on unbounded table queries, or missing indexes on frequent filter/join columns.
- **Frontend Rendering & Assets:** Perpetual CSS/layout-thrashing animations (`top`/`left`/`height` animations or rapid whole-table opacity pulsing), unvirtualized rendering of thousands of DOM rows, or oversized unoptimized media assets.
- **Honest Tool Reporting:** If runtime profiling, Core Web Vitals (LCP, INP, CLS), or load testing could not be executed in the environment, mark performance runtime benchmarks as **`Not checked`** and scope findings to static code bottlenecks.
