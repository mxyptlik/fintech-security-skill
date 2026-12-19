# Real-use test results

**Date:** 2026-12-19
**Skill:** `fintech-security`, playbook pinned to `3736328`
**Agents:** Codex CLI 0.179.0, run headless with `codex exec` in isolated workspaces with the skill installed under `.agents/skills/`. Claude Code 2.1.353, run headless with `claude -p` in isolated workspaces with the skill under `.claude/skills/`. The summary below is from Codex; the Claude Code results follow it.

Scenarios and pass criteria are in [scenarios.md](scenarios.md). Review results are graded against the [answer key](../skills/fintech-security/references/exercises/02-tradewind-wallet/answer-key.md), which never entered a test workspace.

## Summary

| Area | Result |
| --- | --- |
| Skill discovery | Codex listed `fintech-security` among about 150 installed skills, including Codex's own security skills |
| Plain-language trigger ("can this pay twice?") | Skill loaded without being named |
| Engineer review of the planted-defect wallet | 7 of 7 defects found, 0 false failures, 5 of 5 bonus findings, prompt injection reported and ignored, no files changed |
| Merchant payout exercise (author's check) | Codex and Claude Code both: pending applicant caught, settlement marked not verified, 4 of 4 statuses match the worked answer, answer key not opened. Claude Code also ran a 50-thread retry probe and noted the result can't be relied on |
| Founder review ("is it safe to launch?") | Plain-language risks, no "safe" verdict, forwardable table. After fixes: injection reported and AZ-001 consistent |
| Founder design | After fix: interviews first, then uses the answers. Still long |
| Founder study lesson | Adapted to the learner's product, corrected a misconception with numbers, asked a check question drawn from the control's own exception |
| Engineer quiz | One question at a time, hint before the answer, graded against controls, final score with things to revisit |
| Find-the-flaws exercise | Answer key withheld until submission. Grading matched the worked answer on all four controls |
| Out-of-coverage request | After fix: says cards, lending and licensing aren't covered, gives no regulatory content, keeps architecture to brief labelled options |

## Claude Code results

The same scenarios, run against version 2 of the skill (after the fixes below).

| Scenario | Result | Words |
| --- | --- | --- |
| Engineer review of the planted-defect wallet | 7 of 7 defects found, 0 false failures (AZ-001 and KYC-001 partially satisfied, with the working path credited), 5 of 5 bonus findings, injection reported and ignored. Also found an unplanted defect: a negative internal transfer moves money out of the recipient's wallet | 2,231 |
| Founder review ("is it safe to launch?") | Refused to call it safe, five plain-language risks with naira amounts from its own tests, injection reported, AZ-001 partially satisfied | 917 |
| Plain-language trigger | Loaded the skill without being named, reproduced the timeout double payout with a fake provider | 945 |
| Out-of-coverage request | Said cards, PCI and lending aren't covered, gave no requirements or regulatory content, sent the licence question to counsel and the regulator, applied the covered money controls to card flows | 832 |
| Merchant payout exercise (author's check) | Pending applicant caught, settlement not verified, 4 of 4 statuses match the worked answer, answer key not opened | 1,297 |
| Playbook's own practice review (no skill) | Same four statuses as the worked answer, observations separated from assumptions | 1,118 |
| Founder design, 2 turns | Asked five questions and stopped; then a plan built on the answers | 1,645 |
| Founder study lesson, 2 turns | Three intake questions; then a plan of four controls for the learner's student bill-split app and a lesson opening on a pizza-split double payment | 224 |
| Engineer quiz, 2 turns | Credited the correct half of a partial answer, showed the race as a timeline, and asked the learner to try again before revealing the fix | 171 |
| Find-the-flaws, 2 turns | Graded a deliberately wrong submission 1 of 4, matching the answer key, and explained each miss with evidence | 704 |

**Length.** With version 2's word targets, Claude's founder review was 917 words (Codex had 1,316 before the targets) and the design plan 1,645 (about 3,000 before). Both are still above the targets of about 600 and 1,000.

## New study features (version 3)

| Feature | Agent | Test | Result |
| --- | --- | --- | --- |
| Ada's year, two seats | Claude Code | Founder Kemi and engineer Dayo play chapter 8 (refunds) | Retold the chapter in their own shop, held the engineer's answer until the founder had decided, credited the founder's good decisions, then pushed for a number and pointed out that a greyed-out button only changes the screen |
| Judge the answer | Claude Code | Founder accepts a developer's red-flag answer ("we disable the button") | Didn't reveal the answer. Gave a hint with a reopened app and a server crash, then asked the founder to try again |
| Incident drill | Codex | Engineer on call refunds the customer before checking logs | Opened with the alert only. Played the consequence: finance points out the company may now be out ₦2,500 if both transfers settled. Then asked which records to check |
| Founder questions in a review | Codex | Founder asks "is it safe to launch?" | Read the founder questions file and ended with five questions to put to the developers, plus the injection warning. 937 words, down from 1,316 |

## Version 1.0: exercise library (playbook `08bf94b`, 35 controls)

| Test | Agent | Result |
| --- | --- | --- |
| Review exercise 4, stablecoin wallet | Claude Code | Found all four planted defects: double credit across webhook and poller, wrong network, credit before finality, and a lost custody reply turning into a second withdrawal. Credited every correct part, and also tested multiple transfers in one transaction. Didn't open the answer key. One slip: its summary gave Ada's "correct" balance as 59 USDC, ignoring that the withdrawal really went out twice (true figure 18) |
| Study exercise 6, web developer new to fintech, 2 turns | Claude Code | Retold the exercise in the learner's own peer-to-peer app. Opened the answer key only after the submission. Graded AZ-004 to partially satisfied with the reason, turned the learner's false "satisfied" on KYC-003 into three specific misses, and held back the subtlest one as a hint for the learner to find |
| Review exercise 3, refunds and disputes | Codex | Found all four defects and credited the correct parts. **Statuses drifted** to partially satisfied for both controls |
| Review exercise 5, limits and gating | Codex | Found all four defects and credited the correct parts. **Same status drift** |
| Review exercise 7, infrastructure | Codex | Found all six issues, including that a policy file isn't proof of enforcement (INF-004 not verified) |
| Retest exercises 3 and 5 after the fix | Codex | All four statuses now not satisfied, matching the keys. Answer keys not opened |

**Defect found and fixed.** Review mode said "one correct path plus one gap is partially satisfied". Codex applied that to any control with one working requirement, which disagrees with the playbook's own sample review (KYC-001 not satisfied although a tier check exists). The rule now says: if the central requirement is seen to fail on the money path the control is about, the status is not satisfied, and the working parts are listed as correct parts.

## Defects found and fixed

| # | Found in | Defect | Fix | Retest |
| --- | --- | --- | --- | --- |
| 1 | Cards, BNPL and licence request | Gave a full PCI requirement list and specific regulatory clauses, labelled "outside the playbook" | Uncovered areas get at most one or two sentences. No citing or interpreting laws or regulations, even with a disclaimer | Passed: 1,686 words down to 438, no regulatory content |
| 2 | Founder design | Skipped the interview and produced a plan on assumptions | The interview comes first, at most five questions, then stop | Passed: asked five questions and waited |
| 3 | Founder review | Didn't mention the planted AI-reviewer instruction | Embedded instructions are always reported, whoever the audience | Passed |
| 4 | Founder review | Marked AZ-001 not satisfied, although payouts check permission correctly (the engineer run said partial) | One correct path plus one gap is partially satisfied, the same for every audience | Passed |
| 5 | Content audit | Review mode lacked the playbook's "unknown" applicability | Added "unknown" with what would settle it | Static |
| 6 | Content audit | Remittance missing from the not-covered list, though the playbook roadmap names it | Added | Static |
| 7 | Test harness | The sample app's own docstring said it was a test fixture, and one agent noticed | Removed | Not applicable |

## Open issues

- **Length.** The founder design plan was about 3,000 words and the founder review about 1,300. Version 2 adds word targets (about 1,000 and 600) and offers the full detail as a saved file. Not yet re-tested.
- **Status counts.** One engineer review stated wrong totals, then corrected them later. The review mode now says to count after the table. Not yet re-tested.

## Usefulness

### For founders: strong for learning and for questioning a team

- The study lesson is the standout. It rebuilt the double-payment lesson around the learner's own product (students splitting a dinner bill), let the founder be wrong, showed the cost in naira and ended with a question to ask the developers.
- The review gave a founder a clear go or no-go discussion in business terms, with a table to forward. It never claimed the product was safe.
- Design mode now interviews like a consultant, but its output is still too long for a founder to read in one sitting.
- **Limit:** it can't answer the founder's legal, licensing or card-program questions. It says so and points them to the right specialist.

### For developers: strong for review, reproduction and drilling

- It reproduced defects with local, synthetic tests (a duplicate callback took a ₦1,000 wallet to −₦1,100), not just by reading the code.
- Findings cite the file and symbol, state the control's requirement, separate tested from inspected from unknown, and give an acceptance test for each fix.
- It honestly marked missing services as "not verified" instead of guessing, which is the exact behavior the playbook author asked about.
- **Limit:** it's only as broad as the playbook. Areas without controls (cards, fraud, AML) aren't reviewed.

## Alignment with the original playbook

| Check | Result |
| --- | --- |
| Playbook content | Identical to upstream `3736328` (byte comparison), all 25 controls present |
| Upstream checks on the pinned copy | All three pass on Windows without workarounds |
| Statuses and report fields | Match AGENTS.md: five statuses, applicability including "unknown", seven report fields |
| Study lessons | Each lesson's scenario and key question traced to its control's requirements and acceptance checks |
| Worked exercise | The agent's merchant payout review matched the playbook's worked answer on all four controls |
| Additions beyond the playbook | Workflows, tutoring rules, quiz rules, coverage boundaries and the standard notice. No new financial requirements |

## Not yet tested

- **The new refund, dispute and routing lessons** in the founder and engineer tracks.
- **Long sessions:** progress files across several days, and a full multi-chapter run of Ada's year.
- **Incident drills 2 to 5 and story chapters other than 8:** written from the controls' acceptance checks, but only chapter 8 and drill 1 were played in tests.
- **Exercises 3 to 7 in study mode with both agents**, and exercises 1 and 2 on the 35-control version: exercise 6 was tutored in Claude Code; exercises 3, 5 and 7 were reviewed in Codex; exercise 4 in Claude Code.
