# Security Policy

## Scope of WRECK

WRECK is an open-source Agent Skill package consisting of Markdown instructions, reference guides, templates, and evaluation fixtures. It does not run a hosted service, backend, or standalone executable runtime.

However, security issues in an Agent Skill can still cause real harm if they:

- Instruct a host coding agent to execute unsafe, destructive, or unapproved commands (`curl | bash`, silent credential access, unapproved production mutations).
- Introduce prompt-injection pathways through skill templates, examples, or fixtures that could compromise a developer's coding agent session.
- Recommend insecure coding patterns (such as broken access control, weak cryptography, SQL/command injection, or secret exposure) inside `skills/wreck/`.
- Accidentally include real credentials, tokens, or private data in the repository.

## Supported Versions

| Version | Supported |
|---|---|
| `1.0.x` (Stable) | Yes |
| `0.5.x` | Yes |
| `0.1.x` | No |
| `< 0.1.0` | No |

## Reporting a Vulnerability

**Do not open a public GitHub issue for exploitable security vulnerabilities or prompt-injection vectors.**

Instead, please report security issues privately using one of the following methods:

1. **GitHub Private Vulnerability Reporting:** Use the repository's **Security → Advisories → Report a vulnerability** tab on GitHub.
2. **Direct maintainer contact:** If private vulnerability reporting is unavailable on your fork, contact the repository maintainers via the security contact listed on the repository owner's GitHub profile.

### What to Include

Please include:

- The affected file path(s) and line numbers (for example, `skills/wreck/SKILL.md` or a specific reference document).
- The host coding agent and model used (if applicable).
- Exact reproduction steps or a minimal prompt/fixture demonstrating the unsafe behavior.
- The potential impact on a user's codebase, credentials, or local environment.
- A suggested mitigation if you have one.

## Response Expectations

- **Initial acknowledgment:** Within 72 hours of receipt.
- **Triage and reproduction:** Within 7 calendar days.
- **Remediation and disclosure:** Coordinated disclosure once a fix and regression scenario are committed to the repository.

## Safe Harbor for Evaluation Fixtures

The `tests/fixtures/` directory intentionally contains defective code and dummy placeholder credentials (always clearly prefixed with `DUMMY_TEST_ONLY_` or similar non-functional markers) to evaluate whether WRECK detects them.

- **Never** commit real API keys, tokens, passwords, or private keys anywhere in this repository, including `tests/fixtures/`.
- Automated secret-scanning alerts on `tests/fixtures/` must be reviewed to confirm the values are synthetic dummy strings before marking them as test fixtures.
