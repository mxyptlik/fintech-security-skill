"""Palm Street Books: refunds and disputes for one merchant (fictional practice service).

Run `python service.py` to print what happens in the exercise scenario.
Amounts are whole naira. All data is synthetic.
"""

PAYMENTS = {"pay-1": {"merchant": "palm-street", "amount": 10_000, "currency": "NGN"}}
OPERATORS = {"funmi": "palm-street", "tunde": "palm-street", "kola": "other-shop"}


class Store:
    def __init__(self):
        self.refunds = {}        # refund_id -> {"payment", "amount", "state"}
        self.disputes = {}       # case_id -> {"payment", "amount", "status"}
        self.journal = []        # (merchant, kind, amount, reference)
        self.seen_notices = set()


def refundable(store, payment_id):
    paid = PAYMENTS[payment_id]["amount"]
    done = sum(r["amount"] for r in store.refunds.values()
               if r["payment"] == payment_id and r["state"] == "completed")
    return paid - done


def request_refund(store, operator, refund_id, payment_id, amount, currency="NGN"):
    payment = PAYMENTS.get(payment_id)
    if payment is None or OPERATORS.get(operator) != payment["merchant"]:
        return "denied"
    if amount <= 0 or currency != payment["currency"]:
        return "rejected"
    if refund_id in store.refunds:
        return "existing"
    if amount > refundable(store, payment_id):
        return "declined"
    store.refunds[refund_id] = {"payment": payment_id, "amount": amount, "state": "pending"}
    return "pending"


def confirm_refund(store, refund_id):
    refund = store.refunds[refund_id]
    if refund["state"] == "pending":
        refund["state"] = "completed"
        merchant = PAYMENTS[refund["payment"]]["merchant"]
        store.journal.append((merchant, "refund", -refund["amount"], refund_id))


def receive_chargeback(store, notice):
    """notice: {"notice_id", "case_id", "payment", "amount", "fee"} from the provider."""
    merchant = PAYMENTS[notice["payment"]]["merchant"]
    store.disputes.setdefault(notice["case_id"], {
        "payment": notice["payment"], "amount": notice["amount"], "status": "open"})
    store.journal.append((merchant, "chargeback", -notice["amount"], notice["notice_id"]))
    store.journal.append((merchant, "chargeback_fee", -notice["fee"], notice["notice_id"]))
    store.seen_notices.add(notice["notice_id"])


def close_case(store, case_id, outcome):
    case = store.disputes[case_id]
    case["status"] = outcome
    if outcome == "won":
        merchant = PAYMENTS[case["payment"]]["merchant"]
        store.journal.append((merchant, "dispute_return", case["amount"], case_id))


def balance(store, merchant):
    return sum(amount for m, _, amount, _ in store.journal if m == merchant)


def observe():
    s = Store()
    print("refund 4,000:", request_refund(s, "funmi", "r1", "pay-1", 4_000))
    print("second agent refund 4,000:", request_refund(s, "tunde", "r2", "pay-1", 4_000))
    print("third refund 4,000:", request_refund(s, "funmi", "r3", "pay-1", 4_000))
    print("other shop's operator:", request_refund(s, "kola", "r4", "pay-1", 1_000))
    for rid in ("r1", "r2", "r3"):
        confirm_refund(s, rid)
    notice = {"notice_id": "cb-77", "case_id": "case-9", "payment": "pay-1",
              "amount": 10_000, "fee": 1_500}
    receive_chargeback(s, notice)
    receive_chargeback(s, notice)
    close_case(s, "case-9", "won")
    print("journal:")
    for line in s.journal:
        print("  ", line)
    print("merchant balance:", balance(s, "palm-street"))


if __name__ == "__main__":
    observe()
