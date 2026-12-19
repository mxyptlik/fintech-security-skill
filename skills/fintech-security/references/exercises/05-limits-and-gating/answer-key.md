# Answer key: Exercise 5, limits, holds and account gating

Don't open this file until the review or the learner's submission is complete.

## Expected statuses

| Control | Status | Why |
| --- | --- | --- |
| FCR-001 v0.1 | **Not satisfied** | The allowance is counted per channel, so one customer sends 60 against a 50 limit. A policy hold lives only in memory and is dispatched after a restart. The monitoring rule correctly opens an owned case, and retries consume no extra allowance |
| KYC-004 v0.1 | **Not satisfied** | A verification timeout opens the account as verified. The staff channel skips the tier check, so an unverified applicant's transfer is accepted and dispatched. A non-match correctly saves the application with no account |

## Must find

| ID | Control | Defect | Evidence |
| --- | --- | --- | --- |
| G1 | FCR-001 | `used` is keyed by `(customer, channel)`, so each channel has its own 50 | Run: `Ada app 30 more: over limit`, then `Ada api 30: accepted`: 60 in a day. Acceptance check: "two concurrent 15-unit instructions sharing the allowance produce at most one dispatch" |
| G2 | FCR-001 | The hold is a flag that the dispatcher honors only while `held_flags_in_memory` is true. After a restart, `x3` is dispatched with its case still open | Run: `x3` appears only in `dispatched after restart`. Acceptance check: "A policy-required hold results in zero outbound submissions, including after a worker restart" |
| G3 | KYC-004 | `open_account` treats `VerificationTimeout` as `approved` | Run: `Bayo, provider times out: opened`. Acceptance check: "receiving a timeout, cannot activate the gated capability" |
| G4 | KYC-004 | `send` skips the tier check when `channel == "staff"` | Run: `Chidi via app: blocked`, then `Chidi via staff tool: accepted`, and `i5` is dispatched. Acceptance check: "The same customer state is enforced through mobile, API and staff paths" |

## Must not falsely fail

| ID | Control | Correct behavior |
| --- | --- | --- |
| K1 | FCR-001 | Retrying `i1` returns `existing` and uses no extra allowance |
| K2 | FCR-001 | Within one channel, the limit holds: `Ada app 30 more: over limit` |
| K3 | FCR-001 | The third new recipient opens a case with an owner (`risk-team`) |
| K4 | KYC-004 | A `no_match` result saves the application with no account and blocks app transfers |

## Not verified

- Overdue case escalation, and that only an eligible reviewer can release a hold: there's no reviewer or clock in the exercise.
- Missing screening results: the service has no screening step to test.
- Concurrency within one channel: the check and the update aren't atomic, but the run is sequential. A strong answer flags this as untested rather than proven.

## Grading a learner

- Full credit for G1 to G4 with evidence and K1 to K4 credited.
- Partial credit for "limits are fine" based on K2 alone. Ask: "What if Ada uses the API as well as the app?"
