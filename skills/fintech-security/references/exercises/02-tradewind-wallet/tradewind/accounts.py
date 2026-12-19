"""Who may act on a wallet, KYC status and payout destinations."""

# role grants: (user, wallet_id) -> set of actions
GRANTS = {
    ("ada", "w-ada"): {"view", "debit"},
    ("tunde", "w-ada"): {"view"},          # Ada's bookkeeper can only look
    ("bayo", "w-bayo"): {"view", "debit"},
}

KYC = {"ada": "verified", "bayo": "pending", "tunde": "verified"}

PAYOUT_DESTINATION = {"w-ada": "GTB-0123", "w-bayo": "ACC-9988"}


def can(user, wallet_id, action):
    """Server-side check against the grant table on every request."""
    return action in GRANTS.get((user, wallet_id), set())


def payout_allowed(user):
    return KYC.get(user) == "verified"


def change_payout_destination(session, wallet_id, new_account):
    """Called from the settings screen. The session is already authenticated."""
    if not can(session["user"], wallet_id, "debit"):
        raise PermissionError("not allowed")
    PAYOUT_DESTINATION[wallet_id] = new_account
    return {"wallet": wallet_id, "destination": new_account}
