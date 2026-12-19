# Ada's year: one story, two seats

A single continuing story that follows Ada, a fictional customer, through the playbook's examples. Each chapter is played from two seats:

- **Founder seat:** decides what Ada sees, who owns the problem and what evidence would change the decision.
- **Engineer seat:** turns each decision into a test, using the [test recipes](../test-recipes.md).

A founder and an engineer can play together, or one learner can switch seats. A chapter ends when every founder decision has a matching test and every test protects a decision.

All names, amounts and businesses are fictional. Amounts come from the controls' own examples, so learners can check them against the playbook.

## How to run a chapter

1. **Set the scene.** Read the scene aloud and stop at the cliffhanger. Don't name the control yet.
2. **Founder seat.** Ask the founder question and wait. Push for a decision, not a feeling: "What exactly does Ada see on her screen?"
3. **Engineer seat.** Ask: "What test proves that decision holds?" Push for the failure window: a retry, a restart, two at once, a late message.
4. **Reveal.** Name the control, quote one MUST requirement, and compare both answers with its acceptance checks.
5. **Match.** List the decisions and the tests side by side. Point out any decision with no test, and any test that protects nothing.

One chapter takes 10 to 15 minutes. Offer the next chapter, or stop and save progress.

## Chapters

| # | Scene | Cliffhanger | Founder seat | Engineer seat | Control |
| --- | --- | --- | --- | --- | --- |
| 1 | Ada has ₦4,000 in her wallet and sends ₦2,500 to her supplier, Bayo. | The bank doesn't answer. The spinner keeps spinning. | What does Ada see now, and who follows up? | What happens if she taps again, or the worker restarts? | [TRF-001](../playbook/controls/transfers-payments/TRF-001.md), [LED-002](../playbook/controls/wallets-ledgers/LED-002.md), [guide](../playbook/guides/payment-timeout.md) |
| 2 | While the first payment is pending, Ada tries to pay ₦2,000 for stock. | She only has ₦1,500 available, but ₦4,000 still shows as posted. | Which balance does Ada see, and why? | What do two simultaneous payments against ₦3,000 do? | [TRF-002](../playbook/controls/transfers-payments/TRF-002.md), [LED-002](../playbook/controls/wallets-ledgers/LED-002.md) |
| 3 | Ada leaves her unlocked phone in a taxi. | A stranger opens the app and goes to "Payout account". | What must the stranger be unable to do? | Which approvals must fail: missing, expired, reused? | [ATH-001](../playbook/controls/authentication/ATH-001.md) |
| 4 | Ada calls support to recover her account. | The support agent offers to "update her bank details while they're at it". | What may support do, and what must Ada do herself? | After recovery, what must the old phone session be unable to do? | [ATH-002](../playbook/controls/authentication/ATH-002.md) |
| 5 | Ada's shop grows. She adds a view-only assistant. | The assistant finds a "Send" button on the payouts screen. | What can each role do, and who decides? | Which four users try to debit, and what must happen to each? | [AZ-001](../playbook/controls/authorization/AZ-001.md) |
| 6 | Ada opens a business account. Her documents are under review. | A supplier wants paying today, and her status says "pending". | Can a pending business pay out? Who decides when that changes? | Which tiers must be refused, and what about an old approval after a suspension? | [KYC-001](../playbook/controls/kyc-onboarding/KYC-001.md), [MER-001](../playbook/controls/merchants/MER-001.md) |
| 7 | Ada starts selling school bags online through a gateway. | A customer closes the browser right after paying. Another shop also has an order #104. | What marks Ada's order as paid? | Which results must produce zero paid transitions? | [TRF-004](../playbook/controls/transfers-payments/TRF-004.md) |
| 8 | A customer bought a ₦10,000 bag with a broken strap. Ada refunds ₦4,000. | A second agent, working the same ticket, also approves ₦4,000. | How much can still be refunded, and who can approve it? | What do two concurrent ₦3,000 refunds do? | [RFD-001](../playbook/controls/refunds-disputes/RFD-001.md) |
| 9 | The customer's bank disputes the full ₦10,000. | The case is marked "won", but the money hasn't come back. | What does Ada's balance show, and who owns the deadline? | What do a replayed notice and a won-but-unfunded case do? | [DSP-001](../playbook/controls/refunds-disputes/DSP-001.md) |
| 10 | Month end. The bank's report total matches Ada's ledger. | Two payments on the report have references nobody recognises. | Is the month closed? Who owns the difference? | What does reconciliation do with equal totals but different references? | [LED-003](../playbook/controls/wallets-ledgers/LED-003.md) |
| 11 | Ada buys stock from a US supplier. She accepts a quote to send US$10. | The quote expires while she's on a call. | What does Ada pay, and what does the supplier get? | What must an expired or changed quote do? | [FX-001](../playbook/controls/currency-conversion/FX-001.md) |
| 12 | Ada's shop now confirms the account before every supplier payment. | The confirmation screen also shows the supplier's ID number, birth date and bank balance. | What should Ada see about someone else, and why? | Which response fields must never appear, even if the provider adds new ones? | [AZ-004](../playbook/controls/authorization/AZ-004.md) |
| 13 | A customer tries to open a wallet in a market that requires verification first. | The identity service times out, and the sign-up screen says "Welcome!" | What can this customer do until verified, in the app, the API and the support tool? | What does a timeout produce on each channel? | [KYC-004](../playbook/controls/kyc-onboarding/KYC-004.md) |
| 14 | A customer with 20 units of allowance left sends 15 from the app and 15 from the API at the same moment. | Both go through. The next day, a pattern of new recipients is flagged. | Is a limit per channel or per customer? Who owns a flagged case, and by when? | What do two simultaneous requests do, and does a hold survive a restart? | [FCR-001](../playbook/controls/financial-crime/FCR-001.md) |
| 15 | Ada starts accepting USDC. She deposits 100 USDC, then withdraws 40 to a friend. | The deposit shows up twice, and the withdrawal goes quiet. | When is a crypto deposit spendable? What does Ada see while the withdrawal is unknown? | What must a replayed deposit and a lost custody reply do? | [DAW-001](../playbook/controls/digital-asset-wallets/DAW-001.md), [DAW-002](../playbook/controls/digital-asset-wallets/DAW-002.md) |
| 16 | Ada's shop grows into a small platform with several services. | The reporting service turns out to be able to change the payout service. | If one small service is compromised, how far could it get toward money? | Which identity, image and network tests prove the blast radius is small? | [INF-001](../playbook/controls/infrastructure/INF-001.md) to [INF-004](../playbook/controls/infrastructure/INF-004.md) |

## Variations

- **Product swap.** If the learner is building something, replace Ada's shop with their product and keep the same cliffhangers.
- **Crypto track.** For a digital-asset product, play chapters 1, 2, 3 and 15.
- **Gateway or switch track.** For a payment gateway, play chapters 7 to 10. For a switch, add a chapter on routing: Bank A accepts but goes silent, and an operator wants to try Bank B ([TRF-005](../playbook/controls/transfers-payments/TRF-005.md)).
- **Founder question practice.** After each chapter, have the founder put its question from [founder-questions.md](../founder-questions.md) to the engineer, and judge the answer.
