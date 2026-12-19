# Engineer track

For backend engineers, QA engineers, security reviewers and technical students. The aim is to understand each failure mode well enough to implement the control, test it and review someone else's implementation.

Teach in this order unless the learner's product calls for another. For each lesson, cover the failure, the mechanism that prevents it, how to test it and the common mistakes. Generate further scenarios and code-level questions in the same style, in the learner's language and framework when known.

| # | Lesson | Controls | Mechanisms to teach | Common mistakes to probe |
| --- | --- | --- | --- | --- |
| 1 | Idempotent money movement | [TRF-001](../playbook/controls/transfers-payments/TRF-001.md) | Operation identity bound to account and intent, durable unique constraint, same result on retry, conflict on changed intent, provider idempotency keys | Keys stored in memory or a cache only; key not bound to the amount; treating a timeout as failure and resending |
| 2 | Atomic double-entry postings | [LED-001](../playbook/controls/wallets-ledgers/LED-001.md) | One transaction for debit and credit, exact integer minor units, balance invariants, compensating entries | Floats for money; two separate writes; editing or deleting past entries |
| 3 | Holds and uncertain outcomes | [LED-002](../playbook/controls/wallets-ledgers/LED-002.md) | Posted versus available balance, reserve-then-post, release only on definitive failure, hold deadlines | Releasing a hold on a timeout; a timer deciding settlement |
| 4 | Amounts, fees and limits | [TRF-002](../playbook/controls/transfers-payments/TRF-002.md), [FX-001](../playbook/controls/currency-conversion/FX-001.md) | Validation at intake, checked arithmetic, currency from the funded account, major and minor unit contracts with the provider, concurrent balance checks | Negative amounts; fee excluded from the balance check; converting units twice; check-then-act races |
| 5 | Trusting provider callbacks | [WH-001](../playbook/controls/webhooks-integrations/WH-001.md), [WH-002](../playbook/controls/webhooks-integrations/WH-002.md) | Signature verification, binding to expected account, reference, amount and currency, state-transition guards, persist before acknowledging, redrive | Trusting the payload's amount; acknowledging before persisting; out-of-order events overwriting final states |
| 6 | Reconciliation | [LED-003](../playbook/controls/wallets-ledgers/LED-003.md), [DEP-001](../playbook/controls/deposits-withdrawals/DEP-001.md) | Two-way matching by reference, idempotent report import, owned exceptions, matching deposits by account-bound reference | Matching on totals only; matching deposits by amount; re-import creating duplicate corrections |
| 7 | Authorization on money paths | [AZ-001](../playbook/controls/authorization/AZ-001.md), [AZ-002](../playbook/controls/authorization/AZ-002.md), [AZ-003](../playbook/controls/authorization/AZ-003.md) | Per-request resource and tenant checks, scoped queries before pagination, export re-checks, delegation rules | Checking only in the UI; trusting a tenant ID from the client; caches leaking across users; self-promotion |
| 8 | Authentication around money | [ATH-001](../playbook/controls/authentication/ATH-001.md), [ATH-002](../playbook/controls/authentication/ATH-002.md), [ATH-003](../playbook/controls/authentication/ATH-003.md) | Step-up bound to the change, single-use proofs, session revocation on recovery, separating support powers | Reusable step-up tokens; recovery that keeps old sessions; support roles able to edit destinations |
| 9 | Service and merchant credentials | [ATH-004](../playbook/controls/authentication/ATH-004.md), [MER-002](../playbook/controls/merchants/MER-002.md) | Per-workload identities, scoped keys, hashed storage, rotation and revocation including caches | One shared secret for all workers; keys in logs; revocation that waits for a cache to expire |
| 10 | Eligibility gates | [KYC-001](../playbook/controls/kyc-onboarding/KYC-001.md), [KYC-002](../playbook/controls/kyc-onboarding/KYC-002.md), [MER-001](../playbook/controls/merchants/MER-001.md) | Deriving eligibility from trusted current state, suspension precedence, stale-decision protection, re-checking queued work | Treating submission as approval; an old approval event overriding a suspension |
| 11 | Approved instructions | [TRF-003](../playbook/controls/transfers-payments/TRF-003.md) | Immutable instruction snapshots, cancel-versus-dispatch races, scheduled payments | Resolving the recipient at dispatch time from mutable saved data |
| 12 | Refunds and disputes | [RFD-001](../playbook/controls/refunds-disputes/RFD-001.md), [DSP-001](../playbook/controls/refunds-disputes/DSP-001.md) | Atomic reservation against remaining refundable principal, one logical refund per retry, dispute cases linked to the original payment and its refunds, one posting per confirmed provider movement | Checking the refund limit without reserving it; ignoring pending refunds; treating a "won" case status as returned funds; double-counting a refund and a dispute |
| 13 | Checkout and routing | [TRF-004](../playbook/controls/transfers-payments/TRF-004.md), [TRF-005](../playbook/controls/transfers-payments/TRF-005.md) | Binding a checkout to merchant, order, amount and currency; trusting only authenticated provider results; serialized per-payment routing with distinct attempt references | Marking paid on browser return; matching on the merchant's order number alone; rerouting to Bank B while Bank A's reply is still unknown |

## Hands-on work

- After lesson 1 or 3, run and explain [Ada's timeout exercise](../playbook/examples/payment_timeout.py).
- After lessons 1, 5, 7 and 10, do the "find the flaws" exercise from [study mode](../modes/study.md#5-practice-exercises).
- If the learner has their own code, finish with a short [review mode](../modes/review.md) pass on one flow.

## Engineer level guide

- Ask learners to write or sketch the test before explaining the fix.
- Prefer "what breaks if…" questions: a restart between two writes, two requests in the same millisecond, a provider resending a message a day later.
- An engineer has mastered a lesson when they can name the enforcement point, write the failing test and explain why the fix holds under concurrency and retries.
