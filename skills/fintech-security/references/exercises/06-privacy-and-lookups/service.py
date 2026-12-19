"""PayMate: beneficiary confirmation and identity lookups (fictional practice service).

Run `python service.py` to print what happens in the exercise scenario.
All people, identity numbers and records are synthetic.
"""

LOG = []

# What the banking provider returns for an account. The product only needs the
# display name and a masked account number to confirm a beneficiary.
PROVIDER_ACCOUNTS = {
    "0123456789": {"display_name": "Bayo Stores", "account": "0123456789",
                   "id_number": "ID-55501", "birth_date": "1990-04-02", "balance": 182_000,
                   "phone": "+000-0000-0001"},
}

IDENTITY_REGISTRY = {"ID-77700": {"name": "Ada Obi"}, "ID-88800": {"name": "Tolu Bello"}}
CASES = {"case-1": {"applicant_id_number": "ID-77700", "assigned_to": "rev-1", "status": "open"}}
LOOKUP_QUOTA = 3


class Service:
    def __init__(self):
        self.lookups_today = {}       # reviewer -> count
        self.provider_calls = []

    # --- AZ-004: what a customer sees about someone else ---
    def confirm_beneficiary(self, account_number):
        record = PROVIDER_ACCOUNTS.get(account_number)
        if record is None:
            return {"error": "account not found"}
        return dict(record)

    def transfer_receipt(self, account_number, amount):
        record = PROVIDER_ACCOUNTS[account_number]
        return {"to": record["display_name"], "account": "******" + account_number[-4:],
                "amount": amount}

    # --- KYC-003: staff identity lookups ---
    def lookup_identity(self, reviewer, case_id, id_number):
        LOG.append(f"lookup reviewer={reviewer} case={case_id} id={id_number}")
        count = self.lookups_today.get(reviewer, 0)
        if count >= LOOKUP_QUOTA:
            return {"error": "daily lookup quota reached"}
        case = CASES.get(case_id)
        if case is None or case["status"] != "open" or case["assigned_to"] != reviewer:
            if id_number in IDENTITY_REGISTRY:
                return {"error": "not authorized for this case"}
            return {"error": "identity not registered"}
        self.lookups_today[reviewer] = count + 1
        self.provider_calls.append(id_number)
        return IDENTITY_REGISTRY.get(id_number, {"error": "no match"})


def observe():
    s = Service()
    print("beneficiary confirmation:", s.confirm_beneficiary("0123456789"))
    print("transfer receipt:", s.transfer_receipt("0123456789", 5_000))
    print("assigned case, its applicant:", s.lookup_identity("rev-1", "case-1", "ID-77700"))
    print("assigned case, unrelated person:", s.lookup_identity("rev-1", "case-1", "ID-88800"))
    print("no case, known person:", s.lookup_identity("rev-2", "case-x", "ID-88800"))
    print("no case, unknown person:", s.lookup_identity("rev-2", "case-x", "ID-00000"))
    for _ in range(3):
        s.lookup_identity("rev-1", "case-1", "ID-77700")
    print("provider calls:", s.provider_calls)
    print("log:")
    for line in LOG:
        print("  ", line)


if __name__ == "__main__":
    observe()
