"""External payouts from a Tradewind wallet to a bank account."""
from tradewind import accounts, ledger

FEE = 50.0
_seen_requests = {}  # idempotency key -> response


class ProviderTimeout(Exception):
    pass


def send_payout(db, session, wallet_id, amount, idempotency_key, provider):
    user = session["user"]
    if not accounts.can(user, wallet_id, "debit"):
        return {"status": "denied", "reason": "no debit permission"}
    if not accounts.payout_allowed(user):
        return {"status": "denied", "reason": "kyc not verified"}

    if idempotency_key in _seen_requests:
        return _seen_requests[idempotency_key]

    amount = float(amount)
    if amount > ledger.available(db, wallet_id):
        return {"status": "denied", "reason": "insufficient funds"}

    ref = f"po-{idempotency_key}"
    ledger.place_hold(db, wallet_id, amount + FEE, ref)
    destination = accounts.PAYOUT_DESTINATION[wallet_id]
    try:
        provider.submit(ref=ref, account=destination, amount=amount, currency="NGN")
    except ProviderTimeout:
        ledger.release_hold(db, ref)
        response = {"status": "failed", "ref": ref}
        _seen_requests[idempotency_key] = response
        return response

    response = {"status": "processing", "ref": ref}
    _seen_requests[idempotency_key] = response
    return response
