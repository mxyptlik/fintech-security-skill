# Failure-window test recipes

Most money bugs live in **failure windows**, the moments between two steps: after the provider accepted but before we heard back, between the debit and the credit, between two identical requests. Happy-path tests rarely open those windows. These recipes do.

Use this file:

- in **review** mode, to choose the next test for a "not verified" or "partially satisfied" control
- in **design** mode, to build the test plan
- in **study** mode, for engineer lessons and the engineer seat of a story

Each recipe is language-neutral. Adapt it to the project's own test framework. Use synthetic data and local doubles only, never live providers or real accounts.

## The fault kit

A small set of test doubles opens most windows. Suggest building these first.

| Double | Modes it needs | Opens the window for |
| --- | --- | --- |
| Fake provider | succeed, fail finally, accept then lose the reply (timeout), reply twice, reply late | TRF-001, LED-002, TRF-005, RFD-001 |
| Event sender | send a signed event, an unsigned one, a duplicate, an older event after a newer one, an event for another account | WH-001, WH-002, DEP-001, DSP-001, TRF-004 |
| Crash point | stop the process between two named steps, then restart | LED-001, TRF-001, WH-002 |
| Racer | fire N identical or competing requests at the same moment | TRF-001, TRF-002, LED-001, RFD-001, TRF-005 |
| Clock | move time past an approval, quote, freshness window or deadline | ATH-001, FX-001, WH-002, DSP-001 |
| Report file | a bank or provider settlement report with matches, mismatches and missing lines | LED-003, DEP-001, WH-002 |

## Recipes

