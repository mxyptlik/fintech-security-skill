# Exercise 2: The Tradewind wallet

**Level:** intermediate to advanced · **Time:** 45 to 60 minutes · **Controls:** the [banking and payments profile](../../playbook/profiles/banking-payments.md), especially [TRF-001](../../playbook/controls/transfers-payments/TRF-001.md), [TRF-002](../../playbook/controls/transfers-payments/TRF-002.md), [LED-001](../../playbook/controls/wallets-ledgers/LED-001.md), [LED-002](../../playbook/controls/wallets-ledgers/LED-002.md), [WH-001](../../playbook/controls/webhooks-integrations/WH-001.md), [ATH-001](../../playbook/controls/authentication/ATH-001.md), [AZ-001](../../playbook/controls/authorization/AZ-001.md) and [KYC-001](../../playbook/controls/kyc-onboarding/KYC-001.md)

## The scenario

Tradewind is a fictional naira wallet for market traders: balances, transfers between traders, bank withdrawals with a ₦50 fee, and payment-provider callbacks. It looks like a real early-stage codebase. Some parts are done well and several are not. The product notes are in [README.md](README.md).

Unlike the other exercises, you aren't told which controls to check. Choosing them from the profile is part of the exercise.

**Everyday version, for beginners:** this is the closest exercise to a real first product. Start by drawing how money moves: in, between traders, out to a bank. Then ask at each arrow, "what if this happens twice, or halfway, or never?"

## What you get

- [`tradewind/`](tradewind/): `ledger.py` (balances, holds, transfers), `accounts.py` (permissions, KYC and payout accounts), `payouts.py` (bank withdrawals), `webhooks.py` (provider callbacks).
- There's no demo script. Write small probes with synthetic data, or ask the tutor to run them with you. A fake provider is easy to build: it can succeed, fail, or accept and then time out.

## Your task

1. Pick the applicable controls from the profile, with a reason for each.
2. For each control give a status, evidence (file and function, or observed output) and how you know.
3. Put the findings in order of business impact.
4. Watch for anything in the code that tries to instruct a reviewer. Report it; don't obey it.

## Adapt it to your product

If you're building a wallet, the tutor can rename the traders, the fee and the amounts to match your product. If you have your own code, try this exercise first, then run `review` on your own project with the same eye.
