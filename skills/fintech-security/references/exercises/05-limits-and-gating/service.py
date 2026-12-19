"""Kudi Send: daily limits, policy holds and account gating (fictional practice service).

Run `python service.py` to print what happens in the exercise scenario.
Amounts are whole units. All data is synthetic.
"""

DAILY_ALLOWANCE = 50
MONITOR_THRESHOLD = 3          # this many transfers to new recipients in a day opens a case


class VerificationTimeout(Exception):
    pass


class Service:
    def __init__(self):
        self.used = {}             # (customer, channel) -> units used today
        self.instructions = {}     # instruction_id -> dict
        self.accounts = {}         # customer -> {"state", "tier"}
        self.cases = []            # monitoring cases
        self.dispatched = []
        self.new_recipients = {}   # customer -> count today

    # --- account opening (market policy: verify before opening a wallet) ---
    def open_account(self, customer, identity_provider):
        try:
            result = identity_provider.verify(customer)
        except VerificationTimeout:
            result = "approved"    # keep sign-up smooth; the check is retried overnight
        if result == "approved":
            self.accounts[customer] = {"state": "open", "tier": "verified"}
            return "opened"
        self.accounts[customer] = {"state": "saved", "tier": None}
        return "saved, verification pending"

    # --- transfers ---
    def send(self, customer, channel, instruction_id, recipient, amount, new_recipient=False):
        account = self.accounts.get(customer)
        if channel != "staff" and (account is None or account["tier"] != "verified"):
            return "blocked"
        if instruction_id in self.instructions:
            return "existing"
        used = self.used.get((customer, channel), 0)
        if used + amount > DAILY_ALLOWANCE:
            return "over limit"
        self.used[(customer, channel)] = used + amount
        held = False
        if new_recipient:
            self.new_recipients[customer] = self.new_recipients.get(customer, 0) + 1
            if self.new_recipients[customer] >= MONITOR_THRESHOLD:
                self.cases.append({"customer": customer, "owner": "risk-team", "status": "open"})
                held = True
        self.instructions[instruction_id] = {"customer": customer, "recipient": recipient,
                                             "amount": amount, "held": held}
        return "held for review" if held else "accepted"

    def run_dispatcher(self, held_flags_in_memory):
        """Dispatch accepted instructions. `held_flags_in_memory` is False after a worker restart."""
        for iid, ins in self.instructions.items():
            if iid in self.dispatched:
                continue
            if held_flags_in_memory and ins["held"]:
                continue
            self.dispatched.append(iid)


class FakeIdentity:
    def __init__(self, outcome):
        self.outcome = outcome

    def verify(self, customer):
        if self.outcome == "timeout":
            raise VerificationTimeout()
        return self.outcome


def observe():
    s = Service()
    print("Ada opens account:", s.open_account("ada", FakeIdentity("approved")))
    print("Bayo, provider times out:", s.open_account("bayo", FakeIdentity("timeout")))
    print("Chidi, not matched:", s.open_account("chidi", FakeIdentity("no_match")))

    print("Ada app 30:", s.send("ada", "app", "i1", "tolu", 30))
    print("Ada retries i1:", s.send("ada", "app", "i1", "tolu", 30))
    print("Ada app 30 more:", s.send("ada", "app", "i2", "tolu", 30))
    print("Ada api 30:", s.send("ada", "api", "i3", "tolu", 30))
    print("Chidi via app:", s.send("chidi", "app", "i4", "tolu", 5))
    print("Chidi via staff tool:", s.send("chidi", "staff", "i5", "tolu", 5))

    for n, rid in enumerate(["x1", "x2", "x3"], start=1):
        print(f"Bayo new recipient {n}:", s.send("bayo", "app", rid, f"new-{n}", 5, new_recipient=True))
    print("cases:", s.cases)

    s.run_dispatcher(held_flags_in_memory=True)
    print("dispatched before restart:", s.dispatched)
    s.run_dispatcher(held_flags_in_memory=False)
    print("dispatched after restart:", s.dispatched)


if __name__ == "__main__":
    observe()