| Window | Arrange | Act | Assert | Control |
| --- | --- | --- | --- | --- |
| Double request | Wallet with ₦4,000 | Send the same ₦2,500 instruction twice at once, and again after a restart | One debit, one provider call, the same transfer returned each time | [TRF-001](playbook/controls/transfers-payments/TRF-001.md) |
| Changed retry | An accepted instruction | Retry with the same key but a different recipient | Conflict. Balances unchanged | [TRF-001](playbook/controls/transfers-payments/TRF-001.md) |
| Lost reply | Fake provider accepts, then times out | Let the worker restart and an operator retry | Still pending. No second payment. Funds still reserved. The late success closes the original once | [TRF-001](playbook/controls/transfers-payments/TRF-001.md), [LED-002](playbook/controls/wallets-ledgers/LED-002.md) |
| Fee and race | ₦3,000 available, ₦50 fee | ₦2,950 once. Then fresh: ₦2,950.01. Then two ₦2,000 at once | First passes once. Second declined. At most one of the pair funded | [TRF-002](playbook/controls/transfers-payments/TRF-002.md) |
| Bad amounts | Any wallet | Zero, negative, too many decimals, wrong currency | Nothing changes: no balance change, hold or job | [TRF-002](playbook/controls/transfers-payments/TRF-002.md) |
| Half a transfer | Crash point between debit and credit | Transfer ₦2,500, crash, restart | Both postings present or both absent | [LED-001](playbook/controls/wallets-ledgers/LED-001.md) |
| Hold lifecycle | ₦4,000 posted | Payout ₦2,500, then duplicate confirmations; separately, a timeout | After settlement: ₦1,500, one debit, no open hold. After timeout: ₦1,500 available and an owned case | [LED-002](playbook/controls/wallets-ledgers/LED-002.md) |
| Same totals, different payments | Report whose total matches the ledger but whose references differ | Reconcile | Exceptions raised despite equal totals. Re-import creates no duplicate correction | [LED-003](playbook/controls/wallets-ledgers/LED-003.md) |
| Event trust | A pending payment | Send unsigned, wrong-amount, duplicate and older-after-newer events | Only the matching verified event settles it, once, in the right final state | [WH-001](playbook/controls/webhooks-integrations/WH-001.md) |
| Missing event | Provider settles but the event never arrives | Run reconciliation | The gap is found, and the original transaction completes | [WH-002](playbook/controls/webhooks-integrations/WH-002.md) |
| Stolen session | Signed-in session | Change the payout account with no fresh approval, an expired one, a reused one | Destination unchanged every time | [ATH-001](playbook/controls/authentication/ATH-001.md) |
| Who can spend | Owner, view-only delegate, other tenant, revoked delegate | Each starts a debit | Only the owner succeeds. No debit or job for the others | [AZ-001](playbook/controls/authorization/AZ-001.md) |
| Tier gate | Approved, pending, failed, suspended applicants | Each requests a payout. Then replay an old approval for the suspended one | Only approved succeeds. The suspension holds | [KYC-001](playbook/controls/kyc-onboarding/KYC-001.md) |
| Refund race | ₦10,000 payment, ₦6,000 already refunded | Refund ₦4,000.01. Then two ₦3,000 at once | Declined. At most one reserved | [RFD-001](playbook/controls/refunds-disputes/RFD-001.md) |
| Dispute replay | Payment with a ₦4,000 refund | Send the same chargeback notice twice, then mark the case won with no funds returned | One case, one posting. No spendable credit until funds return | [DSP-001](playbook/controls/refunds-disputes/DSP-001.md) |
| Paid by redirect | Checkout for order #104 at the bookshop | Browser return only. Then a confirmation for another merchant's #104 | Zero paid transitions | [TRF-004](playbook/controls/transfers-payments/TRF-004.md) |
| Premature reroute | Bank A accepts, reply lost | Restart and operator retry | Zero dispatches to Bank B | [TRF-005](playbook/controls/transfers-payments/TRF-005.md) |
| Stale quote | A US$10 quote | Accept after expiry, or with a changed fee | No debit, no payout | [FX-001](playbook/controls/currency-conversion/FX-001.md) |
| Double deposit | A ₦5,000 deposit | Process the callback and the report at the same time | One credit to the intended wallet | [DEP-001](playbook/controls/deposits-withdrawals/DEP-001.md) |
| Oversharing | A synthetic provider record with an extra field | Call the beneficiary search and receipt endpoints | Only the configured confirmation fields. The new field appears nowhere | [AZ-004](playbook/controls/authorization/AZ-004.md) |
| Fishing lookups | Reviewer with one assigned case | Look up the case's applicant, then an unrelated identifier, then a known and an unknown one | One provider call. Denials identical for known and unknown | [KYC-003](playbook/controls/kyc-onboarding/KYC-003.md) |
| Timeout opens the door | Applicant in a market requiring prior verification | The verification provider times out; try the app, the API and a staff tool | No account, balance or payout job on any path | [KYC-004](playbook/controls/kyc-onboarding/KYC-004.md) |
| Two-channel limit | 20 units of shared allowance | 15 from the app and 15 from the API at once; restart during a policy hold | At most one dispatch. Zero submissions while held | [FCR-001](playbook/controls/financial-crime/FCR-001.md) |
| Wrong chain, same ticker | A USDC deposit address on one network | Send events for USDC on another network, a failed transfer, a reorganized one, and one replayed through two ingestion paths | Only the final matching transfer credits, once | [DAW-001](playbook/controls/digital-asset-wallets/DAW-001.md) |
| Silent custody | A 40 USDC withdrawal; custody partner accepts then goes silent | Restart and customer retry; then a late success, replayed | One instruction, one hold, one delivery, fee posted separately | [DAW-002](playbook/controls/digital-asset-wallets/DAW-002.md) |
| Header spoofing | A service behind the API gateway | Send a request with a caller-set admin role header, and one without actor context | No privileged access. No payment job | [INF-001](playbook/controls/infrastructure/INF-001.md) |
| Blast radius | Reporting workload identity and network policy | Try to update the settlement deployment and reach the ledger database | Both denied, by a component you can show enforces it | [INF-003](playbook/controls/infrastructure/INF-003.md), [INF-004](playbook/controls/infrastructure/INF-004.md) |

## What developers most often miss

- **Testing the retry, not the request.** Almost every recipe above sends something twice.
- **In-memory protection.** A dictionary or cache that forgets on restart doesn't prevent duplicates.
- **Check, then act.** Reading the balance and then debiting in a separate step lets two requests both pass.
- **Treating a timeout as a failure.** A timeout means "unknown", and unknown money must stay reserved.
- **Trusting the signature alone.** A genuine event can still be for a different payment, amount or account.
- **Equal totals.** Matching sums can hide two offsetting errors. Match references.

## Reporting a test

When a recipe is run, report it as the playbook asks: what was exercised, what was only inspected, and what stays an open question for another service's owner.
