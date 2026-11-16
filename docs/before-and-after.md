# Before & After Demonstration: Destroying AI Slop with WRECK

This document walks through a real, verifiable **Before ("AI Slop") vs. After ("WRECK Repaired")** transformation across UI/UX, accessibility, data integrity, and test verification using our repository fixtures:

- **Before (Defective AI-Generated UI):** [tests/fixtures/01-design-slop/](../tests/fixtures/01-design-slop/)
- **After (WRECK-Repaired Implementation):** [tests/fixtures/01-design-slop-repaired/](../tests/fixtures/01-design-slop-repaired/)
- **Automated Verification Suite:** [tests/fixtures/01-design-slop-repaired/test_repaired_design.py](../tests/fixtures/01-design-slop-repaired/test_repaired_design.py)

---

## 1. The Scenario: Clinical Laboratory Specimen Tracker

A developer prompts an AI coding agent to build an internal **Clinical Laboratory Specimen & Chain-of-Custody Tracker** used by lab technicians during shift handoffs to spot `STAT` arrivals and critical temperature excursions (`TEMP_EXCURSION`).

### What Unguided AI Generated ("Before")

Without WRECK, the AI generated a flashy SaaS landing-page template ([dashboard.tsx](../tests/fixtures/01-design-slop/dashboard.tsx) and [styles.css](../tests/fixtures/01-design-slop/styles.css)):

1. **Misplaced Marketing Chrome & Fabricated Metrics (`WRECK-UI-001`):**
   - Opened with a neon glassmorphic hero (`"✨ Powered by Next-Gen Quantum Bio-AI 4.0 ✨"`, `"Supercharge Your Lab Specimen Synergy 10x Faster"`), fake hospital logos (`ACME BioCorp`, `Globex Health`), and 4 hardcoded vanity cards (`Synergy Velocity +428.5%`, `Specimen Vibes Score 9.8 / 10`), pushing the actual specimen chain-of-custody queue below the fold.
2. **Unreadable `1.32:1` Contrast on Critical Patient Safety Alerts (`WRECK-A11Y-001`):**
   - Styled `TEMP_EXCURSION` (`11.4°C` on a `max 8.0°C` STAT blood culture) with the exact same `.pastel-status-badge` (`#cbd5e1` text on `#e2e8f0` background, **1.32:1** contrast ratio) as routine `RECEIVED` specimens.
3. **Dead Controls & Missing Keyboard Accessibility (`WRECK-UX-001`, `WRECK-A11Y-002`):**
   - `Filter STAT Only` and `Export HL7 Audit Log` bound to `onClick={() => {}}`.
   - Barcode search `<input>` had no `<label>` and no `onChange` state binding.
   - `Acknowledge` was a non-semantic `<div className="fake-action-link">` with `.fake-action-link:focus { outline: none; }`.
4. **Perpetual Distracting Animations & Token Drift (`WRECK-A11Y-003`, `WRECK-UI-002`):**
   - Every table row pulsed opacity (`0.45` to `1.0` every `350ms`) with no `@media (prefers-reduced-motion: reduce)` rule, fixed `repeat(4, 340px)` columns overflowed viewports, and sibling cards used random border radii (`4px`, `28px`, `999px`, `14px`).

---

## 2. Side-by-Side Comparison

| Dimension | Before (`01-design-slop`) | After (`01-design-slop-repaired`) | Verification Evidence |
|---|---|---|---|
| **Above-the-Fold Hierarchy** | Giant neon marketing banner + 4 fake KPI cards above the table | Clinical top context bar, segmented live count strip (`Excursions: 1`, `STAT Active: 2`, `Total: 3`), and active cold-chain alert banner | Verified in `test_repaired_design.py` |
| **Critical Status Contrast (WCAG 2.2 AA)** | `#cbd5e1` on `#e2e8f0` (**1.32:1** — Fails AA `4.5:1`) | `#7f1d1d` on `#fef2f2` (**8.94:1** — Passes AA & AAA) + `2px solid #dc2626` border + `! CRITICAL:` prefix | Mathematically verified (`>= 7.0:1`) in `test_repaired_design.py` |
| **Primary Body Contrast** | `#64748b` on `#475569` (**1.57:1** — Fails AA) | `#0f172a` on `#f8fafc` (**16.9:1** — Passes AAA) | Mathematically verified (`>= 12.0:1`) in `test_repaired_design.py` |
| **Interactive Controls** | Empty `onClick={() => {}}`, unwired search input, non-semantic `<div>` | Working `statOnly` toggle (`aria-pressed`), real-time search filter, and stateful `Acknowledge` `<button>` | Verified in `dashboard.tsx` |
| **Keyboard & Screen Reader Access** | Unlabeled `<input>`, unfocusable `<div>` with `outline: none` | Explicit `<label htmlFor="specimen-search">`, native `<button>` elements, `3px solid #0284c7` `:focus-visible` ring | Verified in `test_repaired_design.py` |
| **Motion & Typography** | Infinite `0.35s` row pulsing; `Comic Sans MS` font stack | Zero perpetual animations; `@media (prefers-reduced-motion: reduce)` guard; `tabular-nums` for temperatures/IDs | Verified in `test_repaired_design.py` |

---

## 3. Code Comparison Excerpts

### Status Rendering & Action Control

**Before (`tests/fixtures/01-design-slop/dashboard.tsx`):**
```tsx
<tr key={row.id} className="pulsing-row">
  <td>{row.id}</td>
  <td>{row.patient}</td>
  <td>{row.type}</td>
  <td>{row.tempC}°C (max {row.maxTempC}°C)</td>
  <td>
    {/* Same 1.32:1 pastel badge used for critical excursion and normal status */}
    <span className="pastel-status-badge">{row.status}</span>
  </td>
  <td>
    <div className="fake-action-link">Acknowledge</div>
  </td>
</tr>
```

**After (`tests/fixtures/01-design-slop-repaired/dashboard.tsx`):**
```tsx
<tr
  key={row.id}
  className={isCritical ? "row-excursion" : ""}
>
  <td>
    <div className="cell-primary">
      <span className="tabular-num font-mono">{row.id}</span>
      {row.stat ? (
        <span className="stat-pill">STAT</span>
      ) : (
        <span className="routine-label">Routine</span>
      )}
    </div>
    <div className="cell-secondary">{row.type}</div>
  </td>
  <td>
    <div className="cell-primary">{row.patient}</div>
    <div className="cell-secondary tabular-num">{row.dob}</div>
  </td>
  <td className="tabular-num">
    <div className={isCritical ? "temp-reading temp-reading-critical" : "temp-reading"}>
      {row.tempC.toFixed(1)}°C{" "}
      {delta > 0 && <span className="temp-delta">(+{delta.toFixed(1)}°C)</span>}
    </div>
    <div className="cell-secondary">Max {row.maxTempC.toFixed(1)}°C</div>
  </td>
  <td>
    <span className={meta.badgeClass}>
      <StatusIcon status={row.status} />
      {meta.label}
    </span>
  </td>
  <td className="col-right">
    <button
      type="button"
      className={`btn-action ${isCritical && !isAcked ? "btn-action-primary" : ""}`}
      disabled={isAcked}
      onClick={() => handleAcknowledge(row.id)}
    >
      {isAcked ? "Acknowledged" : "Acknowledge"}
    </button>
  </td>
</tr>
```

---

## 4. Reproducing the Verification Locally

Run the automated contrast and anti-slop verification suite:

```bash
python -B -m unittest discover -s tests/fixtures/01-design-slop-repaired -p "test_*.py" -v
```
