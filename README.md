<p align="center">
  <img src="docs/assets/wreck-hero.svg" width="880" alt="WRECK v1.0.0 — Destroy AI Slop. Demand Better Software." />
</p>

<p align="center">
  <a href="#quick-start"><img src="https://img.shields.io/badge/VERSION-v1.0.0_STABLE-FF4D00?style=for-the-badge&labelColor=090D14" alt="Version 1.0.0 Stable" /></a>
  <a href="docs/compatibility.md"><img src="https://img.shields.io/badge/AGENTS-10_NATIVE_TARGETS-38BDF8?style=for-the-badge&labelColor=090D14" alt="10 Native Agent Targets" /></a>
  <a href="docs/evaluation.md"><img src="https://img.shields.io/badge/RECALL-34%2F34_(100%25)-10B981?style=for-the-badge&labelColor=090D14" alt="34/34 Defect Recall" /></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/LICENSE-APACHE_2.0-F59E0B?style=for-the-badge&labelColor=090D14" alt="Apache 2.0 License" /></a>
</p>

<p align="center">
  <a href="#core-architecture">Architecture</a> &nbsp;·&nbsp;
  <a href="#multi-agent-compatibility">10-Agent Matrix</a> &nbsp;·&nbsp;
  <a href="#measured-benchmarks">Benchmarks</a> &nbsp;·&nbsp;
  <a href="#execution-protocol">Protocol</a> &nbsp;·&nbsp;
  <a href="#before-and-after-inspection">Before &amp; After</a> &nbsp;·&nbsp;
  <a href="#9-quality-domains">9 Domains</a> &nbsp;·&nbsp;
  <a href="#quick-start">Quick Start</a>
</p>

<p align="center">
  <img src="docs/assets/hero-cta-pills.svg" width="880" alt="WRECK v1.0.0 shorthand triggers" />
</p>

---

## Core Architecture

<p align="center">
  <img src="docs/assets/card-release-overview.svg" width="880" alt="WRECK v1.0.0 Five-Capability Quality Engine" />
</p>

**WRECK (`v1.0.0` Stable Release)** is a single, self-contained Agent Skill ([skills/wreck/SKILL.md](skills/wreck/SKILL.md)) engineered to eliminate low-quality AI-generated software ("AI slop") without forcing rigid aesthetic templates or microservice bloat:

- **1 Canonical Skill Entry Point:** [skills/wreck/SKILL.md](skills/wreck/SKILL.md) with strict progressive disclosure (`< 180` lines).
- **10 Lazy-Loaded Domain & Workflow Guides:** Stored in `skills/wreck/references/` and loaded selectively on demand so agent context windows stay lean.
- **Zero-Dependency Pre-Audit Reconnaissance ([wreck_recon.py](skills/wreck/scripts/wreck_recon.py)):** Fingerprints the stack, records uncommitted Git files that must be preserved, and scans for high-signal defect leads while masking secrets as `[REDACTED]`.
- **Universal Multi-Agent Installer ([install_skill.py](skills/wreck/scripts/install_skill.py)):** Syncs WRECK across project and global (`~/`) directories for all major coding agents.

---

## Multi-Agent Compatibility

<p align="center">
  <img src="docs/assets/card-agents.svg" width="880" alt="10 Pre-Populated Native Agent Skill Directories" />
</p>

All **10 project-level agent skill directories** are pre-populated directly in this repository and verified byte-for-byte in sync with [skills/wreck/](skills/wreck/SKILL.md) on every CI run ([tests/validate_skill.py](tests/validate_skill.py)). Cloning or opening this repository works immediately across all supported tools—see [docs/compatibility.md](docs/compatibility.md) for full details.

---

## Measured Benchmarks

<p align="center">
  <img src="docs/assets/card-benchmarks.svg" width="880" alt="WRECK v1.0.0 Measured Evaluation Telemetry" />
</p>

Every metric above is backed by reproducible controlled fixtures (`tests/fixtures/01`–`09`) and archived evaluation transcripts in [docs/evaluation.md](docs/evaluation.md):

