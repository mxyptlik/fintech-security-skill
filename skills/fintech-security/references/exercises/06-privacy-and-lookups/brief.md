# Exercise 6: Privacy and identity lookups

**Level:** beginner to intermediate · **Time:** 20 to 30 minutes · **Controls:** [AZ-004](../../playbook/controls/authorization/AZ-004.md), [KYC-003](../../playbook/controls/kyc-onboarding/KYC-003.md)

## The scenario

PayMate, a fictional transfer app, does two things with personal data:

- **Beneficiary confirmation.** Before Ada pays Bayo Stores, she types the account number and the app shows who it belongs to, so she can confirm before sending.
- **Identity lookups.** Onboarding reviewers check an applicant's identity number against an identity registry. Each lookup is tied to a case assigned to that reviewer, and lookups are capped per reviewer per day.

Both examples follow the playbook's AZ-004 and KYC-003 examples.

**Everyday version, for beginners:** when you send money and the app says "Paying Bayo Stores, account ending 6789", that's all you need. Should it also show Bayo's birth date, ID number and bank balance? And should a bank clerk be able to look up any neighbour's ID number out of curiosity?

## What you get

- [`service.py`](service.py): beneficiary confirmation, a transfer receipt and the reviewer lookup tool, with a log.
- Run it: `python service.py`. It confirms a beneficiary, prints a receipt and runs several lookups, then prints the provider calls and the log.

## Your task

Review the service against AZ-004 and KYC-003. For each give a status, evidence and how you know. Note what works correctly too. This exercise needs no fintech background, which makes it a good first one for a developer new to the field.

## Adapt it to your product

The tutor can swap in your own screens: a payment link page, a merchant dashboard, a "request money" message. For each one, ask: what does someone see about a person who isn't them?
