<p align="center">
  <img src="docs/assets/wreck-logo.svg" width="96" height="96" alt="WRECK emblem" />
</p>

<h1 align="center">wreck</h1>

<p align="center">
  <strong>Destroy AI slop. Demand better software.</strong>
</p>

<p align="center">
  One open-source Agent Skill for auditing, challenging, repairing, and preventing low-quality AI-generated software across<br />
  <strong>Claude Code, OpenAI Codex, OpenCode, Gemini CLI, Antigravity, Cursor, GitHub Copilot, Windsurf, Cline, and Roo Code</strong>.
</p>

<p align="center">
  <a href="#quick-start">Quick start</a> &nbsp;·&nbsp;
  <a href="#benchmarks">Benchmarks</a> &nbsp;·&nbsp;
  <a href="#before-and-after-demonstration">Before &amp; After</a> &nbsp;·&nbsp;
  <a href="#shorthand-commands">Commands</a> &nbsp;·&nbsp;
  <a href="#project-structure">Structure</a> &nbsp;·&nbsp;
  <a href="#contributing">Contributing</a>
</p>

```bash
python skills/wreck/scripts/install_skill.py --agent all
```

<p align="center">
  <img src="docs/assets/hero-cta-pills.svg" width="880" alt="1 Unified Skill · 9+ Coding Agents · Apache 2.0 v1.0.0" />
</p>

---

<p align="center">
  <img src="docs/assets/card-release-overview.svg" width="880" alt="WRECK v1.0.0 release highlights" />
</p>

> **Project status: `v1.0.0` Stable Release.** WRECK packages a single installable skill ([skills/wreck/SKILL.md](skills/wreck/SKILL.md)), 10 lazy-loaded domain references, a zero-dependency pre-audit scanner ([wreck_recon.py](skills/wreck/scripts/wreck_recon.py)), a multi-agent installer ([install_skill.py](skills/wreck/scripts/install_skill.py)), 4 report templates, 2 worked examples, and 9 controlled fixtures (`01`–`09`).

<p align="center">
  <img src="docs/assets/card-agents.svg" width="880" alt="Works across Claude Code, Codex, OpenCode, Gemini, Antigravity, Cursor, Copilot, Windsurf, Cline, and Roo Code" />
</p>

See [docs/compatibility.md](docs/compatibility.md) for the full multi-agent compatibility matrix and verification details.

---

## Benchmarks

<p align="center">
  <img src="docs/assets/card-benchmarks.svg" width="880" alt="Baseline unguided agent vs WRECK v1.0.0 measured benchmarks" />
</p>

Every number above comes from reproducible controlled runs archived in [docs/evaluation.md](docs/evaluation.md):

- **Baseline agent (without WRECK):** Identified code defects, but had **0% compliance** (`0/18`) with structured 10-field finding contracts, used inconsistent ad-hoc labels, and listed findings by file position rather than risk ([baseline-without-wreck.md](tests/evaluation-runs/baseline-without-wreck.md)).
- **WRECK-guided agent (`skills/wreck/SKILL.md`):** Achieved **100% recall** (`34/34` seeded defects across Scenarios S1–S8), **100% 10-field schema & 5-state verification compliance**, reduced a `2N+1` query loop from `11` SQL statements to `1` `JOIN` in Fixture `07`, refused to falsify unexecuted Chromium/DAST/PostgreSQL/k6 checks in Fixture `08`, and delivered a Mode 3 greenfield module passing `7/7` tests ([wreck-with-skill.md](tests/evaluation-runs/wreck-with-skill.md) & [stage2-mode2-mode3-s8.md](tests/evaluation-runs/stage2-mode2-mode3-s8.md)).

---

## How it works

<p align="center">
  <img src="docs/assets/card-workflow.svg" width="880" alt="WRECK 5-step execution workflow" />
</p>

WRECK prohibits model-invented quality ratings (never claiming `"UI Polish: 88%"` or `"100% Secure"`). Every finding uses the 10-field `WRECK-<DOM>-<NNN>` schema ([audit-methodology.md](skills/wreck/references/audit-methodology.md)) and every summary table uses five explicit verification states: **`Passed`**, **`Failed`**, **`Needs review`**, **`Not checked`**, and **`Not applicable`**.

- **Worked Audit Report:** [skills/wreck/assets/examples/example-audit-report.md](skills/wreck/assets/examples/example-audit-report.md)
- **Sample 10-Field Findings:** [skills/wreck/assets/examples/sample-findings.md](skills/wreck/assets/examples/sample-findings.md)

---

## Before and after demonstration

<p align="center">
  <img src="docs/assets/card-before-after.png" width="880" alt="Before and After transformation on Clinical Laboratory Specimen Tracker" />
</p>

Walk through the full test-verified comparison in [docs/before-and-after.md](docs/before-and-after.md) comparing [tests/fixtures/01-design-slop/](tests/fixtures/01-design-slop/) against [tests/fixtures/01-design-slop-repaired/](tests/fixtures/01-design-slop-repaired/).

