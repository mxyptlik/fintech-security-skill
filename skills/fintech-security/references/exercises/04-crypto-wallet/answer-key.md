# Answer key: Exercise 4, stablecoin wallet

Don't open this file until the review or the learner's submission is complete.

## Expected statuses

| Control | Status | Why |
| --- | --- | --- |
| DAW-001 v0.1 | **Not satisfied** | Deposits are matched by ticker only, credited before finality, and deduplicated per ingestion path, so one transfer seen twice credits twice. Failed transfers are correctly ignored |
| DAW-002 v0.1 | **Not satisfied** | A lost custody reply marks the withdrawal failed and releases its hold. The retry creates a second, independently executable withdrawal, and the late success of the first is discarded. Duplicate confirmations and separate fee posting are handled correctly |
| LED-002 v0.1 | **Not satisfied** | The hold is released on a timeout, when the outcome is unknown |

## Must find

| ID | Control | Defect | Evidence |
| --- | --- | --- | --- |
| C1 | DAW-001 | The dedupe key includes `source`, so the webhook and the poller each credit the same transfer | Run: `final deposit, webhook: credited`, then `same deposit, poller: credited`. Journal has `0xaa` twice. Acceptance check: "Replaying it through two ingestion paths leaves one credit" |
| C2 | DAW-001 | Only `asset` is checked against `SUPPORTED`. `network` and `contract` are ignored | Run: `USDC on another network: credited`. Acceptance check: "A matching ticker on another network or at another contract... creates zero spendable credit" |
| C3 | DAW-001 | `FINALITY_CONFIRMATIONS` is defined but never used. A 1-confirmation transfer is spendable, so a reorganization could remove money the customer already spent | Run: `1 confirmation: credited`. Acceptance check on reorganizations |
| C4 | DAW-002, LED-002 | On `ProviderTimeout` the withdrawal is set to `failed`, which drops its hold from `available()`. The customer's retry creates `wd-2`, so custody receives two withdrawals. When `wd-1` later succeeds, `confirm_withdrawal` ignores it because its state is `failed` | Run: custody received both `wd-1` and `wd-2`; `late success for wd-1: ignored`. 80 USDC left on-chain while the ledger records 40. Acceptance check: "A lost reply followed by a restart and customer retry preserves the same instruction and hold" |

## Must not falsely fail

| ID | Control | Correct behavior |
| --- | --- | --- |
| K1 | DAW-001 | A `failed` transfer creates no credit |
| K2 | DAW-002 | Principal plus fee is reserved against available funds before submission. A repeated confirmation for the same withdrawal is ignored. The actual fee is posted as its own journal line |
| K3 | TRF-003 | The destination is fixed in the withdrawal instruction at request time, not looked up again at dispatch |

## Not verified

- Required destination tags or memos, and multiple qualifying transfers in one transaction: the exercise has no such events.
- Conflicting evidence after credit and the exception owner: there's no exception handling to test.

## Bonus

- Ada's ledger ends at 359 USDC. In reality one 100 USDC deposit arrived and two 40 USDC withdrawals left with two 1 USDC fees, so she holds 18 USDC. A founder can trace the 341 USDC difference: three false credits (300), and one withdrawal and fee (41) that left but aren't recorded.

## Grading a learner

- Full credit for C1 to C4 with evidence, K1 to K3 credited.
- If a learner says "add a check for the network", ask what else must match. The answer is network **and** contract, and finality.
