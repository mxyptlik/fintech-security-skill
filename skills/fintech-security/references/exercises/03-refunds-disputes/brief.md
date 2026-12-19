# Exercise 3: Refunds and disputes

**Level:** intermediate · **Time:** 30 to 45 minutes · **Controls:** [RFD-001](../../playbook/controls/refunds-disputes/RFD-001.md), [DSP-001](../../playbook/controls/refunds-disputes/DSP-001.md)

## The scenario

Palm Street Books, a fictional online bookshop, sells through a payment gateway. A customer pays ₦10,000 for a school bag. The strap is broken, so support refunds part of it. Later the customer's bank disputes the full ₦10,000.

These amounts come straight from the playbook's own DSP-001 example, so you can check your answers against it.

**Everyday version, for beginners:** you sold a friend a ₦10,000 bag. You gave back ₦4,000 for the broken strap. Then your friend's bank took back the full ₦10,000 too, plus a ₦1,500 fee. Have you now returned more than you were paid?

## What you get

- [`service.py`](service.py): refund requests, refund confirmations, chargeback notices from the provider, and closing a dispute case.
- Run it: `python service.py`. It plays the scenario and prints the merchant's journal and balance.

## What's in scope

- **Refunds:** an operator of the merchant asks for a refund; the provider later confirms it.
- **Disputes:** the provider sends a chargeback notice, which debits the amount and a fee; later the case closes as won or lost.
- **Out of scope:** case deadlines and owner assignment are handled by a separate support desk tool, which isn't included.

## Your task

Review the service against RFD-001 and DSP-001. For each control give:

1. **Status:** satisfied, partially satisfied, not satisfied or not verified.
2. **Evidence:** the function and line, or the output you observed.
3. **How you know:** exercised (you ran it), inspected (you read it), or an open question for another owner.

Also note anything the service does correctly. Reviews that only list problems miss half the picture.

## Adapt it to your product

If you're building something, the tutor can rename the shop, the item and the amounts to match your product. The defects and the answer stay the same.
