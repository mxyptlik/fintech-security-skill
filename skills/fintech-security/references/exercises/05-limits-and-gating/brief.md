# Exercise 5: Limits, holds and account gating

**Level:** intermediate · **Time:** 30 minutes · **Controls:** [FCR-001](../../playbook/controls/financial-crime/FCR-001.md), [KYC-004](../../playbook/controls/kyc-onboarding/KYC-004.md)

## The scenario

Kudi Send, a fictional transfer app, works on a mobile app, a public API and a staff support tool. Its policy:

- A customer may send at most **50 units a day in total**, across every channel.
- In this market, a wallet opens only after identity is verified. An unverified applicant can save the application but can't hold or send money.
- Sending to three new recipients in one day is a pattern the monitoring policy flags. It opens a case for the risk team, and the payment is held until a reviewer releases it.

**Everyday version, for beginners:** a shop gives each customer a ₦50,000 daily spending cap. Is it still a cap if the customer can spend ₦30,000 at the till and another ₦30,000 online? And if the ID scanner breaks, should the shop wave everyone through?

## What you get

- [`service.py`](service.py): account opening with an identity provider, transfers with limits and monitoring, and a dispatcher that sends accepted transfers to the bank.
- Run it: `python service.py`. It opens three accounts, sends from two channels, triggers the monitoring rule and restarts the dispatcher.

## Your task

Review the service against FCR-001 and KYC-004. For each give a status, evidence (function, line or output) and how you know (exercised, inspected or an open question). Note what works correctly too.

## Adapt it to your product

The tutor can replace the channels and limits with yours: for example a web dashboard and a USSD menu, or per-transaction instead of daily limits. The question stays the same: is the rule enforced once, for the customer, whichever door they come through?
