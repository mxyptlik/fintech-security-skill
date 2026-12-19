# Exercise 7: The infrastructure around money

**Level:** intermediate to advanced · **Time:** 30 to 45 minutes · **Controls:** [INF-001](../../playbook/controls/infrastructure/INF-001.md), [INF-002](../../playbook/controls/infrastructure/INF-002.md), [INF-003](../../playbook/controls/infrastructure/INF-003.md), [INF-004](../../playbook/controls/infrastructure/INF-004.md)

## The scenario

Sendwell, a fictional wallet, runs as a few services behind an edge gateway:

- a **statement service** that shows balances
- a **payout service** that queues withdrawals
- a **settlement service** that marks bank batches complete, meant for internal use only
- a **ledger service** with its database, and a **payout worker** that talks to the bank
- a **reporting service** that builds daily reports

**Everyday version, for beginners:** think of a bank branch. The front door checks your ID. Should the cashier believe a note you hand over saying "I'm the manager"? Should the cleaner have a key to the vault? Should the back door to the vault open onto the street? This exercise asks the same questions about servers.

No cloud or Kubernetes experience needed: the configuration is plain JSON with readable names.

## What you get

- [`gateway.py`](gateway.py): the edge gateway and simplified services. Run `python gateway.py` to send a few requests through it.
- [`config/routes.json`](config/routes.json): which paths are public and which headers the gateway forwards.
- [`config/deployments.json`](config/deployments.json): each workload's image, identity and privileges.
- [`config/access.json`](config/access.json): who can change what.
- [`config/network.json`](config/network.json): which services may talk to which.

## Your task

Review the setup against INF-001 to INF-004. For each give a status, evidence (file and entry, or observed output) and how you know. Be careful with the network policy: a policy file shows what was intended, not what is enforced. Note what is set up well too.

## Adapt it to your product

The tutor can map these services to your own: your API gateway or load balancer, your background jobs, your admin dashboard. The four questions stay the same: who does a service believe the caller is, what exactly runs, who can change it, and what can reach the ledger?
