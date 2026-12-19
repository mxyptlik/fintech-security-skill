# Use cases: who it's for and how to use it

These are example scenarios. The people are made up, but every scenario uses the skill as it actually works: what you type, what the agent does, and what you leave with. Where a scenario matches one of our test runs, it says so.

Type the commands in Claude Code as `/fintech-security ...`, or in Codex as `$fintech-security ...`. Plain words work too.

**Contents**

- [Which mode do I need?](#which-mode-do-i-need)
- [Study: learning money safety](#study-learning-money-safety)
- [Design: planning before you build](#design-planning-before-you-build)
- [Review: checking what you've built](#review-checking-what-youve-built)
- [Using all three together](#using-all-three-together)
- [Getting good results](#getting-good-results)
- [What it won't do](#what-it-wont-do)

## Which mode do I need?

| You have... | Use | You get |
| --- | --- | --- |
| A question, a new job, or curiosity | **study** | Lessons, quizzes, stories, drills and exercises, adapted to your product |
| An idea, a spec, or a new feature to plan | **design** | Questions first, then a control map, acceptance tests and the decisions you still own |
| Code, a pull request, or a written design | **review** | A status for each applicable control, with evidence, tests and fixes in order |

## Study: learning money safety

### 1. A web developer joining a fintech

**Who:** Tunde has built e-commerce sites for four years. He starts at a payments startup on Monday.

**He types:** `/fintech-security study`, then "I'm a web developer, new to fintech, and I start a payments job next week."

**What happens:** the agent asks what the company builds and picks the engineer track. It starts with what web work rarely teaches. A retried request can send money twice. A balance is a sum of ledger entries, not a number you overwrite. A provider's "success" message has to be matched to a payment you expected. Each lesson ends with a short quiz, and a wrong answer gets a hint, not the answer.

**He leaves with:** the four foundation lessons done, a list of the mistakes he's now primed to spot, and exercise 2 (the Tradewind wallet) queued for the weekend.

**Controls:** TRF-001, TRF-002, LED-001, WH-001.

### 2. A non-technical founder

**Who:** Ngozi is raising a pre-seed round for a bill-payment app. She can't read code, but investors will ask how customer money is kept safe.

**She types:** `/fintech-security study`, then "I'm a founder, not technical."

**What happens:** the founder track has no code. Each lesson is a short story set in her own app, such as a customer charged twice for electricity, followed by one question. Every lesson ends with a question she can ask her developers, along with what a good answer and a red flag sound like.

**She leaves with:** plain-language explanations she can use with investors, and a list of questions for her CTO. *(Tested: a founder of a student bill-splitting app got a lesson set in that app.)*

**Controls:** follows the founder track, starting with TRF-001, LED-001, AZ-001 and ATH-001.

### 3. A computer science student building a portfolio

**Who:** Halima is in her final year and wants a fintech internship.

**She types:** `/fintech-security study exercise 2`

**What happens:** she gets a brief and a small wallet service with planted bugs. She runs it, writes her own probes and submits findings in the playbook's format. The agent grades them against the answer key. It credits what she found, names what she missed without giving it away, and flags any false alarms where she marked correct code as broken. She can't see the answer key until she has submitted.

**She leaves with:** a graded review she can write up for her portfolio, and a list of what to study next.

**Controls:** depends on the exercise. [Exercise library](skills/fintech-security/references/exercises/README.md).

### 4. A founder and an engineer learning together

**Who:** Kemi (CEO) and Dayo (CTO) are co-founders. They keep talking past each other about "risk".

**They type:** `/fintech-security study`, then "the two-seat story, we're a founder and an engineer."

**What happens:** "Ada's year" is a 16-chapter story about a fintech's first year. In each chapter the founder makes a business decision and the engineer writes the test for it. They see the same incident from both seats.

**They leave with:** shared vocabulary, and decisions they've practised making together before a real customer depends on them. *(Tested: chapter 8.)*

### 5. An engineer preparing for on-call

**Who:** Chidi joins the on-call rotation next month.

**He types:** `/fintech-security study`, then "give me an incident drill."

**What happens:** the agent pages him at 02:16 with "Customer says she was charged twice." Clues appear only when he asks for them, such as logs, provider status or ledger entries. If he does something hasty, such as refunding before checking, the drill plays out the consequence. At the end he gets a debrief that ties each step to a control.

**He leaves with:** practice on five incidents: charged twice, a wallet total mismatch, payouts to a new account, a payment pending two days, and a dispute won. *(Tested: a premature refund was played back with its consequence.)*

### 6. A product manager or QA tester

**Who:** Ife writes test plans for a wallet team.

**She types:** `/fintech-security study`, then "I'm in QA. Teach me what to test on transfers."

**What happens:** the lessons use the test recipes: the timeout, the duplicate tap, the replayed webhook, and two refunds at once. She learns what "passing" has to mean for each one.

**She leaves with:** a test checklist in her team's terms, traced to the controls' acceptance checks.

### 7. A team lead running a lunch-and-learn

**Who:** Sola leads eight engineers.

**He types:** `/fintech-security study`, then "quiz me on refunds and disputes, I'll run it with my team."

**What happens:** a quiz, then "judge the answer": the agent shows a plausible but wrong engineering answer, and the team has to find what's wrong with it. Exercise 3 makes a good follow-up session.

**He leaves with:** a one-hour session plan that needs no slides.

## Design: planning before you build

### 1. A peer-to-peer transfer app MVP

**Who:** Bisi wants to launch a "send money to friends" app in three months.

**She types:** `/fintech-security design`, then describes the app.

**What happens:** before writing anything, the agent asks about five questions. Who holds the money? Which payment provider? Can users top up by card or only by bank transfer? What happens when the provider doesn't answer? Who can change a payout account? Then it maps each money flow to the controls that apply. For each control it gives acceptance tests in Bisi's own terms, for example: "Ada taps Send twice on a weak signal; Bayo receives ₦5,000 once."

**She leaves with:** a plan of about 1,000 words, at most ten tests to build first, and a list of decisions only she can make, such as daily limits and who approves a changed payout account. *(Tested: five questions, then a 1,645-word plan.)*

**Controls:** TRF-001 to TRF-003, LED-001, LED-002, WH-001, ATH-001, AZ-001, KYC-004, FCR-001.

### 2. A community savings circle (ajo / esusu)

**Who:** a team building a group savings app. Members contribute monthly, and one member receives the pot each cycle.

**They type:** `/fintech-security design`, then "a rotating savings circle app with virtual accounts."

**What happens:** the agent asks who triggers the payout and what happens if a member defaults. It asks whether a contribution counts when the bank transfer arrives or when the provider confirms settlement, and who can change the payout recipient. It then maps contributions to DEP-001 and WH-001, the pot to LED-001 and LED-002, the payout to TRF-001 to TRF-003 and ATH-001, and admin actions to AZ-001 and AZ-003.

**They leave with:** a set of tests to build first, for example: "A replayed 'paid' notice doesn't count twice toward the pot." And: "The payout waits until every contribution in the cycle has settled."

### 3. Small-shop payments

**Who:** Emeka is building a payment-link product for market traders.

**He types:** `/fintech-security design`, then "merchants get payment links; we settle to their bank daily."

**What happens:** the plan covers matching a payment to the right order, activating only the capabilities a merchant was approved for, limiting and revoking API keys, settling payouts, and refunds against the original payment.

**He leaves with:** a plan for merchant onboarding, settlement and refunds, plus founder questions he can put to his payment provider.

**Controls:** TRF-004, MER-001, MER-002, LED-002, LED-003, RFD-001.

### 4. A stablecoin wallet

**Who:** a team adding USDC deposits and withdrawals to a savings app.

**They type:** `/fintech-security design`, then "USDC on two networks through a custody partner."

**What happens:** the agent asks which networks, what counts as final, and what happens when the custody partner times out. The plan covers matching on network and contract, not just the ticker. It covers crediting only after finality, crediting once across the webhook and the poller, and never treating a timeout as a failure.

**They leave with:** tests such as "the same deposit reported by the webhook and the poller credits once," and a list of open decisions, such as confirmation counts and supported networks.

**Controls:** DAW-001, DAW-002, LED-002. Exercise 4 lets them practise first.

### 5. Adding refunds to a live marketplace

**Who:** a marketplace that has run for a year without self-serve refunds.

**They type:** `/fintech-security design`, then "we want to add partial refunds and handle chargebacks."

**What happens:** this is design for a new feature, so the agent asks how payments are recorded today. The plan connects refunds to disputes, so they can't together return more than was paid. It makes a replayed chargeback notice post once, and treats "won" as different from "money returned."

**They leave with:** a feature plan that fits their existing ledger, and the tests to add to their test suite.

**Controls:** RFD-001, DSP-001, WH-001, LED-003.

### 6. Payroll or bulk payouts for businesses

**Who:** a B2B startup that pays salaries on behalf of small companies.

**They type:** `/fintech-security design`, then "employers upload a CSV, we pay staff accounts."

**What happens:** the plan covers who can approve a batch, verifying identity before an account change, reserving funds until each payout has a final outcome, retrying without paying twice, falling back to a second route only after the first has resolved, and limits.

**They leave with:** an approval flow, a retry policy and limits, each tied to tests.

**Controls:** AZ-001, AZ-003, ATH-001, LED-002, TRF-001, TRF-005, FCR-001.

## Review: checking what you've built

### 1. A pre-launch check

**Who:** a wallet startup two weeks from launch.

**They type:** `/fintech-security review`, then "the backend is in `api/`. We launch in two weeks."

**What happens:** the agent finds the money paths and reviews each applicable control. Each one gets a status (satisfied, partially satisfied, not satisfied or not verified), the file and function as evidence, any test it ran, and a recommended fix. The fixes are ordered by business impact, not by control number.

**They leave with:** a fix-first list, the tests to add, and an honest list of what couldn't be verified from the code alone. *(Tested on exercise 2: 7 of 7 planted defects found, no false alarms, plus a real bug nobody planted.)*

### 2. Reviewing one pull request

**Who:** Ada is reviewing a teammate's change to the payout retry logic.

**She types:** `/fintech-security review` this diff: "does this change make it possible to pay someone twice?"

**What happens:** a focused review. It covers only the controls the diff touches, here TRF-001, LED-002 and TRF-005, with the exact lines and a failing test to add.

**She leaves with:** a precise review comment backed by a published standard, not just personal opinion.

### 3. A founder checking an agency's work

**Who:** Musa paid an agency to build his savings app. He can't read the code.

**He types:** `/fintech-security review`, then "I'm the founder, not technical. Is this safe to launch?"

**What happens:** the founder version of the report is about 600 words in plain language. It gives the biggest risks in business terms, and the questions to put to the agency, each with what a good answer and a red flag sound like. The statuses are the same as an engineer would get. Only the wording changes.

**He leaves with:** a short list of questions for the agency's next meeting. *(Tested: founder reviews were 917 and 937 words; the target has since been tightened.)*

### 4. After an incident

**Who:** a team whose customers were charged twice last week.

**They type:** `/fintech-security review`, then "customers were charged twice when the provider timed out. Here's the handler."

**What happens:** the agent reviews the failed path against TRF-001 and WH-002. It also checks the neighbouring paths where the same mistake usually repeats, such as the webhook handler and the reconciliation job.

**They leave with:** the root cause traced to a control, the regression test to add, and the other places the same bug could hide.

### 5. Reviewing a design document before any code exists

**Who:** a CTO with a two-page architecture document for a new payouts service.

**She types:** `/fintech-security review` `docs/payouts-design.md`

**What happens:** review mode also works on written designs. Anything the document doesn't specify is marked not verified, never assumed safe.

**She leaves with:** the gaps to close in the document before the team starts building.

### 6. A hackathon project becoming a real product

**Who:** a team that won a hackathon with a demo savings app and now wants real users.

**They type:** `/fintech-security review`, then "this was a hackathon build. What would stop it handling real money?"

**What happens:** demo builds usually get the happy path right and leave the edges open: replayed webhooks, timeouts, admin endpoints, and limits. The review separates what's solid from what's missing.

**They leave with:** the list of what has to change before real money flows, in fix-first order.

### 7. Technical due diligence

**Who:** an angel investor, or an acquiring company's engineer, assessing a fintech's codebase.

**They type:** `/fintech-security review`, then "summarise the money-safety posture of this codebase."

**What happens:** a structured posture report against a public standard, with evidence anyone can check.

**They leave with:** a starting point for due diligence. It is not a substitute for a professional security assessment, and the report says so.

## Using all three together

A realistic path for a two-person team over a quarter:

1. **Week 1, study.** The founder takes founder lessons 1 to 4 and the engineer does exercise 2. Together they play "Ada's year", chapters 1 to 3.
2. **Week 2, design.** They plan the MVP, and the acceptance tests go straight into the backlog.
3. **Weeks 3 to 10, build.** Before each money-path pull request is merged, they run a focused review.
4. **Week 11, review.** A full pre-launch review, then the founder version for the board.
5. **After launch, study.** Incident drills for whoever is on call.

## Getting good results

- **Say who you are.** "I'm a founder" and "I'm the engineer who wrote this" get different reports, with the same statuses.
- **Point it at the money paths.** Name the folders that hold transfers, wallets, webhooks and payouts.
- **Let it run code.** Reviews are stronger when the agent can run small probes. It reports which tests it actually ran.
- **Treat "not verified" seriously.** It means the evidence wasn't there, not that the control is fine.
- **Don't open answer keys early.** In study mode, the agent holds them back until you submit.

## What it won't do

- Give legal, licensing or regulatory advice. It sends those questions to counsel or the regulator.
- Pick your architecture or tech stack. The playbook describes outcomes, not designs.
- Certify your product as safe. Controls are draft (version 0.1), the agent can make mistakes, and every report says it doesn't replace a professional security review.
- Cover areas outside the playbook. The [not covered list](skills/fintech-security/references/coverage.md) names them.
