"""Harbor Wallet: stablecoin deposits and withdrawals (fictional practice service).

Run `python service.py` to print what happens in the exercise scenario.
Amounts are in cents of USDC (100 USDC = 10_000). All data, addresses and hashes are synthetic.
"""

SUPPORTED = {"USDC": {"network": "chain-a", "contract": "0xUSDC-A"}}
ADDRESSES = {"addr-ada": "ada"}          # deposit address -> customer
FINALITY_CONFIRMATIONS = 12
NETWORK_FEE = 100                         # 1 USDC


class ProviderTimeout(Exception):
    pass


class Wallet:
    def __init__(self):
        self.balances = {"ada": 0}
        self.holds = {}                   # withdrawal_id -> amount reserved (principal + fee)
        self.withdrawals = {}             # withdrawal_id -> dict
        self.credited = set()
        self.journal = []                 # (customer, kind, amount, reference)


def ingest_deposit(wallet, event, source):
    """event: {"tx", "index", "asset", "network", "contract", "to", "amount", "status", "confirmations"}.

    Called by both the provider webhook (source="webhook") and the chain poller (source="poller").
    """
    customer = ADDRESSES.get(event["to"])
    if customer is None or event["asset"] not in SUPPORTED:
        return "ignored"
    if event["status"] == "failed":
        return "ignored"
    key = (source, event["tx"], event["index"])
    if key in wallet.credited:
        return "duplicate"
    wallet.credited.add(key)
    wallet.balances[customer] += event["amount"]
    wallet.journal.append((customer, "deposit", event["amount"], event["tx"]))
    return "credited"


def available(wallet, customer):
    reserved = sum(w["hold"] for w in wallet.withdrawals.values()
                   if w["customer"] == customer and w["state"] == "pending")
    return wallet.balances[customer] - reserved


def request_withdrawal(wallet, provider, customer, withdrawal_id, destination, amount):
    total = amount + NETWORK_FEE
    if amount <= 0 or total > available(wallet, customer):
        return "declined"
    wallet.withdrawals[withdrawal_id] = {
        "customer": customer, "destination": destination, "amount": amount,
        "hold": total, "state": "pending"}
    try:
        provider.submit(withdrawal_id, destination, amount)
    except ProviderTimeout:
        wallet.withdrawals[withdrawal_id]["state"] = "failed"
        return "failed, please retry"
    return "submitted"


def confirm_withdrawal(wallet, withdrawal_id, fee_charged):
    w = wallet.withdrawals[withdrawal_id]
    if w["state"] != "pending":
        return "ignored"
    w["state"] = "completed"
    wallet.balances[w["customer"]] -= w["amount"] + fee_charged
    wallet.journal.append((w["customer"], "withdrawal", -w["amount"], withdrawal_id))
    wallet.journal.append((w["customer"], "network_fee", -fee_charged, withdrawal_id))
    return "completed"


class FakeCustody:
    def __init__(self, lose_reply_once=False):
        self.sent = []
        self.lose_reply_once = lose_reply_once

    def submit(self, withdrawal_id, destination, amount):
        self.sent.append((withdrawal_id, destination, amount))
        if self.lose_reply_once:
            self.lose_reply_once = False
            raise ProviderTimeout()


def observe():
    w = Wallet()
    base = {"index": 0, "asset": "USDC", "to": "addr-ada", "amount": 10_000, "status": "confirmed"}
    print("final deposit, webhook:", ingest_deposit(
        w, {**base, "tx": "0xaa", "network": "chain-a", "contract": "0xUSDC-A", "confirmations": 20}, "webhook"))
    print("same deposit, poller:", ingest_deposit(
        w, {**base, "tx": "0xaa", "network": "chain-a", "contract": "0xUSDC-A", "confirmations": 21}, "poller"))
    print("USDC on another network:", ingest_deposit(
        w, {**base, "tx": "0xbb", "network": "chain-b", "contract": "0xUSDC-B", "confirmations": 30}, "webhook"))
    print("1 confirmation:", ingest_deposit(
        w, {**base, "tx": "0xcc", "network": "chain-a", "contract": "0xUSDC-A", "confirmations": 1}, "webhook"))
    print("failed transfer:", ingest_deposit(
        w, {**base, "tx": "0xdd", "status": "failed", "network": "chain-a", "contract": "0xUSDC-A", "confirmations": 20}, "webhook"))
    print("balance after deposits:", w.balances["ada"])

    custody = FakeCustody(lose_reply_once=True)
    print("withdraw 40 USDC:", request_withdrawal(w, custody, "ada", "wd-1", "0xFRIEND", 4_000))
    print("customer retries:", request_withdrawal(w, custody, "ada", "wd-2", "0xFRIEND", 4_000))
    print("custody received:", custody.sent)
    print("late success for wd-1:", confirm_withdrawal(w, "wd-1", NETWORK_FEE))
    print("success for wd-2:", confirm_withdrawal(w, "wd-2", NETWORK_FEE))
    print("success for wd-2 again:", confirm_withdrawal(w, "wd-2", NETWORK_FEE))
    print("journal:")
    for line in w.journal:
        print("  ", line)
    print("final balance:", w.balances["ada"])


if __name__ == "__main__":
    observe()
