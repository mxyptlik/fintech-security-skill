# Exercise library

Hands-on exercises built on the playbook's controls. Each one is a small fictional service with planted defects **and** correct parts, so a good review has to find the problems without inventing false ones. Every planted defect is a failed acceptance check from a named control, and every answer key quotes that check.

| # | Exercise | Level | Time | Controls | Good first exercise for |
| --- | --- | --- | --- | --- | --- |
| 1 | [Merchant payouts](01-merchant-payout/brief.md) (the playbook's own) | Beginner | 20 to 30 min | AZ-001, KYC-001, TRF-001, WH-001 | Everyone |
| 2 | [Tradewind wallet](02-tradewind-wallet/brief.md) | Intermediate to advanced | 45 to 60 min | Banking and payments profile: choose the controls yourself | Engineers building a wallet |
| 3 | [Refunds and disputes](03-refunds-disputes/brief.md) | Intermediate | 30 to 45 min | RFD-001, DSP-001 | Merchant platforms and gateways |
| 4 | [Stablecoin wallet](04-crypto-wallet/brief.md) | Intermediate | 30 to 45 min | DAW-001, DAW-002, LED-002 | Crypto and stablecoin products |
| 5 | [Limits, holds and account gating](05-limits-and-gating/brief.md) | Intermediate | 30 min | FCR-001, KYC-004 | Transfer apps with several channels |
| 6 | [Privacy and identity lookups](06-privacy-and-lookups/brief.md) | Beginner to intermediate | 20 to 30 min | AZ-004, KYC-003 | Developers new to fintech |
| 7 | [Infrastructure around money](07-infrastructure/brief.md) | Intermediate to advanced | 30 to 45 min | INF-001 to INF-004 | Platform and DevOps engineers |

Each folder has a `brief.md` (the scenario and the task), the service or configuration, and an `answer-key.md`. Exercise 1's files are in the [playbook's examples](../playbook/examples/).

## Choosing an exercise

- **Building something?** Pick the exercise closest to the product, using its profile: a wallet (2, 5), a merchant platform or gateway (1, 3), a crypto product (4), anything with personal data (6), anything deployed on servers (7).
- **New to fintech?** Start with 1 or 6. They need no background.
- **Founder?** Any exercise works as a guided walkthrough: the tutor runs the service and the founder decides what each output means for customers.

## Running an exercise

### In study mode: the learner reviews

1. Ask about the learner's product. If they have one, retell the brief's scenario in their product's terms: their names, amounts and features. The defects and the answer stay the same. If they don't, use the brief's everyday version first, then the scenario.
2. Give the learner the brief and the files. Offer to run the service for them and show the output.
3. Wait for their submission: a status, evidence and how they know, for each control.
4. Only then open `answer-key.md`. Grade control by control: credit what they found, explain what they missed with the evidence, and point out any false failure. Use the key's grading notes.
5. Close with the founder question or test recipe that matches the biggest miss, and offer the next exercise.

### In review mode: the agent reviews

When the user asks to review an exercise ("review exercise 4", "review the stablecoin wallet exercise", "review the merchant payout practice exercise"):

1. Treat the exercise as the user's product. Follow [review mode](../modes/review.md), using the brief for scope and the controls it names.
2. Run the service with synthetic data and add your own probes where useful.
3. **Don't open `answer-key.md`**, or the playbook's `examples/review.md` and `examples/agent-review-results.md` for exercise 1, until your report is complete.
4. Then offer to compare the report with the answer key, and report any difference honestly, including where the key may be wrong.

## How the library grows

Exercises follow the playbook. When the playbook adds a module or control, the matching exercise follows, and the [roadmap](#roadmap) below tracks what's next.

### Roadmap

| Planned | Controls | Status |
| --- | --- | --- |
| Gateway checkout: which order #104 was paid? | TRF-004, WH-001 | Planned |
| Payment switch: Bank A went silent, try Bank B? | TRF-005 | Planned |
| Account recovery and payout takeover | ATH-001, ATH-002, ATH-003 | Planned |
| Merchant onboarding and API keys | MER-001, MER-002, AZ-003 | Planned |
| Currency conversion quotes | FX-001 | Planned |
| Month-end reconciliation | LED-003, WH-002, DEP-001 | Planned |

### Writing a new exercise

Keep the same shape. See the project's CONTRIBUTING.md.

1. **A fictional service** under about 150 lines, standard library only, with a `python service.py` run that shows the behavior.
2. **Planted defects**, each a failed acceptance check from a named control.
3. **Correct parts**, at least two, so a reviewer can't pass by marking everything as failing.
4. **Something not verifiable**, left out on purpose, so "not verified" is a real answer.
5. **A brief** with the scenario, an everyday version for beginners and an "adapt it to your product" note.
6. **An answer key** with expected statuses, evidence, correct parts, not-verified items and grading notes.