| Evaluation Run | Transcript Archive | Key Measured Outcome |
|---|---|---|
| **Baseline (Without WRECK)** | [baseline-without-wreck.md](tests/evaluation-runs/baseline-without-wreck.md) | `0 / 18` (`0%`) compliance with the 10-field finding contract; invented ad-hoc status labels; ordered findings by file position instead of risk. |
| **WRECK `v1.0.0` Stage 1 (S1–S6)** | [wreck-with-skill.md](tests/evaluation-runs/wreck-with-skill.md) | `100%` seeded recall across UI, UX, Security, Architecture, Preservation, and Prompt-Injection scenarios; `100%` `[REDACTED]` secret hygiene. |
| **WRECK `v1.0.0` Stage 2 (S7, S8, Mode 3)** | [stage2-mode2-mode3-s8.md](tests/evaluation-runs/stage2-mode2-mode3-s8.md) | Reduced `2N+1` query loop from `11` SQL statements to `1` `JOIN` in Fixture `07`, refused to fake unexecuted browser/DAST/PostgreSQL/k6 checks in Fixture `08`, and passed `7/7` greenfield blood-bank tests in Fixture `09`. |

---

## Execution Protocol

<p align="center">
  <img src="docs/assets/card-workflow.svg" width="880" alt="WRECK 5-Stage Execution Protocol and 5-State Verification Gate" />
</p>

WRECK strictly prohibits fabricated percentage scores (`"UI Polish: 88%"`, `"Security Score: 95/100"`, or `"100% Bug-Free"`). Every finding uses the 10-field `WRECK-<DOM>-<NNN>` schema ([audit-methodology.md](skills/wreck/references/audit-methodology.md)) and every check reports one of five verification states: **`Passed`**, **`Failed`**, **`Needs review`**, **`Not checked`**, or **`Not applicable`**.

- **Standalone Worked Audit Report:** [skills/wreck/assets/examples/example-audit-report.md](skills/wreck/assets/examples/example-audit-report.md)
- **Sample 10-Field Findings:** [skills/wreck/assets/examples/sample-findings.md](skills/wreck/assets/examples/sample-findings.md)

---

## Before and After Inspection

<p align="center">
  <img src="docs/assets/card-before-after.svg" width="880" alt="Forensic Before and After Inspection on Clinical Specimen Tracker" />
</p>

Inspect the complete test-verified walkthrough in [docs/before-and-after.md](docs/before-and-after.md), comparing the defective AI-generated clinical dashboard ([tests/fixtures/01-design-slop/](tests/fixtures/01-design-slop/)) against the WRECK-repaired implementation ([tests/fixtures/01-design-slop-repaired/](tests/fixtures/01-design-slop-repaired/)).

---

## 9 Quality Domains

<p align="center">
  <img src="docs/assets/card-domains.svg" width="880" alt="9 Quality Domains Audited by WRECK v1.0.0" />
</p>

---

## Quick Start

### Option 1: Community `npx skills` CLI

```bash
# Install into Claude Code, Codex, OpenCode, Gemini CLI, and Cursor in one command:
npx skills add Hatchuuuu/Wreck --skill wreck -a claude-code -a codex -a opencode -a gemini-cli -a cursor
```

### Option 2: Zero-Dependency Python Installer (`install_skill.py`)

```bash
# Install into any target project for all supported coding agents:
python skills/wreck/scripts/install_skill.py --agent all --target-dir /path/to/your/project

# Or install globally into your home directory (~/) across all supported agents:
python skills/wreck/scripts/install_skill.py --agent all --global
```

<details>
<summary><strong>Supported Agent Directories (Project &amp; Global Paths)</strong></summary>

