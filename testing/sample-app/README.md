# Tradewind wallet

A small NGN wallet for market traders. Customers can hold a balance, send money to other Tradewind wallets and withdraw to a bank account. A payment provider sends callbacks when a payout settles or fails.

- `tradewind/ledger.py`: balances, holds and internal transfers (SQLite)
- `tradewind/accounts.py`: permissions, KYC status and payout destinations
- `tradewind/payouts.py`: bank payouts with a fee and idempotency keys
- `tradewind/webhooks.py`: provider callbacks

Single currency (NGN). No merchants, no currency conversion, no incoming bank deposits yet. Account recovery is handled manually by the founders for now.
