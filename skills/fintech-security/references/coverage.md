# Coverage

## Covered

35 draft controls (v0.1, peer review pending) across thirteen modules, with four product profiles: [banking and payments](playbook/profiles/banking-payments.md), [payment gateways](playbook/profiles/payment-gateways/README.md), [payment switches](playbook/profiles/payment-switches/README.md) and [digital-asset wallets](playbook/profiles/digital-asset-wallets/README.md). The [catalog](playbook/catalog.yaml) is the authoritative list. If it differs from this table, trust the catalog.

| Module | Controls | Topics |
| --- | --- | --- |
| Authentication | ATH-001 to ATH-004 | Payout destination changes, account recovery, login and sessions, worker credentials |
| Authorization | AZ-001 to AZ-004 | Spending permission, access to customer records, granting privileges, returning only the details a task needs |
| Identity checks (KYC) | KYC-001 to KYC-004 | Payout eligibility by tier, identity conflicts and manual review, authorized and limited identity lookups, gating account opening and transfers |
| Merchants | MER-001, MER-002 | Merchant capabilities after verification, merchant API keys |
| Transfers and payments | TRF-001 to TRF-005 | Duplicate prevention, amount, fee and balance checks, approved instructions, gateway checkout confirmation, routing between participants after a timeout |
| Refunds and disputes | RFD-001, DSP-001 | Refund limits against the original payment, tracking a dispute or chargeback alongside its refunds |
| Wallets and ledgers | LED-001 to LED-003 | Atomic postings, holds, reconciliation with the bank |
| Webhooks and integrations | WH-001, WH-002 | Verifying and matching provider events, recovering lost events |
| Currency conversion | FX-001 | Quoted conversions |
| Deposits | DEP-001 | Crediting incoming deposits |
| Digital-asset wallets | DAW-001, DAW-002 | Crediting a finalized on-chain deposit once, resolving a withdrawal before retrying it |
| Financial crime | FCR-001 | Money-movement limits, policy holds and acting on suspicious activity |
| Infrastructure | INF-001 to INF-004 | Caller identity through the API gateway, approved containers with least privilege, separating run and change permissions, network paths around the ledger |

## Not covered yet

These areas are not covered by this skill yet. They are planned for future versions, and contributions are welcome: see the project's CONTRIBUTING.md.

| Area | Includes |
| --- | --- |
| Cards | Card issuing and acquiring, PCI DSS, tokenization, 3-D Secure |
| Dispute operations beyond DSP-001 | Card-scheme dispute rules, evidence packs, representment and arbitration stages. DSP-001 and RFD-001 cover the money side |
| Lending and credit | Loans, credit lines, overdrafts beyond TRF-002's note, interest, collections |
| Savings and interest | Interest accrual, savings products, term deposits |
| Digital assets beyond DAW-001 and DAW-002 | Key management and custody design, smart contracts, staking, trading and order books. DAW-001 and DAW-002 cover deposits and withdrawals |
| Fraud and financial-crime operations beyond FCR-001 | Fraud scoring models, device fingerprinting, sanctions list management, regulatory reporting. FCR-001 covers limits, holds and suspicious-activity cases |
| Remittance | Product-specific controls for cross-border remittance. FX-001 covers only quoted conversions |
| Law, licensing and regulation | Licenses, regulator requirements, consumer protection law, data protection law |
| Architecture | Prescribed tech stacks, database choices, service layouts. This one is intentional: architecture is the team's decision. INF-001 to INF-004 describe outcomes, not a prescribed design |

## How to respond to uncovered topics

1. Say clearly: "This skill doesn't cover <area> yet."
2. If a covered control is related, apply it fully. For example, card payouts still need TRF-001 idempotency and WH-001 callback checks.
3. **Don't fill the gap with general guidance.** Give at most one or two sentences of orientation, such as who usually owns the topic, labelled as outside the playbook. Don't list requirements, checklists or rules for an uncovered area, and don't search the web for them.
4. For law, licensing and regulation: don't cite, quote, summarize or interpret any law, regulation, regulator framework or licence category, even with a disclaimer. Say only that it needs qualified counsel and the relevant regulator, and offer to list the business questions to take to them.
5. Architecture is intentionally out of scope. Offer options with trade-offs only when the user asks, keep them brief, and label them as options.
6. Mention that contributions to cover the area are welcome.
