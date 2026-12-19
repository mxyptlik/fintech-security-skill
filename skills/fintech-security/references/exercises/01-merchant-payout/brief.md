# Exercise 1: Merchant payouts

**Level:** beginner · **Time:** 20 to 30 minutes · **Controls:** [AZ-001](../../playbook/controls/authorization/AZ-001.md), [KYC-001](../../playbook/controls/kyc-onboarding/KYC-001.md), [TRF-001](../../playbook/controls/transfers-payments/TRF-001.md), [WH-001](../../playbook/controls/webhooks-integrations/WH-001.md)

This is the playbook's own practice exercise, written by its author. It's the best first exercise: one small service, four controls, and a worked answer.

## The scenario

A merchant platform lets a business and its delegates send supplier payouts. Read the playbook's [practice brief](../../playbook/examples/product-brief.md) for the full story.

**Everyday version, for beginners:** a shop owner lets an assistant view the accounts and a manager pay suppliers. A new shop is still waiting for its identity check. Who should be able to send money, and what if the same payment request arrives twice?

## What you get

All files are in the playbook folder, unmodified:

- [`examples/product-brief.md`](../../playbook/examples/product-brief.md): the product, the actors and the assigned controls
- [`examples/review_fixture.py`](../../playbook/examples/review_fixture.py): the service. Run `python examples/review_fixture.py` from the [playbook folder](../../playbook/)
- [`examples/payout-policy.json`](../../playbook/examples/payout-policy.json): accounts, grants and payout tiers

## Your task

For each of the four controls give a status, evidence and how you know. Read the configuration a check uses, not just the code that does the checking.

## Answer key

The playbook's [sample review](../../playbook/examples/review.md) and [agent review results](../../playbook/examples/agent-review-results.md). Don't open them until the review or submission is complete.

## Adapt it to your product

The tutor can rename the merchant, delegates and tiers to match your platform.
