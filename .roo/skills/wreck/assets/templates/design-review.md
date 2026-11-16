# WRECK Design, UX & Accessibility Review

- **Product & User Context:** `<domain, target user persona, operational environment>`
- **Primary User Task on Screen:** `<what the user is trying to accomplish within 5 seconds>`
- **Files / Views Reviewed:** `<paths or URLs>`

> **Design Doctrine:** WRECK evaluates whether visual design, hierarchy, and interactions serve this specific product and its users. It does not issue arbitrary `0–100%` UI Polish Scores or enforce a single aesthetic across domains.

---

## 1. Design & UX Verification Summary

| Review Dimension | Verification State | Summary of Evidence |
|---|---|---|
| Domain Fit & Content Authenticity | `<Passed \| Failed \| Needs review \| Not checked>` | `<e.g., Presence/absence of fake metrics, fabricated logos, or misplaced marketing chrome>` |
| Visual Hierarchy & Above-the-Fold Utility | `<State>` | `<Whether primary task is immediately accessible>` |
| Typography, Spacing & Token Consistency | `<State>` | `<Scale consistency, readable line length, tabular numerals>` |
| Interactive Controls & Workflow Completeness | `<State>` | `<Real handlers vs. dead buttons, search/filter wiring>` |
| UI States (`Loading`, `Empty`, `Error`, `Success`, `Disabled`) | `<State>` | `<Coverage of non-happy-path states>` |
| WCAG 2.2 AA Contrast & Semantic Statuses | `<State>` | `<Text/badge contrast ratios, non-color status distinction>` |
| Keyboard Navigation, Focus & Semantics | `<State>` | `<Native buttons/links, :focus-visible outlines, input labels>` |
| Motion Purpose & Reduced Motion | `<State>` | `<Purposeful transitions vs. infinite bounce/pulse, prefers-reduced-motion>` |
| Responsive Reflow & Breakpoints | `<State>` | `<Fluid grid behavior vs. fixed pixel overflow>` |
| Live Browser Visual Inspection | `<Passed \| Not checked>` | `<State whether live DOM/screenshots were inspected or only static source>` |

---

## 2. Context-Appropriate Design Direction

- **What to Remove / Challenge:** `<Misplaced marketing banners, fabricated KPI cards, redundant nested borders, or distracting perpetual animations>`
- **Recommended Information Hierarchy:** `<Order of primary workspace, critical alerts, filters, and secondary metadata>`
- **Token Baseline Adjustments:**
  - **Typography:** `<UI font stack + monospace/tabular-nums for data columns>`
  - **Spacing & Radius Scale:** `<Consistent spacing and border-radius values>`
  - **Semantic Status Palette:** `<High-contrast styles for critical/warning/normal states paired with labels/icons>`

---

## 3. Prioritized Design, UX & Accessibility Findings

*(Use the mandatory 10-field `WRECK-UI-*`, `WRECK-UX-*`, and `WRECK-A11Y-*` format)*
