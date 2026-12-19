# Incident drills

A role-play where the learner is on call and something has gone wrong with money. The tutor plays the system, the logs and the people involved, and reveals clues only when the learner asks the right question. Drills build the habit the playbook teaches: find the evidence before deciding.

## Rules for the tutor

- Open with the alert and nothing more. Don't name the control.
- Answer only what the learner asks. If they ask for logs, show the relevant fictional log lines. If they ask a person, answer in that person's voice.
- If the learner acts before checking evidence, such as refunding or resending, describe the consequence from the clue sheet, then let them recover.
- After about eight questions or a final decision, debrief: what they found, what they missed, the control, and the test that would have caught it earlier (from [test recipes](../test-recipes.md)).
- Founders get business-level clues (customer messages, the support queue, the bank report). Engineers also get logs and records.
- All data is fictional. Never ask for or use real logs, customers or accounts in a drill.

## Drills

### 1. "Customer says she was charged twice"

- **Alert:** Support ticket: "I sent ₦2,500 to Bayo once and my wallet went down by ₦5,000."
- **Clues, revealed when asked:**
  - Transfer records: two transfers, two seconds apart, with different IDs and the same recipient and amount.
  - Request log: two requests carrying the same client request key; the second arrived after a worker restart.
  - Duplicate protection: held in memory, cleared on restart.
  - Bank report: both payments settled.
- **The right moves:** don't refund blindly; confirm with the bank report that both settled; contact Bayo about the extra payment; open a case.
- **Root cause and control:** duplicate protection doesn't survive restarts ([TRF-001](../playbook/controls/transfers-payments/TRF-001.md)).

### 2. "The wallet total doesn't match the bank"

- **Alert:** The daily reconciliation is short by ₦2,500.
- **Clues:**
  - Ledger: a ₦2,500 debit from Ada with no matching credit to Bayo.
  - Deploy log: a release went out at 14:02. The debit is from 14:02:07.
  - Code (engineers): the debit and the credit are saved in two separate commits.
- **The right moves:** don't post a manual credit without a linked correction; find any other half-transfers from the same window; record the correction and keep the original entries.
- **Root cause and control:** non-atomic posting ([LED-001](../playbook/controls/wallets-ledgers/LED-001.md)). Detected by [LED-003](../playbook/controls/wallets-ledgers/LED-003.md).

### 3. "Payouts are going to a new account"

- **Alert:** Three customers complain they never received their withdrawals.
- **Clues:**
  - All three changed their payout account in the last 24 hours, from new devices.
  - The change didn't require a PIN or a one-time code.
  - One of the three had a support recovery yesterday.
- **The right moves:** pause payouts to recently changed destinations; contact the customers through their existing verified channel; preserve the evidence.
- **Root cause and controls:** no fresh approval for destination changes ([ATH-001](../playbook/controls/authentication/ATH-001.md)); recovery may have allowed a redirect ([ATH-002](../playbook/controls/authentication/ATH-002.md)).

### 4. "Pending for two days"

- **Alert:** A ₦2,500 payout has shown "pending" for two days. The customer is angry and wants a refund to her wallet.
- **Clues:**
  - The provider call timed out. No final result was recorded.
  - The provider dashboard (when the learner thinks to check it) shows the payment as **successful**.
  - The webhook log shows the success event was rejected for a timestamp outside the freshness window during an outage.
- **The right moves:** don't refund (the money was paid); confirm with the original reference; complete the original transaction; fix event recovery.
- **Root cause and controls:** timeout handling ([TRF-001](../playbook/controls/transfers-payments/TRF-001.md), [LED-002](../playbook/controls/wallets-ledgers/LED-002.md)) and lost-event recovery ([WH-002](../playbook/controls/webhooks-integrations/WH-002.md)).

### 5. "The dispute we won"

- **Alert:** Ada, a merchant, asks why her balance is ₦10,000 higher than her sales say.
- **Clues:**
  - A ₦10,000 dispute was marked "won" last week, and the system credited the merchant.
  - The provider hasn't returned any funds yet.
  - Ada had also refunded ₦4,000 on the same payment before the dispute.
- **The right moves:** reverse the unfunded credit with a linked correction; link the refund to the case; post only when the funds actually return.
- **Root cause and control:** case status treated as money ([DSP-001](../playbook/controls/refunds-disputes/DSP-001.md)).

## Writing a new drill

Keep the same shape: one alert, four or five clues revealed on request, the right moves, and the root cause tied to a control's acceptance checks. Contributions are welcome. See the project's CONTRIBUTING.md.