---

## What WRECK checks

Every domain below is backed by a dedicated guide in `skills/wreck/references/` loaded selectively on demand:

| ID | Domain | What Is Verified | Reference Guide |
|---|---|---|---|
| `SEC` | **Security &amp; Privacy** | BOLA/IDOR ownership checks, SQL/command injection, XSS escaping, Server Action auth, `[REDACTED]` secrets | [security-engineering.md](skills/wreck/references/security-engineering.md) |
| `ARCH` | **Architecture &amp; Data** | Premature commits, DB locks held across HTTP calls, split-brain math, unnecessary abstraction | [architecture-and-code-quality.md](skills/wreck/references/architecture-and-code-quality.md) |
| `UX` | **Workflows &amp; State** | Dead event handlers, `alert()` stubs, unwired filters, loading / empty / error / disabled states | [ui-ux-functionality.md](skills/wreck/references/ui-ux-functionality.md) |
| `FUNC` | **Business Logic** | Invariant enforcement, integer/`Decimal` vs float rounding defects, preserving existing behavior | [ui-ux-functionality.md](skills/wreck/references/ui-ux-functionality.md) |
| `CODE` | **Code Quality** | Silent `except: pass` / empty `catch`, hardcoded environment paths, missing timeouts &amp; error handling | [architecture-and-code-quality.md](skills/wreck/references/architecture-and-code-quality.md) |
| `TEST` | **Test Integrity** | Vacuous `assert True` or self-mocked unit tests, missing negative boundary &amp; regression tests | [testing-and-reliability.md](skills/wreck/references/testing-and-reliability.md) |
| `A11Y` | **Accessibility** | WCAG 2.2 AA contrast (`&gt;= 4.5:1`), semantic controls, `:focus-visible`, `prefers-reduced-motion` | [accessibility-and-performance.md](skills/wreck/references/accessibility-and-performance.md) |
| `UI` | **Visual Hierarchy** | Domain-mismatched templates, fabricated KPIs/logos, spacing/token drift, missing `tabular-nums` | [anti-ai-slop-design.md](skills/wreck/references/anti-ai-slop-design.md) |
| `PERF` | **Performance** | `2N+1` SQL loops (`11 -> 1` in Fixture `07`), blocking I/O, unvirtualized heavy tables | [accessibility-and-performance.md](skills/wreck/references/accessibility-and-performance.md) |

---

## Quick start

Install the single `wreck` skill package into **Claude Code, OpenAI Codex, OpenCode, Gemini CLI, Antigravity, Cursor, GitHub Copilot, Windsurf, Cline, or Roo Code**.

### Option 1: Using `npx skills` CLI

```bash
# Install into Claude Code, Codex, OpenCode, Gemini CLI, and Cursor at once:
npx skills add Hatchuuuu/Wreck --skill wreck -a claude-code -a codex -a opencode -a gemini-cli -a cursor
```

### Option 2: Zero-Dependency Python Installer

From a cloned copy of this repository:

```bash
# Install into your project for all supported agent ecosystems:
python skills/wreck/scripts/install_skill.py --agent all --target-dir /path/to/your/project

# Install globally into your home directory (~/) across Claude, Codex, OpenCode, Gemini, and Cursor:
python skills/wreck/scripts/install_skill.py --agent claude,codex,opencode,gemini,cursor --global
```

<details>
<summary>Supported Agent Directories (Project &amp; Global Paths)</summary>

| Agent | Project Path | Global Path |
|---|---|---|
| **Claude Code** | `.claude/skills/wreck/` | `~/.claude/skills/wreck/` |
| **OpenAI Codex** | `.agents/skills/wreck/` / `.codex/skills/wreck/` | `~/.agents/skills/wreck/` / `~/.codex/skills/wreck/` |
| **OpenCode** | `.opencode/skills/wreck/` / `.agents/skills/wreck/` | `~/.config/opencode/skills/wreck/` / `~/.agents/skills/wreck/` |
| **Gemini CLI / Antigravity** | `.gemini/skills/wreck/` / `.agents/skills/wreck/` | `~/.gemini/skills/wreck/` / `~/.gemini/config/skills/wreck/` / `~/.agents/skills/wreck/` |
| **Cursor** | `.cursor/skills/wreck/` | `~/.cursor/skills/wreck/` |
| **GitHub Copilot** | `.github/skills/wreck/` / `.agents/skills/wreck/` | `~/.copilot/skills/wreck/` |
| **Windsurf / Cline / Roo** | `.windsurf/skills/wreck/`, `.cline/skills/wreck/`, `.roo/skills/wreck/` | `~/.codeium/windsurf/skills/wreck/`, `~/.cline/skills/wreck/`, `~/.roo/skills/wreck/` |

</details>

<details>
<summary>What Is Included Inside the Single Skill (`skills/wreck/`)</summary>

