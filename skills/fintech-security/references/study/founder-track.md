# Founder track

For founders, product managers, operations leads and investors. The aim is to recognize how money goes wrong and to ask the team the right questions. No code required.

Teach in this order unless the learner's product calls for another. Each lesson names a sample opening scenario and the takeaway question the founder should be able to ask their team. Generate further scenarios in the same style.

| # | Lesson | Control | Opening scenario | Question the founder should ask their team |
| --- | --- | --- | --- | --- |
| 1 | Paying once, even when the phone drops | [TRF-001](../playbook/controls/transfers-payments/TRF-001.md) | Ada taps Send for ₦2,500, loses signal and taps again. | "Show me that a retry after a lost connection pays once." |
| 2 | Money that is promised but not yet gone | [LED-002](../playbook/controls/wallets-ledgers/LED-002.md) | The provider never replies. What should Ada's balance show? | "What does the customer see while a payout is uncertain, and who resolves it?" |
| 3 | Is a "paid" message real? | [WH-001](../playbook/controls/webhooks-integrations/WH-001.md) | A message arrives saying an invoice is paid. Who sent it? | "How do we know a payment notification is genuine and belongs to this payment?" |
| 4 | Fees count, and negatives don't exist | [TRF-002](../playbook/controls/transfers-payments/TRF-002.md) | Ada has ₦3,000 and the fee is ₦50. Can she send ₦3,000? | "Do we check the balance after fees, and reject zero and negative amounts?" |
| 5 | Who may spend this money | [AZ-001](../playbook/controls/authorization/AZ-001.md) | A bookkeeper can see two shops but pay bills for only one. | "Where do we check that this person may spend from this account?" |
| 6 | Changing where payouts go | [ATH-001](../playbook/controls/authentication/ATH-001.md) | A shop tablet is left signed in at the counter. | "What fresh proof do we require before a payout destination changes?" |
| 7 | Lost phone, safe payouts | [ATH-002](../playbook/controls/authentication/ATH-002.md) | A caller says they're Ada and lost their phone. | "Can support restore access without being able to redirect payouts?" |
| 8 | Submitted is not approved | [KYC-001](../playbook/controls/kyc-onboarding/KYC-001.md) | A shop uploaded documents on Friday. Can it get paid out Saturday? | "What exactly turns payouts on, and can a pending review do it?" |
| 9 | When the bank disagrees | [LED-003](../playbook/controls/wallets-ledgers/LED-003.md) | The wallet shows one payment and the bank report shows two. | "How often do we reconcile with the bank, and who owns mismatches?" |
| 10 | Approve exactly what was shown | [TRF-003](../playbook/controls/transfers-payments/TRF-003.md) | Someone edits the saved supplier account after Ada approves. | "Can anything change a payment after the customer approves it?" |
| 11 | Merchants and their software | [MER-001](../playbook/controls/merchants/MER-001.md), [MER-002](../playbook/controls/merchants/MER-002.md) | A bookkeeping app's key can read sales. Can it send money? | "What can each API key do, and how fast can we revoke one?" |
| 12 | Other currencies | [FX-001](../playbook/controls/currency-conversion/FX-001.md) | Ada pays in naira and her supplier receives dollars. | "Can the payout ever exceed what the customer approved?" |
| 13 | Refunds that add up | [RFD-001](../playbook/controls/refunds-disputes/RFD-001.md) | Ada paid ₦10,000. Two support agents each approve a refund on the same afternoon. | "Can two refunds together return more than the customer paid?" |
| 14 | When the bank disputes it too | [DSP-001](../playbook/controls/refunds-disputes/DSP-001.md) | The shop refunded Ada ₦4,000, then her bank disputes the full ₦10,000. | "When a dispute arrives, can support see earlier refunds, and who owns the deadline?" |
| 15 | Which order was paid? (gateways) | [TRF-004](../playbook/controls/transfers-payments/TRF-004.md) | Two shops both have an order #104. Ada pays the bookshop. | "What proves a payment belongs to this merchant's order, not just any order #104?" |
| 16 | Showing only what's needed | [AZ-004](../playbook/controls/authorization/AZ-004.md) | Ada confirms a supplier's account before paying. The screen shows the supplier's name, ID number, birth date and balance. | "What does each screen, receipt and log reveal about someone who isn't the user?" |
| 17 | Who may look someone up | [KYC-003](../playbook/controls/kyc-onboarding/KYC-003.md) | A reviewer types a friend's ID number into the onboarding tool, just to see what comes back. | "Can staff run an identity lookup without an assigned case, and does each lookup cost us money?" |
| 18 | Open the account, or let money leave? | [KYC-004](../playbook/controls/kyc-onboarding/KYC-004.md) | Ada saves her application, and verification times out. The app opens her wallet anyway. | "Which actions does each verification state allow, and is that the same in the app, the API and staff tools?" |
| 19 | Limits and suspicious activity | [FCR-001](../playbook/controls/financial-crime/FCR-001.md) | A customer with 20 units of daily allowance left sends 15 from the app and 15 from the API at the same moment. | "Can two channels together exceed a limit, and who owns a flagged case?" |
| 20 | Crypto deposits | [DAW-001](../playbook/controls/digital-asset-wallets/DAW-001.md) | Ada deposits 100 USDC. Her friend says it's "on the blockchain", so it's spendable now. | "When exactly does a deposit become spendable, and what if it's on the wrong network?" |
| 21 | Crypto withdrawals | [DAW-002](../playbook/controls/digital-asset-wallets/DAW-002.md) | Ada withdraws 40 USDC. The custody partner goes silent, and support suggests sending it again. | "If a crypto withdrawal's status is unknown, what stops us sending it twice? On-chain, it can't be pulled back." |
| 22 | The servers behind the app | [INF-001](../playbook/controls/infrastructure/INF-001.md) to [INF-004](../playbook/controls/infrastructure/INF-004.md) | A reporting service that only reads balances can also call the payout API, and anyone on the office network can reach the ledger database. | "If one small service is compromised, how far can an attacker get toward moving money?" |

Optional lessons when relevant: [deposits](../playbook/controls/deposits-withdrawals/DEP-001.md), [staff roles](../playbook/controls/authorization/AZ-003.md), [customer privacy](../playbook/controls/authorization/AZ-002.md), [identity conflicts](../playbook/controls/kyc-onboarding/KYC-002.md), [login and devices](../playbook/controls/authentication/ATH-003.md) and [worker credentials](../playbook/controls/authentication/ATH-004.md).

## Finishing the track

The capstone is the founder interview drill in [study mode](../modes/study.md#5-practice-exercises), followed by filling one row of the [launch worksheet](../playbook/guides/launch-readiness.md) for their own product.

## Founder level guide

- Never require code knowledge. Explain mechanisms with analogies: a receipt number, a reserved table, a sealed envelope.
- Focus on consequences: money lost, customer trust, support load.
- A founder has mastered a lesson when they can predict the failure and ask the evidence question unprompted.
