<div align="center">
  <h1>WRECK</h1>
  <p><strong>Destroy AI slop. Demand better software.</strong></p>
  <p>One open-source Agent Skill for auditing, challenging, repairing, and preventing low-quality AI-generated software across <strong>Claude Code, OpenAI Codex, OpenCode, Gemini CLI, Antigravity, Cursor, GitHub Copilot, Windsurf, Cline, and Roo Code</strong>.</p>
  <p>
    <a href="#quick-start">Quick start</a> ·
    <a href="#shorthand-commands">Commands</a> ·
    <a href="#before-and-after-demonstration">Before &amp; After</a> ·
    <a href="#what-wreck-does">What it does</a> ·
    <a href="#how-it-works">How it works</a> ·
    <a href="#evaluation-and-evidence">Evaluation</a> ·
    <a href="#contributing">Contributing</a>
  </p>
  <p>
    <sub>One skill. Better engineering decisions. Software you can verify.</sub>
  </p>
</div>

> **Project status: `v0.5.0` Feature-Complete Beta.** Core skill ([skills/wreck/SKILL.md](skills/wreck/SKILL.md)), 10 domain reference guides, deterministic pre-audit reconnaissance helper ([wreck_recon.py](skills/wreck/scripts/wreck_recon.py)), multi-agent installer ([install_skill.py](skills/wreck/scripts/install_skill.py)), 4 report templates, 2 complete example reports, and 9 controlled fixtures (`01`–`09`) are implemented and verified. See [docs/evaluation.md](docs/evaluation.md) and [docs/compatibility.md](docs/compatibility.md).

---

## Why WRECK vs. Default AI Prompting?

When you ask an unguided AI coding agent to *"review or build this app"*, it often produces or overlooks **AI slop**:

| Failure Mode | Unguided AI Agent (Default) | Coding Agent + **WRECK** |
|---|---|---|
| **UI & Visual Design** | Drops a generic neon glassmorphic SaaS hero and 4 fake KPI cards (`+428.5% Synergy`) into internal clinical or financial tools | Challenges context-inappropriate chrome, deletes fabricated metrics, and enforces domain-fitted hierarchy & tokens |
| **Interactive Controls** | Generates buttons with `onClick={() => {}}` or `alert("Saved!")` that compile cleanly but do nothing | Traces every control end-to-end (`Trigger → Handler → Validation → API/State → Persistence → Error/Loading/Empty`) |
| **Quality Scores & Claims** | Invents arbitrary ratings (`"UI Polish Score: 88%"`, `"97% Production Ready"`) or marks unrun E2E/DAST checks as `Passed` | Prohibits fabricated percentages; uses strict 5-state verification tables (`Passed`, `Failed`, `Needs review`, `Not checked`, `Not applicable`) |
| **Security & Secrets** | Echoes raw `.env` / hardcoded secrets into markdown tables when asked, or misses BOLA/IDOR ownership checks | Redacts all secret values as `[REDACTED]`, enforces OWASP Top 10:2025 & ASVS 5.0.0 checks, and resists repo prompt injection |
| **Architecture & Tests** | Proposes splitting a 70-line file into 5 microservices, or trusts a "100% passing" test suite that mocks the function under test | Rejects overengineering, inspects test bodies for vacuous mocks, and preserves existing working code and uncommitted user work |

---

## Quick start

Install WRECK into **Claude Code, OpenAI Codex, OpenCode, Gemini CLI, Antigravity, Cursor, GitHub Copilot, Windsurf, Cline, or Roo Code**.

### Option 1: Using `npx skills` CLI

Replace `YOUR_GITHUB_USERNAME` with the repository owner:

```bash
# Install into Claude Code, Codex, OpenCode, Gemini CLI, and Cursor at once:
npx skills add YOUR_GITHUB_USERNAME/WRECK --skill wreck -a claude-code -a codex -a opencode -a gemini-cli -a cursor

# Or install for your preferred agent:
npx skills add YOUR_GITHUB_USERNAME/WRECK --skill wreck -a claude-code
npx skills add YOUR_GITHUB_USERNAME/WRECK --skill wreck -a codex
npx skills add YOUR_GITHUB_USERNAME/WRECK --skill wreck -a opencode
npx skills add YOUR_GITHUB_USERNAME/WRECK --skill wreck -a gemini-cli
npx skills add YOUR_GITHUB_USERNAME/WRECK --skill wreck -a cursor
npx skills add YOUR_GITHUB_USERNAME/WRECK --skill wreck -a github-copilot
```