- **1 Entry Point:** [skills/wreck/SKILL.md](skills/wreck/SKILL.md)
- **10 Domain & Workflow Guides (`skills/wreck/references/`):** `operating-workflow.md`, `audit-methodology.md`, `anti-ai-slop-design.md`, `ui-ux-functionality.md`, `security-engineering.md`, `architecture-and-code-quality.md`, `testing-and-reliability.md`, `accessibility-and-performance.md`, `repair-safety.md`, `reporting.md`
- **4 Report Templates (`skills/wreck/assets/templates/`):** `audit-report.md`, `repair-plan.md`, `design-review.md`, `release-readiness.md`
- **2 Worked Examples (`skills/wreck/assets/examples/`):** `sample-findings.md`, `example-audit-report.md`
- **2 Helper Scripts (`skills/wreck/scripts/`):** `wreck_recon.py`, `install_skill.py`

</details>

<details>
<summary>Run the Deterministic Validation &amp; Test Suite Locally</summary>

```bash
python -B tests/validate_skill.py
python -B tests/compatibility/verify_install.py
python -B -m unittest tests/test_wreck_recon.py -v
python -B -m unittest discover -s tests/fixtures/01-design-slop-repaired -p "test_*.py" -v
python -B -m unittest discover -s tests/fixtures/05-mixed-existing-project -p "test_*.py" -v
python -B -m unittest discover -s tests/fixtures/07-fullstack-api-and-ui -p "test_*.py" -v
python -B -m unittest discover -s tests/fixtures/07-fullstack-api-and-ui-repaired -p "test_*.py" -v
python -B -m unittest discover -s tests/fixtures/09-mode3-build-without-slop -p "test_*.py" -v
```

</details>

---

## Shorthand commands

Trigger WRECK in any coding agent using short commands or natural language:

| Command | Operating Mode | What WRECK Does |
|---|---|---|
| `WRECK audit` / `/wreck audit` | **Mode 1: Existing-Project Audit** | Read-only inspection across all 9 domains. Modifies `0` files. |
| `WRECK fix` / `/wreck fix` | **Mode 2: Audit &amp; Repair** | Audits, prioritizes by risk, applies minimal reversible fixes while preserving uncommitted user work, and verifies. |
| `WRECK build: <feature>` | **Mode 3: Build Without Slop** | Designs and builds new features in vertical slices with fitted tokens, security checks, and unit tests. |
| `WRECK ui` | **Mode 4: Targeted UI/UX &amp; A11Y Review** | Strips generic AI design slop, fake metrics, dead buttons, and WCAG 2.2 AA barriers. |
| `WRECK sec` | **Mode 4: Targeted Security Review** | Audits against OWASP Top 10:2025 &amp; ASVS 5.0.0 (`[REDACTED]` secret hygiene, BOLA/IDOR, injections). |
| `WRECK arch` | **Mode 4: Targeted Architecture Review** | Reviews module coupling, DB transaction safety, check-then-act races, and vacuous tests without premature microservice bloat. |
| `WRECK gate` / `/wreck gate` | **Mode 5: Final Quality Gate** | Release readiness gate reporting verified `Passed`/`Failed` checks and honest `Not checked` items. |

---

## Project structure

```text
WRECK/
├── skills/wreck/               # Canonical Agent Skill source of truth (SKILL.md, references/, assets/, scripts/)
├── .agents/skills/wreck/       # Pre-populated universal cross-agent discovery (Codex, OpenCode, Gemini, Copilot)
├── .claude/skills/wreck/       # Pre-populated Claude Code project skill
├── .codex/skills/wreck/        # Pre-populated OpenAI Codex project skill
├── .opencode/skills/wreck/     # Pre-populated OpenCode project skill
├── .gemini/skills/wreck/       # Pre-populated Gemini CLI / Antigravity project skill
├── .cursor/skills/wreck/       # Pre-populated Cursor project skill
├── .windsurf/skills/wreck/     # Pre-populated Windsurf project skill
├── .cline/skills/wreck/        # Pre-populated Cline project skill
├── .roo/skills/wreck/          # Pre-populated Roo Code project skill
├── .github/                    # GitHub Copilot skill (.github/skills/wreck/), CI workflows & templates
├── tests/                      # Package validator, multi-agent install smoke test, recon tests & fixtures 01–09
├── docs/                       # Methodology, Before & After, Compatibility, Evaluation, Roadmap & SVG assets
├── README.md
├── CONTRIBUTING.md
├── SECURITY.md
├── CODE_OF_CONDUCT.md
├── CHANGELOG.md
└── LICENSE
```

## Contributing

Contributions follow a Test-Driven Documentation workflow (`RED → GREEN → REFACTOR`) outlined in [CONTRIBUTING.md](CONTRIBUTING.md). Security reports should follow the private disclosure policy in [SECURITY.md](SECURITY.md). See [docs/roadmap.md](docs/roadmap.md) for upcoming `v1.0.0` milestones.

## License

Licensed under the [Apache License 2.0](LICENSE).

<br />

<p align="center">
  <strong>WRECK — Destroy AI slop. Demand better software.</strong><br />
  <sub>Built for engineers who expect more than code that merely compiles.</sub>
</p>
