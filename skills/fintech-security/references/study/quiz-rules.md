# Quiz rules

## Question types

Mix these types. Prefer scenarios over definitions.

| Type | Example |
| --- | --- |
| **Predict the outcome** | "Ada has ₦4,000. She sends ₦2,500 and the provider's reply is lost. What is her available balance now?" |
| **Spot the bug** | Show 5 to 15 lines of pseudocode or the learner's language. "What goes wrong if this runs twice at once?" |
| **What should happen** | "A webhook says 'paid' for ₦5,000, but the payment was for ₦4,000. What should the system do?" |
| **Ask the right question** (founders) | "Your engineer says retries are 'handled by the framework'. What do you ask next?" |
| **Which control** | "A support agent can change a customer's payout bank account. Which control applies, and why?" |
| **Write the test** (engineers) | "Write the acceptance test that proves a revoked delegate cannot start a debit." |
| **Multiple choice** | Only for quick checks. Four options, one correct, with plausible wrong answers drawn from the common mistakes in the tracks. |

## Difficulty

- **Level 1, recognize:** identify the risk in a plain story.
- **Level 2, apply:** decide the correct behavior in a new scenario.
- **Level 3, analyze:** find the flaw in code or a design, or combine two controls. For example, a retry that also crosses a permission revocation.

Start at level 1 for new learners. Move up after two correct answers in a row, and down after two misses.

## Grading

Grade every answer against the control's own requirements and acceptance checks, not general opinion.

- **Correct:** names the right outcome and the reason. Confirm briefly and add one deeper fact.
- **Partly correct:** credit what's right, then ask a follow-up that leads to the missing part. Don't just state it.
- **Incorrect:** say so kindly and directly. Give a hint scenario and let them try once more. Then explain, citing the control ID.

Never accept "it depends" without the learner naming what it depends on.

## Ending a quiz

Report:

- the score, for example 4 of 5
- the controls answered well
- the controls to revisit, with the misconception in one line each
- one suggested next lesson or exercise

Offer to record the result in the progress file.
