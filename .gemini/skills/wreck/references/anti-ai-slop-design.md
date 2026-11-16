# Anti-AI-Slop UI and Visual Design Reference

Guidance for detecting, challenging, and replacing generic AI-generated UI patterns when they harm clarity, usability, domain fit, or visual hierarchy.

---

## 1. Core Principle: Context Over Formula

A visual pattern is not "slop" simply because it uses gradients, cards, dark mode, or rounded corners. It is **AI slop** when it is applied mindlessly without regard to the product's users, operational environment, or information hierarchy.

Always evaluate visual design against four questions:

1. **Who is the user and what is their environment?** (e.g., A clinical lab technician scanning critical temperature excursions during a shift handoff needs immediate high-contrast table density and unmistakable alert hierarchy—not a neon SaaS marketing hero.)
2. **What is the primary task on this screen?** Does the visual hierarchy lead the eye directly to the primary task within 1 second, or is the real workflow buried below decorative chrome?
3. **Are every metric, badge, and control authentic and functional?** Or are there fabricated numbers (`+428.5% Synergy`), fake customer logos (`ACME Corp`), and dead buttons?
4. **Is there a coherent token system?** Or do sibling elements use arbitrary font sizes, paddings, and border radii?

---

## 2. High-Signal AI-Slop Patterns to Challenge

| Slop Pattern | Why It Harms Software Quality | When a Similar Pattern Is Acceptable | Context-Appropriate Remediation |
|---|---|---|---|
| **Marketing Hero Inside Operational App** (Giant gradient headline, "Supercharge 10x with AI ✨", fake company logos inside an internal dashboard or tool) | Pushes the user's actual workspace below the fold; wastes 40–60% of viewport height on non-functional self-promotion. | Public marketing landing pages or unauthenticated product overview pages. | Remove marketing banners from authenticated workspaces; start directly with a compact page header, status summary, and primary workspace. |
| **Fabricated / Vanity Metric Cards** (4 identical top cards showing hardcoded percentages, meaningless ratios, or emoji icons unrelated to user decisions) | Erodes user trust, introduces visual noise, and obscures actionable alerts. | When every card displays real, live-queried metrics that directly trigger a user decision or filter the view. | Delete fabricated metrics. Keep only decision-driving counts (e.g., `Critical Alerts (1)`, `Pending Review (4)`) or fold summary counts into filter tabs. |
| **Random Token Drift** (Sibling cards or sections using `padding: 7px 23px` vs `29px 11px`, `border-radius: 4px` vs `999px`, `font-size: 11px` vs `25px`) | Creates visual chaos, breaks alignment grids, and makes CSS unmaintainable. | Intentional, systematic scale differences between a primary featured callout and secondary items using defined tokens. | Standardize on a constrained spacing scale (`4, 8, 12, 16, 24, 32px`), 2–3 border radii (`6px, 12px, 9999px` for pills), and a modular type scale. |
| **Semantic Color Flattening / Neon Overload** (Every card glows purple/cyan/pink; critical errors use the same pastel badge as normal states) | Destroys pre-attentive visual scanning; users miss critical warnings (`TEMP_EXCURSION`, failed payments, overdue tasks). | Creative/gaming/media portfolios where expressive color is the content, provided interactive states remain distinct. | Reserve high-saturation red/amber/green strictly for semantic statuses (`danger`, `warning`, `success`), paired with icons and text labels. |
| **Nested Container Bloat** (`.outer-card > .middle-card > .inner-card` with stacked borders, shadows, and padding around a single table) | Shrinks usable content width, causes horizontal scrolling on smaller viewports, and adds heavy visual clutter. | Single container boundary grouping related controls. | Collapse redundant wrapper `<div>`s into a single semantic `<section>` or `<main>` container. |
| **Gratuitous Perpetual Motion** (`animation: bounce/pulse/float infinite` on cards, rows, or badges) | Causes visual fatigue, vestibular discomfort, and distracts from reading data; violates WCAG 2.2 SC 2.2.2 & 2.3.3. | Subtle loading skeletons or a restrained indicator on a single active critical alert, respecting `prefers-reduced-motion`. | Remove perpetual animations on static content; scope transitions to purposeful state feedback (`150ms–250ms ease-out`) and honor `@media (prefers-reduced-motion: reduce)`. |
| **Comic / Novelty Fonts or Missing Tabular Numerals** (`Comic Sans MS`, `Papyrus`, or proportional numerals in financial/scientific data tables) | Destroys legibility and prevents vertical decimal/digit alignment across rows. | Explicitly themed children's or novelty games. | Use a clean UI sans-serif stack for prose/labels and `font-variant-numeric: tabular-nums` (or a monospace font) for IDs, timestamps, temperatures, and currency columns. |

---

## 3. Visual Design Audit Checklist

When reviewing UI files (`.tsx`, `.jsx`, `.vue`, `.svelte`, `.html`, `.css`, Tailwind configs):

1. **Information Hierarchy & Above-the-Fold Utility:**
   - Does the primary workspace appear immediately without scrolling past decorative banners?
   - Are headings (`h1`–`h3`), body text, and metadata clearly distinguished by size, weight, and contrast?
2. **Typography & Readability:**
   - Is prose constrained to a readable measure (`45ch–75ch`) while data tables use appropriate horizontal space?
   - Are numeric columns right-aligned or formatted with `tabular-nums`?
3. **Spacing, Layout & Responsive Breakpoints:**
   - Does the layout use flexible grids (`minmax()`, `%`, `fr`, flex-wrap) instead of rigid pixel widths (e.g., `grid-template-columns: repeat(4, 340px)`) that overflow on laptops/tablets?
4. **Color Roles & Contrast:**
   - Do body text (`>= 4.5:1`), large text (`>= 3:1`), and interactive boundaries/badges meet WCAG 2.2 AA contrast against their actual background?
   - Are critical statuses visually unmistakable via color **plus** shape/icon/text (not color alone)?
5. **Content Authenticity:**
   - Flag any `Lorem ipsum`, fake company names (`ACME`, `Globex`, `Initech`), hardcoded fake trend pills (`+99.9% vs last millisecond`), or decorative controls that have no backing data.