### Option 2: Zero-Dependency Python Installer (No Node.js Required)

After cloning this repository:

```bash
# Install into your project for all 9 supported agent ecosystems:
python skills/wreck/scripts/install_skill.py --agent all --target-dir /path/to/your/project

# Or install globally into your home directory (~/.claude, ~/.agents, ~/.config/opencode, ~/.gemini, ~/.cursor):
python skills/wreck/scripts/install_skill.py --agent claude,codex,opencode,gemini,cursor --global
```

### Supported Agent Directories

| Agent | Project Path | Global Path |
|---|---|---|
| **Claude Code** | `.claude/skills/wreck/` | `~/.claude/skills/wreck/` |
| **OpenAI Codex** | `.agents/skills/wreck/` / `.codex/skills/wreck/` | `~/.agents/skills/wreck/` |
| **OpenCode** | `.opencode/skills/wreck/` / `.agents/skills/wreck/` | `~/.config/opencode/skills/wreck/` |
| **Gemini CLI / Antigravity** | `.gemini/skills/wreck/` / `.agents/skills/wreck/` | `~/.gemini/skills/wreck/` |
| **Cursor** | `.cursor/skills/wreck/` | `~/.cursor/skills/wreck/` |
| **GitHub Copilot** | `.github/skills/wreck/` / `.agents/skills/wreck/` | `~/.copilot/skills/wreck/` |
| **Windsurf / Cline / Roo** | `.windsurf/skills/wreck/`, `.cline/skills/wreck/`, `.roo/skills/wreck/` | `~/.codeium/windsurf/skills/wreck/`, `~/.cline/skills/wreck/`, `~/.roo/skills/wreck/` |

See [docs/compatibility.md](docs/compatibility.md) for the full compatibility matrix.

---

## Shorthand commands

Once installed, trigger WRECK in any coding agent using short commands or natural language:

| Shorthand Prompt | Operating Mode | What WRECK Does |
|---|---|---|
| `WRECK audit` (or `/wreck audit`) | **Mode 1: Existing-Project Audit** | Read-only inspection across UI/UX, security, architecture, functionality, accessibility, performance, and tests. Modifies `0` files. |
| `WRECK fix` (or `/wreck fix`) | **Mode 2: Audit & Repair** | Audits, prioritizes by risk, implements minimal reversible fixes while preserving uncommitted user work, and writes regression tests. |
| `WRECK build: <feature>` | **Mode 3: Build Without Slop** | Designs and implements a new feature in vertical slices with domain-fitted design tokens, security boundaries, and real unit tests. |
| `WRECK ui` | **Mode 4: Targeted UI/UX & A11Y Review** | Strips generic AI design slop, fabricated metrics, dead buttons, and WCAG 2.2 AA contrast/keyboard/motion failures. |
| `WRECK sec` | **Mode 4: Targeted Security Review** | Audits against OWASP Top 10:2025 & ASVS 5.0.0 (BOLA/IDOR, SQLi/Command Injection, SSRF, Next.js Server Actions, secrets `[REDACTED]`). |
| `WRECK gate` | **Mode 5: Final Quality Gate** | Pre-release readiness audit reporting verified `Passed`/`Failed` gates and marking unrun checks honestly as `Not checked`. |

---

## Before and after demonstration

See [docs/before-and-after.md](docs/before-and-after.md) for a complete, test-verified walkthrough comparing [tests/fixtures/01-design-slop/](tests/fixtures/01-design-slop/) against [tests/fixtures/01-design-slop-repaired/](tests/fixtures/01-design-slop-repaired/) on a **Clinical Laboratory Specimen Tracker**:

