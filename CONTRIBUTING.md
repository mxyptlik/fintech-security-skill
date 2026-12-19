# Contributing

Thanks for helping people build safer fintech products. Use fictional names, amounts and references everywhere. Never include customer data, real incident evidence or secrets.

## What you can contribute

| Contribution | Where |
| --- | --- |
| Study scenarios, story chapters, incident drills, quiz questions, common mistakes | `skills/fintech-security/references/study/` |
| New exercises (see the roadmap and the shape to follow) | `skills/fintech-security/references/exercises/` |
| Founder questions and failure-window test recipes | `skills/fintech-security/references/founder-questions.md`, `test-recipes.md` |
| Improvements to the review, design or study workflows | `skills/fintech-security/references/modes/` |
| Coverage for a "not covered yet" area | Open an issue first. See below |
| A test report from using the skill | Open an issue with the mode, agent and version, what worked and what didn't |
| Corrections to a control | Upstream, at [Fintech Security Playbook](https://github.com/Commando-X/Fintech-Security-Playbook). Not here |

## Rules

- Don't edit `skills/fintech-security/references/playbook/`. It is a pinned upstream copy.
- Every requirement you state must trace to a control ID. General advice must be labelled as outside the playbook.
- Keep `SKILL.md` short. Put detail in `references/`.
- Don't add legal, licensing or regulatory advice, or prescribe an architecture.
- Run the check before opening a pull request:

  ```sh
  python scripts/validate-skill.py
  ```

## Adding a new coverage area

New areas, such as cards or lending, need controls in the playbook's format: requirements, acceptance checks and a cited source. The preferred route is contributing them upstream so everyone benefits. Open an issue here first to agree on the plan. Mark new material as draft until someone with domain experience has reviewed it.

## Syncing the upstream playbook

1. Clone the upstream repository and choose the commit to adopt.
2. Replace `skills/fintech-security/references/playbook/` with `git archive <commit>` output, excluding `.github/` and `.gitignore`.
3. Update the pinned commit in `skills/fintech-security/references/UPSTREAM.md`.
4. Check whether new or renamed controls need updates in `coverage.md`, the study tracks or the modes.
5. Run `python scripts/validate-skill.py`.