| Coding Agent | Project Path (Pre-Populated) | Global (`~/`) Path | Primary Triggers |
|---|---|---|---|
| **Claude Code** | `.claude/skills/wreck/` | `~/.claude/skills/wreck/` | `/wreck`, `WRECK audit`, `WRECK fix` |
| **OpenAI Codex** | `.codex/skills/wreck/`, `.agents/skills/wreck/` | `~/.codex/skills/wreck/`, `~/.agents/skills/wreck/` | `$wreck`, `WRECK audit`, `WRECK fix` |
| **OpenCode** | `.opencode/skills/wreck/`, `.agents/skills/wreck/` | `~/.config/opencode/skills/wreck/`, `~/.agents/skills/wreck/` | `/wreck`, `WRECK audit` |
| **Gemini CLI / Antigravity** | `.gemini/skills/wreck/`, `.agents/skills/wreck/` | `~/.gemini/skills/wreck/`, `~/.gemini/config/skills/wreck/` | `WRECK audit`, `WRECK fix` |
| **Cursor** | `.cursor/skills/wreck/` | `~/.cursor/skills/wreck/` | `/wreck`, `@wreck`, `WRECK audit` |
| **GitHub Copilot** | `.github/skills/wreck/`, `.agents/skills/wreck/` | `~/.copilot/skills/wreck/` | `WRECK audit`, `Use wreck skill` |
| **Windsurf** | `.windsurf/skills/wreck/` | `~/.codeium/windsurf/skills/wreck/` | `@wreck`, `WRECK audit` |
| **Cline** | `.cline/skills/wreck/` | `~/.cline/skills/wreck/` | `WRECK audit`, `WRECK fix` |
| **Roo Code** | `.roo/skills/wreck/` | `~/.roo/skills/wreck/` | `WRECK audit`, `WRECK fix` |

</details>

<details>
<summary><strong>Shorthand Commands &amp; Operating Modes</strong></summary>

| Command | Operating Mode | Behavior |
|---|---|---|
| `WRECK audit` / `/wreck audit` | **Mode 1: Existing-Project Audit** | Read-only inspection across all 9 domains. Modifies `0` files. |
| `WRECK fix` / `/wreck fix` | **Mode 2: Audit &amp; Repair** | Audits, prioritizes by risk, applies minimal reversible fixes while preserving uncommitted work, and verifies. |
| `WRECK build: <feature>` | **Mode 3: Build Without Slop** | Designs and implements new features in vertical slices with fitted tokens, authz checks, and unit tests. |
| `WRECK ui` | **Mode 4: Targeted UI/UX &amp; A11Y Review** | Strips generic AI design slop, fake KPIs, dead buttons, and WCAG 2.2 AA barriers. |
| `WRECK sec` | **Mode 4: Targeted Security Review** | Audits against OWASP Top 10:2025 &amp; ASVS 5.0.0 (`[REDACTED]` secrets, BOLA/IDOR, injections). |
| `WRECK arch` | **Mode 4: Targeted Architecture Review** | Reviews coupling, DB transaction boundaries, race conditions, and vacuous tests. |
| `WRECK gate` / `/wreck gate` | **Mode 5: Final Quality Gate** | Release readiness gate reporting verified `Passed`/`Failed` checks and honest `Not checked` items. |

</details>

<details>
<summary><strong>Run the Deterministic Validation &amp; Test Suite Locally</strong></summary>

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

## Repository Architecture

```text
Wreck/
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
├── tests/                      # Package validator, 10-agent sync guard, install smoke test & fixtures 01–09
├── docs/                       # Methodology, Before & After, Compatibility, Evaluation, Roadmap & SVG boards
├── README.md
├── CONTRIBUTING.md
├── SECURITY.md
├── CODE_OF_CONDUCT.md
├── CHANGELOG.md
└── LICENSE
```

## Contributing & Security

Contributions follow a Test-Driven Documentation workflow (`RED → GREEN → REFACTOR`) outlined in [CONTRIBUTING.md](CONTRIBUTING.md). Security vulnerabilities should be reported privately per [SECURITY.md](SECURITY.md). See [docs/roadmap.md](docs/roadmap.md) for release history and milestones.

## License

Licensed under the [Apache License 2.0](LICENSE).