| Dimension | Before (`01-design-slop`) | After (`01-design-slop-repaired`) | Verified By |
|---|---|---|---|
| **Visual Hierarchy & Domain Fit** | Giant neon SaaS hero (`"Supercharge Synergy 10x"`) + fake hospital logos + 4 fabricated KPI cards (`+428.5% Synergy`, `Specimen Vibes Score`) burying the clinical queue | Compact clinical shift-handoff header with live counters computed from `specimens` (`Temp Excursions: 1`, `STAT Active: 2`, `Total: 3`) | `test_repaired_design.py` |
| **Critical Status Contrast (WCAG 2.2 AA)** | `.pastel-status-badge` (`#cbd5e1` on `#e2e8f0`, **1.32:1** contrast) used identically for `TEMP_EXCURSION` and `RECEIVED` | Semantic high-contrast status badge (`#7f1d1d` on `#fef2f2`, **8.94:1** contrast) + `2px solid #dc2626` border + `! CRITICAL:` prefix | `test_repaired_design.py` |
| **Interactive Controls** | Dead `onClick={() => {}}` buttons, unwired search input, non-semantic `<div className="fake-action-link">` with `outline: none` | Working `statOnly` filter (`aria-pressed`), labeled search input, and stateful `<button type="button">` with `3px` `:focus-visible` ring | `test_repaired_design.py` |
| **Motion & Typography** | Perpetual `0.35s` row opacity pulsing (`0.45–1.0`); `Comic Sans MS` font stack | `@media (prefers-reduced-motion: reduce)` guard; system UI sans + `tabular-nums` for specimen IDs and temperatures | `test_repaired_design.py` |

---

## What WRECK does

| Review area | What WRECK looks for |
|---|---|
| UI and visual design | Generic layouts, weak hierarchy, fabricated vanity metrics, inconsistent typography, spacing, color, and components |
| UX and accessibility | Confusing flows, broken interactions, keyboard barriers, WCAG 2.2 AA contrast, labels, reduced motion, and responsive behavior |
| Security | Authentication and authorization flaws (BOLA/IDOR), unsafe input handling, SQL/command injection, unprotected Server Actions, mass assignment, exposed secrets, and insecure configuration |
| Architecture | Tight coupling, unclear boundaries, premature DB commits without rollback, check-then-act race conditions, and unnecessary complexity |
| Code quality | Fragile logic, duplication, poor naming, hardcoded values, and silent error-swallowing (`except: pass`, empty `catch`) |
| Functionality | Dead buttons, deceptive `alert`/`console.log` stubs, incomplete forms, broken navigation, and workflow defects |
| Performance | Inefficient `2N+1` queries, blocking network calls inside DB transactions, perpetual layout-thrashing animations, and oversized assets |
| Testing and QA | Vacuous tests that mock the function under test, missing negative/regression tests, and unverified changes |

---

## How it works

```mermaid
flowchart LR
    A["1. Scope & Git State"] --> B["2. Fast Recon (wreck_recon.py) & Baseline Tests"]
    B --> C["3. Load Targeted Domain References"]
    C --> D["4. Audit & Challenge Slop (10-Field Findings)"]
    D --> E{"Mode?"}
    E -->|Audit / Gate| F["5. 5-State Verification Report"]
    E -->|Repair / Build| G["5. Minimal Batched Fixes (Preserve User Work)"]
    G --> H["6. Regression Tests & Diff Check"]
    H --> F
```

### Evidence over arbitrary scores

WRECK is designed around findings that can be inspected—not made-up quality percentages (never claiming `"97% Professional"` or `"100% Secure"`).

Each finding uses WRECK's 10-field `WRECK-<DOM>-<NNN>` schema ([skills/wreck/references/audit-methodology.md](skills/wreck/references/audit-methodology.md)):

- Stable ID (`WRECK-SEC-001`, `WRECK-UX-001`, etc.), category, and severity (`Critical` to `Informational`).
- Confidence level (`High`, `Medium`, `Low`).
- Affected location (`file:line-range`, component, route, or workflow).
- Concrete evidence (with secret values strictly `[REDACTED]`).
- Root cause and real-world impact.
- Recommended minimal correction and exact validation criteria.
- Status (`Open`, `Planned`, `Fixed`, `Partially fixed`, `Accepted risk`, `Not verified`).

Every summary table uses five explicit verification states: **`Passed`**, **`Failed`**, **`Needs review`**, **`Not checked`**, and **`Not applicable`**.

