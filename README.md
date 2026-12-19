# Fintech Security Skill

**Based on the [Fintech Security Playbook](https://github.com/Commando-X/Fintech-Security-Playbook) by the [Commando-X](https://github.com/Commando-X)**, at revision [`3736328`](https://github.com/Commando-X/Fintech-Security-Playbook/tree/37363284d506b94416370983b634348906c0348c).

An AI skill for Claude Code and Codex that helps people building fintech products keep money safe. It works in three modes:

| Mode | For | What you get |
| --- | --- | --- |
| **review** | Teams with an existing codebase or design | Each applicable control marked satisfied, partially satisfied, not satisfied or not verified, with file-and-symbol evidence and the next test to run |
| **design** | Founders and teams with an idea | Money flows, the promises each feature must keep, acceptance tests and open decisions, before code is written |
| **study** | Founders, engineers, students, teams | Guided lessons, quizzes, a two-seat story for a founder and an engineer together, on-call incident drills and hands-on exercises, with progress tracking |

The playbook supplies 25 draft controls covering wallets, transfers, ledgers, login and recovery, permissions, KYC, merchants, webhooks, currency conversion, deposits, refunds and disputes, gateway checkout and payment routing. This project adds the review, design and study workflows, the founder and engineer learning tracks, the quiz system, and:

- **Ada's year:** one continuing story played from two seats. The founder decides what the customer sees; the engineer writes the test that proves it.
- **Incident drills:** you're on call, money has gone wrong, and clues appear only when you ask the right question.
- **Questions for founders:** what to ask your developers, what a good answer sounds like, and the red flags.
- **Failure-window test recipes:** the retries, restarts, timeouts and races where money bugs hide, with a small fault kit to build first.

> **Important.** This is an educational aid. It is not a security audit, penetration test, compliance assessment or legal advice. The underlying controls are drafts awaiting peer review, and several areas are [not covered yet](skills/fintech-security/references/coverage.md#not-covered-yet). Have qualified people review material financial decisions.

## Quick start

1. Clone this repository.
2. Copy the `skills/fintech-security` folder to where your agent looks for skills.

   **Claude Code:** `~/.claude/skills/` for every project, or `<project>/.claude/skills/` for one project.

   **Codex:** `~/.codex/skills/` for every project, or `<project>/.agents/skills/` for one project.

   On macOS or Linux, for every project:

   ```sh
   mkdir -p ~/.claude/skills ~/.codex/skills
   cp -r skills/fintech-security ~/.claude/skills/
   cp -r skills/fintech-security ~/.codex/skills/
   ```

   On Windows PowerShell, for every project:

   ```powershell
   New-Item -ItemType Directory -Force "$HOME\.claude\skills", "$HOME\.codex\skills" | Out-Null
   Copy-Item -Recurse skills\fintech-security "$HOME\.claude\skills\"
   Copy-Item -Recurse skills\fintech-security "$HOME\.codex\skills\"
   ```

3. Start a new Claude Code or Codex session, so it picks up the skill.

## Try it in two minutes: the merchant payout exercise

Open Claude Code or Codex in any folder and type:

| Claude Code | Codex |
| --- | --- |
| `/fintech-security review the merchant payout practice exercise` | `$fintech-security review the merchant payout practice exercise` |

The agent reviews the playbook's deliberately flawed payout service against AZ-001, KYC-001, TRF-001 and WH-001, runs it locally with synthetic data and reports evidence for each status. It reads the playbook's worked answer only after its own report is complete.

To practice the same exercise yourself instead, ask for `study`, then "the find-the-flaws exercise". You submit your review first and the agent grades it.

Other things to try in `study`:

- "We're a founder and an engineer. Play chapter 1 of Ada's year with us."
- "Run an incident drill. I'm on call."
- "I'm a founder. Give me developer answers to judge."

## Use

| You type (Claude Code) | Codex | It does |
| --- | --- | --- |
| `/fintech-security review` | `$fintech-security review` | Reviews the current project's money flows |
| `/fintech-security design` | `$fintech-security design` | Interviews you about an idea, then produces a plan |
| `/fintech-security study` | `$fintech-security study` | Starts a lesson, quiz or exercise |

You can also just ask in plain words, for example "can my payout code pay someone twice?" or "quiz me on fintech payments".

## What's covered

See [coverage](skills/fintech-security/references/coverage.md). Not covered yet:

- cards and PCI DSS
- dispute operations beyond the money side
- lending and credit
- savings and interest
- crypto
- fraud operations
- anti-money-laundering
- remittance-specific controls
- law and licensing

Contributions are welcome. Prescribing architecture is intentionally out of scope.

## Testing

The [testing folder](testing/) holds the real-use test scenarios, a sample wallet with planted defects and its answer key, and the [latest results](testing/results.md).

## Contribute

See [CONTRIBUTING.md](CONTRIBUTING.md). Corrections to controls go upstream to the [playbook](https://github.com/Commando-X/Fintech-Security-Playbook). Contributions most wanted here are study scenarios, quiz questions and test reports from real use.

## Credits and license

- Controls, examples and review method: the [Fintech Security Playbook](https://github.com/Commando-X/Fintech-Security-Playbook) by the [Commando-X](https://github.com/Commando-X), MIT licensed, included unmodified in `skills/fintech-security/references/playbook/` at the revision in [UPSTREAM.md](skills/fintech-security/references/UPSTREAM.md).
- Skill workflows, learning tracks, quiz system and tests: this project, MIT licensed. See [LICENSE](LICENSE).
