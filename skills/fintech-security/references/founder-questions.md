# Questions founders can ask their developers

A founder doesn't need to read code to tell whether money is safe. They need the right question and a way to judge the answer. Each question below comes from the named control's acceptance checks.

Use this file:

- in **review** mode for a non-technical reader, to turn each gap into a question to take to the team
- in **design** mode, as the "questions to settle before building" list
- in **study** mode, as the closing question of a founder lesson, or as a drill: give the founder a developer's answer and ask whether it's good

A good answer names a **test that was run**, not just a feature that exists. "We use idempotency keys" is a feature. "We sent the same payout twice at the same moment and after a restart, and the bank received one" is evidence.

## The questions

| # | Ask your developers | A good answer sounds like | Red flags | Control |
| --- | --- | --- | --- | --- |
| 1 | "If a customer taps Pay twice, or our server retries, how many times does the money leave?" | "Once. We tested two identical requests at the same moment and again after a restart: one debit, one payment." | "The button is disabled after one tap." "It's very unlikely." Protection that lives only in the app or in memory. | [TRF-001](playbook/controls/transfers-payments/TRF-001.md) |
| 2 | "When the bank doesn't reply in time, what do we tell the customer, and when could we send the money again?" | "We show 'pending', keep the money reserved and check with the bank using the original reference. We only resend after the bank confirms the first one failed." | "We mark it failed and refund the wallet." "The customer can just retry." | [TRF-001](playbook/controls/transfers-payments/TRF-001.md), [LED-002](playbook/controls/wallets-ledgers/LED-002.md) |
| 3 | "Can a balance ever go below zero? Do fees count?" | "No. The amount plus the fee is reserved in one step. Two payments at once against the same balance can't both go through." | "We check the balance first, then debit." Fees added after the check. Negative or zero amounts not rejected. | [TRF-002](playbook/controls/transfers-payments/TRF-002.md) |
| 4 | "If the server crashes halfway through a transfer between two customers, where is the money?" | "Either both sides are recorded or neither is. We tested an interrupted commit." | "We'd fix it by hand." Two separate saves for one transfer. | [LED-001](playbook/controls/wallets-ledgers/LED-001.md) |
| 5 | "How do we know our numbers match the bank's every day?" | "A daily reconciliation matches every payment by reference, not just totals. Every mismatch becomes a case with an owner." | "The totals match." "We'd notice." No owner for mismatches. | [LED-003](playbook/controls/wallets-ledgers/LED-003.md) |
| 6 | "If someone steals a logged-in phone, can they send the customer's money to their own bank account?" | "Changing a payout account needs a fresh check, like a PIN or one-time code tied to that change, and the customer is notified." | "They'd need the phone unlocked." Payout account editable like a profile field. | [ATH-001](playbook/controls/authentication/ATH-001.md) |
| 7 | "When support recovers someone's account, can they also change where the money goes?" | "No. Recovery restores sign-in only. Old sessions are cut off, and the customer approves any new payout account themselves." | "Support can update everything to help quickly." | [ATH-002](playbook/controls/authentication/ATH-002.md) |
| 8 | "Can a staff member, an assistant or another business see or move a customer's money?" | "Only with a role that allows that exact action on that account. We tested view-only, revoked and other-company users: all denied." | "Only our team can reach the admin panel." Checks only in the user interface. | [AZ-001](playbook/controls/authorization/AZ-001.md), [AZ-002](playbook/controls/authorization/AZ-002.md), [AZ-003](playbook/controls/authorization/AZ-003.md) |
| 9 | "Can someone withdraw before their identity check is approved?" | "No. Only an approved tier can withdraw. Pending, failed and suspended customers are blocked, and an old approval can't undo a suspension." | "Pending is fine; most people pass." | [KYC-001](playbook/controls/kyc-onboarding/KYC-001.md) |
| 10 | "When the provider tells us a payment succeeded, how do we know it's really them, and the right payment?" | "We verify the signature, then match the account, reference, amount and currency, and a repeated message changes nothing." | "We check the signature" and nothing more. "It comes from their IP." | [WH-001](playbook/controls/webhooks-integrations/WH-001.md) |
| 11 | "What if a provider message never arrives?" | "Reconciliation catches it, and the original transaction completes when we find the result." | "Providers always retry." | [WH-002](playbook/controls/webhooks-integrations/WH-002.md) |
| 12 | "Can two refunds together return more than the customer paid?" | "No. Each refund reserves against what's left, including refunds still pending." | "Support checks before refunding." | [RFD-001](playbook/controls/refunds-disputes/RFD-001.md) |
| 13 | "When a bank disputes a payment, does support see the refunds we already gave? Who owns the deadline?" | "The dispute is linked to the payment and its refunds. A new refund is held for review. A named person owns the deadline." | "Disputes go to a shared inbox." "Won" treated as money back. | [DSP-001](playbook/controls/refunds-disputes/DSP-001.md) |
| 14 | "What marks a checkout order as paid?" (gateways) | "Only an authenticated provider result that matches this merchant, order, amount and currency." | "The customer is redirected to the success page." | [TRF-004](playbook/controls/transfers-payments/TRF-004.md) |
| 15 | "If Bank A times out, when do we try Bank B?" (switches) | "Only after A confirms a final failure that allows a retry. Never while A's answer is unknown." | "After a timeout we fail over automatically." | [TRF-005](playbook/controls/transfers-payments/TRF-005.md) |
| 16 | "When a customer converts currency, can the amount sent differ from the quote they accepted?" | "No. The quote, fee and amounts are fixed at acceptance. An expired or changed quote sends nothing." | "We use the live rate at send time." | [FX-001](playbook/controls/currency-conversion/FX-001.md) |
| 17 | "When a deposit arrives, can it be credited twice, or before it's final?" | "One confirmed deposit credits one wallet once, even if the callback and the report arrive together." | "We credit on the first notification." | [DEP-001](playbook/controls/deposits-withdrawals/DEP-001.md) |
| 18 | "What does our app show about someone who isn't the user, on screens, receipts, notifications and logs?" | "Only what the task needs, such as a name and a masked account number. We tested that adding a field to the provider's record exposes nothing new." | "We hide it in the app." The provider's full record sent to the phone. | [AZ-004](playbook/controls/authorization/AZ-004.md) |
| 19 | "Can staff look up any identity number they like?" | "Only for an assigned, open case, within a quota. A denied lookup looks the same whether the person exists or not." | "Our staff are trusted." No quota, no audit. | [KYC-003](playbook/controls/kyc-onboarding/KYC-003.md) |
| 20 | "If identity verification times out, what can the customer do?" | "Nothing gated. A timeout counts as unverified, in the app, the API and staff tools alike." | "We let them through to reduce drop-off and check later." | [KYC-004](playbook/controls/kyc-onboarding/KYC-004.md) |
| 21 | "Can a customer beat a limit by using two channels at once? Who acts on a suspicious pattern?" | "Limits are shared and reserved in one step, so at most one of two simultaneous requests passes. Flagged patterns open a case with an owner and a deadline." | "Each channel has its own limit." Alerts that go to a shared inbox. | [FCR-001](playbook/controls/financial-crime/FCR-001.md) |
| 22 | "When does a crypto deposit become spendable?" (digital assets) | "After the transfer for that exact asset, network and contract reaches finality, credited once however many times we see it." | "As soon as we see it." Matching by ticker name. | [DAW-001](playbook/controls/digital-asset-wallets/DAW-001.md) |
| 23 | "If a crypto withdrawal goes quiet, can we end up sending it twice?" (digital assets) | "No. A retry stays the same withdrawal, with funds held until the outcome is final." | "We resubmit after a timeout." | [DAW-002](playbook/controls/digital-asset-wallets/DAW-002.md) |
| 24 | "If one of our smaller services were hacked, could it move money?" | "No. Each service has only the permissions and network paths it needs, and we've tested that a reporting service can't call payouts." | "Everything is inside our private network." | [INF-001](playbook/controls/infrastructure/INF-001.md) to [INF-004](playbook/controls/infrastructure/INF-004.md) |

## Judging an answer in study mode

Give the founder an answer from the table, good or bad, and ask: "Would you accept this? What would you ask next?" A strong founder response:

1. spots whether the answer describes a test or only a feature
2. asks for the failure case: a retry, a restart, a timeout, two at once
3. asks who owns the problem when it happens
