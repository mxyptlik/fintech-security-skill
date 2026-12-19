# Exercise 4: A stablecoin wallet

**Level:** intermediate · **Time:** 30 to 45 minutes · **Controls:** [DAW-001](../../playbook/controls/digital-asset-wallets/DAW-001.md), [DAW-002](../../playbook/controls/digital-asset-wallets/DAW-002.md), with [LED-002](../../playbook/controls/wallets-ledgers/LED-002.md) for holds · **Profile:** [digital-asset wallets](../../playbook/profiles/digital-asset-wallets/README.md)

## The scenario

Harbor Wallet, a fictional app, lets customers hold USDC, a dollar stablecoin. Ada deposits 100 USDC, then withdraws 40 USDC to a friend. The deposit and withdrawal amounts come from the playbook's DAW-001 and DAW-002 examples.

**Everyday version, for beginners:** a crypto transfer is like a bank transfer that can't be reversed once it's final, and that can arrive on the "wrong road": the same coin name on a different network. Two questions matter. When is money that arrived really yours to spend? And if the courier goes silent after you hand over a parcel, do you send a second parcel?

**No crypto knowledge needed.** Three words help:

- **Network:** the blockchain the coin travels on. "USDC" exists on several, and they aren't interchangeable.
- **Contract:** the coin's official address on that network. Two coins can share a name but not a contract.
- **Confirmations:** how many blocks have been added since the transfer. Until it's final, a transfer can still disappear.

## What you get

- [`service.py`](service.py): deposit ingestion (called by both a provider webhook and a chain poller), withdrawal requests to a custody partner, and withdrawal confirmations.
- Run it: `python service.py`. It plays several deposits and a withdrawal where the custody partner's first reply is lost.
- The product policy: only USDC on `chain-a` at contract `0xUSDC-A` is supported, and a deposit is final at 12 confirmations.

## Your task

Review the service against DAW-001 and DAW-002. For each give a status, evidence (function, line or output) and how you know (exercised, inspected or an open question). Note what it does correctly too.

## Adapt it to your product

The tutor can swap USDC for the asset your product supports, and the amounts for your own. If you're building a regular naira or dollar wallet, compare this exercise with the Tradewind wallet: the same timeout mistake, but on a rail where money can't be pulled back.
