# Fintech Security Playbook

[![Playbook · Payment security](https://img.shields.io/badge/Playbook-Payment_security-13795B?style=plastic)](profiles/banking-payments.md)
[![OWASP · Cheat sheets](https://img.shields.io/badge/OWASP-Cheat_sheets-245C9E?style=plastic)](https://cheatsheetseries.owasp.org/)
[![PCI DSS · Reference](https://img.shields.io/badge/PCI_DSS-Reference-69469B?style=plastic)](https://www.pcisecuritystandards.org/standards/pci-dss/)

[![Codex · Instructions](https://img.shields.io/badge/Codex-Instructions-21675B?style=plastic)](AGENTS.md)
[![Claude · Instructions](https://img.shields.io/badge/Claude-Instructions-975036?style=plastic)](CLAUDE.md)
[![Cursor · Review prompt](https://img.shields.io/badge/Cursor-Review_prompt-425780?style=plastic)](guides/for-ai-agents.md)

**If a customer taps Send twice, how many times do they pay?** Follow [Ada’s ₦2,500 payment](guides/payment-timeout.md) from a lost reply to the final balance.

Use this playbook to decide how a financial feature should behave and what evidence you need before launch. Everything is readable here without installation.

1. Pick a feature below or start with your product: [banking and payments](profiles/banking-payments.md), [payment gateways](profiles/payment-gateways/README.md), or [payment switches](profiles/payment-switches/README.md).
2. Read its control with the feature owner. Ask them to show the expected result.
3. Record the evidence and any open decision in the [launch worksheet](guides/launch-readiness.md).

## Find your question

| When your product lets someone… | Ask your team… |
| --- | --- |
| Fund a wallet from a bank deposit | [What proves this money belongs in this wallet?](controls/deposits-withdrawals/DEP-001.md) |
| Return a customer’s payment | [What if the shop refunds a purchase and the bank also disputes it?](controls/refunds-disputes/README.md) |
| Close the books | [What if the bank and wallet disagree?](controls/wallets-ledgers/LED-003.md) |
| Change a payout destination | [How do we confirm who is making the change?](controls/authentication/README.md) |
| Recover access after losing a phone | [Can support restore access without redirecting payouts?](controls/authentication/ATH-002.md) |
| Onboard a business or connect its software | [Who can approve the merchant, and what can its API key do?](controls/merchants/README.md) |
| Look up a customer or download a statement | [Can one customer see another’s private details?](controls/authorization/AZ-002.md) |
| Invite staff or change a role | [Can someone give themselves more privileges?](controls/authorization/AZ-003.md) |
| Enter a transfer amount | [Do we reject negative transfers and check the balance after fees?](controls/transfers-payments/TRF-002.md) |
| Send money in another currency | [Can the payout exceed the conversion the customer approved?](controls/currency-conversion/FX-001.md) |
| Spend from a shared account | [Who has permission to move this money?](controls/authorization/README.md) |
| Start payouts after an identity check | [What counts as a verified customer?](controls/kyc-onboarding/README.md) |
| Send money between wallets | [Can one wallet lose money without the other receiving it?](controls/wallets-ledgers/README.md) |
| Retry a payment | [Can one instruction settle twice?](controls/transfers-payments/README.md) |
| Receive a payment update | [Does this confirmation belong to this payment?](controls/webhooks-integrations/README.md) |

**Priorities.** Essential controls protect every applicable feature. Recommended controls are the default. Context-dependent controls apply when the product’s design or risks call for them. Give exceptions a reason, owner and review date.

## Choose a guide

- [Founders and product teams](guides/for-founders.md) can turn a customer story into launch questions.
- [Engineers and QA](guides/for-engineers.md) can turn a requirement into a test and collect evidence.
- [Coding agents](AGENTS.md) can select controls, trace local code and write an evidence-based review. The [sample review](examples/review.md) shows how to report gaps.

## Where the draft stands

The banking and payments playbook has 25 draft controls. Try the [offline settlement exercise](guides/payment-timeout.md) or use the [release checklist](ROADMAP.md) to see what still needs independent review. The [roadmap](ROADMAP.md) tracks coverage and release decisions. Fraud operations, local legal obligations and independent assessments need their own owners.

To improve a control, start with the [contribution guide](CONTRIBUTING.md). The playbook uses the [MIT license](LICENSE).
