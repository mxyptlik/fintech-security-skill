# Learning with the fintech security skill

Study mode is a tutor that lives in your coding agent. It teaches how money-moving products fail, using the [Fintech Security Playbook](https://github.com/Commando-X/Fintech-Security-Playbook)'s controls as the syllabus, and adapts every lesson to the product you're building.

```
/fintech-security study        (Claude Code)
$fintech-security study        (Codex)
```

## The learning path

```mermaid
flowchart LR
    A["1 · Foundations<br/>Pay once, hold the money,<br/>both sides together"] --> B["2 · Building<br/>Permissions, identity tiers,<br/>provider events, refunds"]
    B --> C["3 · Operating<br/>Reconciliation, disputes,<br/>limits, incidents"]
    C --> D["4 · Platform<br/>Gateways, switches, crypto,<br/>infrastructure"]
```

| Level | You'll be able to… | Lessons (founder · engineer) | Practice |
| --- | --- | --- | --- |
| **1. Foundations** | Explain why a payment can go out twice, why "timeout" means "unknown", and why fees and both sides of a transfer matter | Founder 1 to 4 · Engineer 1 to 4 | Story chapters 1 and 2 · Exercise 1 · Incident drill 1 |
| **2. Building** | Decide who can move money, when identity checks gate it, what others may see, and what exactly a customer approved | Founder 5 to 8, 10, 11, 16 to 18 · Engineer 5, 7 to 11, 14, 15 | Story chapters 3 to 6, 12, 13 · Exercises 2, 5, 6 · Incident drill 3 |
| **3. Operating** | Prove the books match the bank, handle refunds, disputes and limits, and run an incident from the evidence | Founder 9, 13, 14, 19 · Engineer 6, 12 | Story chapters 8 to 10, 14 · Exercise 3 · Incident drills 2, 4, 5 |
| **4. Platform** | Apply the same rules to currency conversion, checkout, routing, crypto and the servers underneath | Founder 12, 15, 20 to 22 · Engineer 13, 16, 17 | Story chapters 7, 11, 15, 16 · Exercises 4, 7 |

You don't have to follow the levels in order. If you're building something, the tutor reorders lessons so the controls that matter for your product come first.

## Pick your seat

| You are… | Start with | Then |
| --- | --- | --- |
| **A founder or product lead** | The [founder track](skills/fintech-security/references/study/founder-track.md): 22 lessons, no code | "Judge the answer" drills with the [questions to ask your developers](skills/fintech-security/references/founder-questions.md) |
| **An engineer** | The [engineer track](skills/fintech-security/references/study/engineer-track.md): 17 lessons with mechanisms and common mistakes | The [exercises](skills/fintech-security/references/exercises/README.md) and the [failure-window test recipes](skills/fintech-security/references/test-recipes.md) |
| **A developer new to fintech** | Exercise 6 (privacy) or 1 (payouts): no background needed | The engineer track from lesson 1 |
| **A founder and an engineer together** | [Ada's year](skills/fintech-security/references/study/stories.md): 16 chapters played from two seats | One chapter per week as a team ritual |
| **On call, or about to be** | The [incident drills](skills/fintech-security/references/study/incident-drills.md) | The month-end and reconciliation lessons |

## Everything in study mode

| Format | What happens | How long |
| --- | --- | --- |
| **Guided lesson** | Scene, explanation, check question, apply it to your product, recap. One control at a time | 10 to 15 min |
| **Quiz** | One question at a time, three difficulty levels, a hint before any answer, a score at the end | 5 to 10 min |
| **[Ada's year](skills/fintech-security/references/study/stories.md)** | One continuing story. The founder decides what the customer sees; the engineer writes the test that proves it | 10 to 15 min a chapter |
| **[Incident drills](skills/fintech-security/references/study/incident-drills.md)** | You're on call. Clues appear only when you ask. Acting before checking has consequences | 15 to 20 min |
| **[Exercises](skills/fintech-security/references/exercises/README.md)** | Review a small fictional service with planted bugs and correct parts, then get graded against the answer key | 20 to 60 min |
| **Judge the answer** | Read a developer's answer to a money-safety question. Would you accept it? | 5 min |
| **Design drill** | Given a one-line product idea, name the controls that apply and why | 10 min |

Progress is saved to `fintech-study-progress.md` in your project, so you can stop and continue another day.

## What a session looks like

These excerpts are from real test runs, lightly trimmed.

**A founder building a student bill-splitting app asks for a lesson:**

> Tolu, Chidi and Amaka shared a pizza. Tolu opens your app to pay Chidi her share of ₦2,500. She's in the library basement, where the signal is terrible. She taps **Send**, and the spinner keeps spinning. After 10 seconds she gets an error, so she taps **Send** again. This time it says "Sent ✓".
>
> Later that night, Chidi tells her he got ₦5,000.
>
> **In your view, what should have happened when Tolu tapped Send the second time?**

**An engineer gives a half-right quiz answer:**

> You got part 1 right. Part 2 doesn't fix it yet. The handler **already** checks Redis on its first line, and that check is the part that failed. Picture the timeline:
>
> ```
> t=0.0ms  Request A: redis.get(key) → None
> t=0.1ms  Request B: redis.get(key) → None
> t=0.2ms  A: debit + insert, commit
> t=0.3ms  B: debit + insert, commit
> ```
>
> **Try once more:** what could enforce "only one transfer per key" atomically, in the same place the debit is written?

**An on-call engineer refunds a customer before checking the logs:**

> **02:16 WAT. Finance messages you:**
> "You've credited Ada ₦2,500. If both transfers actually settled, we're now out ₦2,500. Have you confirmed what happened?"

## Rooted in the playbook

Every lesson, chapter, drill and exercise names the playbook control it teaches and uses that control's own MUST requirements and acceptance checks as the answer. The skill adds ways to practise; the playbook stays the source of what "correct" means. When the playbook adds a module, the matching lessons and exercises follow. See the [exercise roadmap](skills/fintech-security/references/exercises/README.md#roadmap).

The controls are drafts awaiting peer review, and study mode says so once per session.
