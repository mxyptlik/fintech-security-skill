# Design mode: turn an idea into a system plan

Goal: help a founder or team turn a fintech idea into clear money flows, the behavior each feature must guarantee, and the tests that prove it, before code is written.

This mode does **not** choose a tech stack, database or service architecture, and does not give legal or licensing advice. Those are the team's decisions. When asked, outline common options with their trade-offs and label them as options.

## 1. Interview first

**Do not produce the plan in your first reply.** Ask the questions below that the user hasn't already answered, at most five in one message, then stop and wait. Produce the plan only once you can draw the money flow, or once the user explicitly asks you to proceed on assumptions. In that case, list every assumption at the top of the plan.

1. What does the product do, in one sentence, and for whom: consumers, merchants, businesses?
2. Where does money come from and where does it go? For example: bank deposit into wallet, wallet to wallet, wallet to external bank payout, card payment collected for a merchant.
3. Does the product hold customer balances itself, or does a partner (bank, processor, wallet provider) hold them?
4. Which outside providers are involved: payment processor, banking partner, identity verification, currency conversion?
5. Who are the users and staff roles? Can several people share one account: business teammates, family, a club treasurer?
6. Which actions need identity verification first?
7. Which currencies? Any conversion between them?
8. What can support staff do for customers?

If the idea includes something in the [not covered yet list](../coverage.md), say so early so the user knows that part needs other guidance.

## 2. Draw the money flow

Write the flow as numbered steps from the customer's action to the record that proves where the money ended up. Mark:

- who owns each step: product, partner or provider
- every point where money or permissions change
- every point where the system waits on an outside party
- every retry: user taps again, worker restarts, provider resends

Show it as a short list. Add a simple text or Mermaid diagram if the user wants one.

## 3. Map features to controls

Use the profiles that fit the product: [banking and payments](../playbook/profiles/banking-payments.md), [payment gateways](../playbook/profiles/payment-gateways/README.md) or [payment switches](../playbook/profiles/payment-switches/README.md) or [digital-asset wallets](../playbook/profiles/digital-asset-wallets/README.md). For each feature in the flow, list its control and the related controls it names. Present a table:

| Feature | Control | What must always be true (plain words) | Owner |
| --- | --- | --- | --- |

Translate each MUST into a plain-language promise. For example, TRF-001 becomes "If Ada taps Send twice, she pays once, even if our server restarts in between."

## 4. Produce acceptance criteria and a test plan

For each applicable control, turn its Acceptance checks into tests written for this product. Use the product's own names, amounts and roles, with synthetic data. Group them:

- **Must pass before launch:** essential controls on features that move money.
- **Failure drills:** lost provider reply, duplicate webhook, worker restart, revoked permission mid-flow. Take them from the [test recipes](../test-recipes.md), and suggest building the fault kit's doubles early.
- **Evidence to keep:** what the team should be able to show a reviewer later.

## 5. List open decisions

Also give the founder the questions from [founder questions](../founder-questions.md) that match the product's features, so they can check the team's answers as it builds.

Collect what the playbook leaves to the team, for example:

- verification tiers and limits (KYC-001, KYC-002)
- which provider is authoritative for settlement, and its retry and finality rules (TRF-001, WH-001, LED-003)
- the hold and reconciliation deadlines (LED-002, LED-003)
- who may approve recovery or privileged overrides (ATH-002, AZ-003)

Give each an owner placeholder.

## 6. Deliver

Keep it readable for a founder. Aim for about 1,000 words in the reply: a summary of no more than five lines, then the sections below at the level of detail a founder needs. Put only the most important tests in the reply, at most ten. Offer the full test plan as a saved file instead of printing it all.

Deliver one document with these sections:

1. Summary
2. Money flow
3. Feature-to-control table
4. Acceptance criteria and test plan
5. Open decisions
6. Not covered by this playbook
7. The [standard notice](../../SKILL.md#standard-notice)

Offer to save it as Markdown in the user's project. Write it only if they agree. Suggest using [review mode](review.md) once code exists, and the playbook's [launch worksheet](../playbook/guides/launch-readiness.md) before release.
