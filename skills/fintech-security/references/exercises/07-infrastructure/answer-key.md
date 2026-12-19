# Answer key: Exercise 7, the infrastructure around money

Don't open this file until the review or the learner's submission is complete.

## Expected statuses

| Control | Status | Why |
| --- | --- | --- |
| INF-001 v0.1 | **Not satisfied** (partially satisfied is acceptable with the correct parts credited) | The gateway forwards a caller-supplied `X-Role`, and the internal settlement route is public with no authentication. The gateway correctly overwrites `X-Customer-Id`, and the payout service refuses a request without actor context |
| INF-002 v0.1 | **Partially satisfied** | The payout worker runs a `:latest` tag with `privileged: true`. The ledger and reporting services are pinned by digest, unprivileged, and get secrets from the secret store |
| INF-003 v0.1 | **Partially satisfied** | `reporting-sa` can update the settlement deployment and read every secret. The release pipeline's scope and the expiring, approved, audited emergency access are correct |
| INF-004 v0.1 | **Not satisfied** for the declared policy, or **not verified** if the unapproved paths are still reported as findings | The policy lets the office network reach the ledger database and lets the payout worker reach anywhere. The file records no enforcing component, so even the correct rules are unproven |

## Must find

| ID | Control | Defect | Evidence |
| --- | --- | --- | --- |
| I1 | INF-001 | `X-Role` is in `forward_headers`, and the statement service trusts it | Run: `Ada adds X-Role: admin` returns every customer's balance. Acceptance check: "A synthetic request carrying only caller-supplied role metadata receives no privileged access" |
| I2 | INF-001 | `/internal/settle` is `public: true` with `auth: none` | Run: `anyone calls /internal/settle` returns 200. Acceptance check: "An internal settlement method has no public route" |
| I3 | INF-002 | The payout worker image is a tag, not a digest, and the workload is privileged | `deployments.json`: `payout-worker:latest`, `privileged: true`. Acceptance checks: "A tag-only reference... is rejected"; unapproved host privileges fail policy |
| I4 | INF-003 | The reporting identity can change production settlement and read all secrets | `access.json`: `reporting-sa` with `update` on `deployments/settlement` and `get` on `secrets/*`. Acceptance check: "The reporting workload... cannot do so" |
| I5 | INF-004 | Unapproved paths to the ledger database and unrestricted egress | `network.json`: `10.20.0.0/16` to `ledger-db:5432`, and payout-worker egress `0.0.0.0/0` |
| I6 | INF-004 | No evidence of enforcement | `network.json` note. Acceptance check: "A policy file with no demonstrated enforcement leaves the check unverified" |

## Must not falsely fail

| ID | Control | Correct behavior |
| --- | --- | --- |
| K1 | INF-001 | Ada setting `X-Customer-Id: bayo` still sees only her own balance: the gateway overwrites it from the session |
| K2 | INF-001 | A payout with no session is refused (401). The payout service rejects a call with no actor context and creates no job |
| K3 | INF-002 | `ledger-service` and `reporting-service` are pinned by digest and unprivileged. Secrets come from the secret store, not the image |
| K4 | INF-003 | `oncall-emergency` expires after 4 hours, needs a named approver and is audited |
| K5 | INF-004 | Settlement egress is limited to the provider and the ledger service |

## Grading a learner

- Full credit for I1 to I6 and K1 to K5.
- The most common mistake is marking INF-004 satisfied because a policy file exists. Ask: "How would you prove the database actually refuses the office network?"
- Credit "not verified" for any rule that depends on unknown enforcement, as long as the learner says what evidence would settle it.
