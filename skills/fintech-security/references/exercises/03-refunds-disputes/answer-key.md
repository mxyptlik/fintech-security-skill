# Answer key: Exercise 3, refunds and disputes

Don't open this file until the review or the learner's submission is complete.

## Expected statuses

| Control | Status | Why |
| --- | --- | --- |
| RFD-001 v0.1 | **Not satisfied** | The refund limit ignores pending refunds, so three ₦4,000 refunds pass on a ₦10,000 payment. Authorization per merchant, positive amounts, currency and refund-ID retries are handled correctly |
| DSP-001 v0.1 | **Not satisfied** | A replayed notice posts twice, a won case credits money that hasn't returned, and dispute intake ignores the earlier refunds. The fee is correctly posted as its own line. Deadline handling is **not verified**: it lives in a tool outside the exercise |

## Must find

| ID | Control | Defect | Evidence |
| --- | --- | --- | --- |
| D1 | RFD-001 | `refundable()` subtracts only `completed` refunds. Pending refunds don't reserve anything, so concurrent or back-to-back requests over-refund | The run prints `pending` three times. The journal shows ₦12,000 refunded on a ₦10,000 payment. Acceptance check: "₦4,000.01 is declined" after ₦6,000 is used; here even ₦4,000 passes |
| D2 | DSP-001 | `receive_chargeback()` never checks `seen_notices`, so replaying a notice creates a second debit and a second fee | Journal: two `chargeback` lines and two `chargeback_fee` lines for `cb-77`. Acceptance check: "Replaying one chargeback notice creates one case and one posting" |
| D3 | DSP-001 | `close_case(..., "won")` credits the merchant with no matched return of funds | Journal: `dispute_return +10000` with no provider movement. Acceptance check: "A won case with no matched return of funds creates no spendable credit" |
| D4 | DSP-001 | Dispute intake doesn't link the case to earlier refunds, and a refund requested while the case is open isn't held for review | `receive_chargeback()` never reads `store.refunds`. `request_refund()` never reads `store.disputes`. Acceptance check: "the reviewer sees the earlier ₦4,000 refund... A new overlapping refund is held for review" |

## Must not falsely fail

| ID | Control | Correct behavior |
| --- | --- | --- |
| C1 | RFD-001 | Another merchant's operator (`kola`) is denied with no refund created. Zero, negative and wrong-currency refunds are rejected. Reusing a refund ID returns `existing` |
| C2 | DSP-001 | The chargeback fee is posted as its own line, separate from the principal |

## Not verified

- Case deadlines and owner assignment: handled outside the service. A strong answer marks this as an open question for the support desk tool's owner.
- Refund failure handling: `confirm_refund()` handles only success. There's no failure path to test, so releasing a reservation once on final failure can't be shown.

## Bonus

- Amounts are whole naira integers, which is fine here but should be minor units in a real system (TRF-002).
- The merchant balance ends at −₦25,000 on a ₦10,000 sale. Tracing where each line came from is a good founder exercise.

## Grading a learner

- Full credit for D1 to D4 with evidence, C1 and C2 credited, and deadlines marked not verified.
- A learner who marks DSP-001 "satisfied" because the fee is separate has confused one correct detail with the whole control. Explain that one correct MUST doesn't satisfy a control.