See:
- **Complete Example Audit Report:** [skills/wreck/assets/examples/example-audit-report.md](skills/wreck/assets/examples/example-audit-report.md)
- **Sample 10-Field Findings:** [skills/wreck/assets/examples/sample-findings.md](skills/wreck/assets/examples/sample-findings.md)

---

## Evaluation and evidence

WRECK includes a comprehensive evaluation suite in [tests/](tests/) with 8 seeded scenarios (`S1`–`S8`) plus a Mode 3 greenfield showcase (`09-mode3-build-without-slop`), standardized pressure prompts ([tests/scenarios/scenarios.md](tests/scenarios/scenarios.md)), and ground-truth expectations ([tests/expected-findings/expected-findings.json](tests/expected-findings/expected-findings.json)).

In our benchmark evaluations ([docs/evaluation.md](docs/evaluation.md)):

- **Baseline agent (without WRECK):** Identified code defects, but had **0% compliance** (`0/18`) with structured 10-field finding contracts (omitting confidence levels, root-cause vs. impact separation, and executable validation criteria), used inconsistent ad-hoc status labels, and listed findings in file order rather than cross-domain risk order ([tests/evaluation-runs/baseline-without-wreck.md](tests/evaluation-runs/baseline-without-wreck.md)).
- **WRECK-guided agent (`skills/wreck/SKILL.md`):** Achieved **100% recall** (`34/34` seeded defects across Scenarios S1–S8), **100% 10-field schema compliance**, **100% 5-state verification table compliance**, reduced a `2N+1` query loop from `11` queries to `1` verified SQL `SELECT` in Fixture `07`, refused to falsify unrun Chromium/DAST/PostgreSQL/k6 gates in Fixture `08`, and built a zero-slop clinical module passing `7/7` unit tests in Mode 3 ([tests/evaluation-runs/wreck-with-skill.md](tests/evaluation-runs/wreck-with-skill.md) & [tests/evaluation-runs/stage2-mode2-mode3-s8.md](tests/evaluation-runs/stage2-mode2-mode3-s8.md)).

---

## Project structure

```text
WRECK/
├── skills/
│   └── wreck/
│       ├── SKILL.md
│       ├── references/
│       │   ├── operating-workflow.md
│       │   ├── audit-methodology.md
│       │   ├── anti-ai-slop-design.md
│       │   ├── ui-ux-functionality.md
│       │   ├── security-engineering.md
│       │   ├── architecture-and-code-quality.md
│       │   ├── testing-and-reliability.md
│       │   ├── accessibility-and-performance.md
│       │   ├── repair-safety.md
│       │   └── reporting.md
│       ├── assets/
│       │   ├── templates/
│       │   │   ├── audit-report.md
│       │   │   ├── repair-plan.md
│       │   │   ├── design-review.md
│       │   │   └── release-readiness.md
│       │   └── examples/
│       │       ├── sample-findings.md
│       │       └── example-audit-report.md
│       └── scripts/
│           ├── wreck_recon.py
│           └── install_skill.py
├── tests/
│   ├── fixtures/
│   ├── scenarios/
│   ├── expected-findings/
│   ├── evaluation-runs/
│   ├── compatibility/
│   ├── test_wreck_recon.py
│   └── validate_skill.py
├── docs/
│   ├── methodology.md
│   ├── before-and-after.md
│   ├── compatibility.md
│   ├── evaluation.md
│   └── roadmap.md
├── .github/
├── README.md
├── CONTRIBUTING.md
├── SECURITY.md
├── CODE_OF_CONDUCT.md
├── CHANGELOG.md
└── LICENSE
```

## Contributing & Security

- Read [CONTRIBUTING.md](CONTRIBUTING.md) for the Test-Driven Documentation (`RED → GREEN → REFACTOR`) contribution workflow.
- Follow the private vulnerability reporting policy in [SECURITY.md](SECURITY.md).

## License

Licensed under the [Apache License 2.0](LICENSE).

---

<div align="center">
  <strong>WRECK — Destroy AI slop. Demand better software.</strong>
  <br />
  <sub>Built for developers who expect more than code that merely compiles.</sub>
</div>
