# Try the skills with unfamiliar requests

Run one prompt at a time in a fresh session with the relevant folder available. Give the agent just the prompt. Keep the expected outcomes for the person checking the result. Collect the actual output, any file reads your client shows, and any side effects. If you cannot see file access, mark it unknown. These cases check behavior and scope. They do not measure the learner's long-term ability.

- [Guided Engineering](guided-engineering.json) and [Skill Template](skill-template.json)
- [Resolve Merge Conflicts](../engineering-skills/resolve-merge-conflicts/evals/evals.json), [Review One Change](../engineering-skills/review-one-change/evals/evals.json) and [Review Open Requests](../engineering-skills/review-open-mrs/evals/evals.json)
- [GitLab Weekly Activity](../administrative-skills/gitlab-weekly-activity/evals/evals.json)

Use a disposable directory for generation. For a near miss, allow normal skill discovery without forcing a skill. Compare assisted and unassisted attempts on the same inputs. Revise a rule only when you can name the decision it would improve.

To verify the fictional example separately, run `node --test examples/print-shop/studio.test.mjs` from the repository root. It checks audience selection, what happens between upload and confirmation, and which print shop may book a rush slot. It does not evaluate a language model.
