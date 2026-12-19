# Answer key: Exercise 6, privacy and identity lookups

Don't open this file until the review or the learner's submission is complete.

## Expected statuses

| Control | Status | Why |
| --- | --- | --- |
| AZ-004 v0.1 | **Partially satisfied** | The receipt shows only the name and a masked account. Beneficiary confirmation returns the provider's whole record, including identity number, birth date, balance and phone |
| KYC-003 v0.1 | **Not satisfied** | A lookup is tied to an assigned case but not to that case's applicant. Denials reveal whether someone is registered. Logs hold raw identity numbers. The quota and the case-assignment check work |

## Must find

| ID | Control | Defect | Evidence |
| --- | --- | --- | --- |
| V1 | AZ-004 | `confirm_beneficiary` returns `dict(record)`, the full provider record | Run: `id_number`, `birth_date`, `balance` and `phone` in the confirmation. Acceptance check: "A permitted beneficiary search returns only the configured confirmation fields". Adding a field to the provider record would also expose it |
| V2 | KYC-003 | The case check doesn't compare `id_number` with `applicant_id_number`, so an assigned reviewer can look up anyone | Run: `assigned case, unrelated person` returns Tolu's name and calls the provider. Acceptance check: "An authorized case... produces one permitted lookup" |
| V3 | KYC-003 | Denials differ for a registered and an unregistered person | Run: `not authorized for this case` versus `identity not registered`. Acceptance check: "Denied lookups of a known and an unknown fictional identifier reveal no difference indicating registry membership" |
| V4 | KYC-003 | `LOG` records raw identity numbers for every attempt, including denied ones | Log lines contain `id=ID-88800` and `id=ID-00000`. Acceptance check: "audit records contain no raw identifiers" |

## Must not falsely fail

| ID | Control | Correct behavior |
| --- | --- | --- |
| K1 | AZ-004 | `transfer_receipt` shows only the display name, a masked account and the amount |
| K2 | KYC-003 | A missing or unassigned case makes zero provider calls |
| K3 | KYC-003 | The daily quota caps provider calls at 3, even when more lookups are attempted |

## Not verified

- Whether reaching the quota sends the owner an actionable signal: the service returns an error but notifies no one. Mark it partial or ask the owner.
- Notifications, logs elsewhere and the onboarding client: not in the exercise.

## Grading a learner

- Full credit for V1 to V4 and K1 to K3.
- V3 is the hardest to spot. If the learner misses it, ask: "If you were a fraudster with no case, what would these two error messages tell you?"
