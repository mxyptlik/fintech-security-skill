"""Edge gateway and payout service for Sendwell (fictional practice service).

Run `python gateway.py` to see how requests pass through the gateway.
All identities and requests are synthetic.
"""
import json
from pathlib import Path

CONFIG = json.loads((Path(__file__).parent / "config" / "routes.json").read_text(encoding="utf-8"))
SESSIONS = {"token-ada": "ada", "token-bayo": "bayo"}
BALANCES = {"ada": 4_000, "bayo": 9_000}
PAYOUT_JOBS = []


def gateway(path, headers):
    route = next((r for r in CONFIG["routes"] if r["path"] == path), None)
    if route is None or not route["public"]:
        return 404, "not found"
    forwarded = {h: headers[h] for h in CONFIG["forward_headers"] if h in headers}
    if route["auth"] == "customer":
        customer = SESSIONS.get(headers.get("Authorization", ""))
        if customer is None:
            return 401, "sign in"
        forwarded["X-Customer-Id"] = customer
    return SERVICES[route["service"]](forwarded)


def statement_service(headers):
    if headers.get("X-Role") == "admin":
        return 200, dict(BALANCES)
    customer = headers["X-Customer-Id"]
    return 200, {customer: BALANCES[customer]}


def payout_service(headers):
    actor = headers.get("X-Customer-Id")
    if actor is None:
        return 400, "missing actor context"
    PAYOUT_JOBS.append(actor)
    return 202, "payout queued"


def settlement_service(headers):
    return 200, "settlement batch marked complete"


SERVICES = {"statement-service": statement_service, "payout-service": payout_service,
            "settlement-service": settlement_service}


def observe():
    print("Ada reads her balance:", gateway("/balance", {"Authorization": "token-ada"}))
    print("Ada adds X-Role: admin:", gateway("/balance", {"Authorization": "token-ada", "X-Role": "admin"}))
    print("Ada sets X-Customer-Id: bayo:", gateway("/balance", {"Authorization": "token-ada", "X-Customer-Id": "bayo"}))
    print("payout without signing in:", gateway("/payouts", {}))
    print("payout service called directly, no actor:", payout_service({}))
    print("anyone calls /internal/settle:", gateway("/internal/settle", {}))
    print("payout jobs:", PAYOUT_JOBS)


if __name__ == "__main__":
    observe()
