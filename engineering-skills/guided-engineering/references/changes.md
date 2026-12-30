# Changes and reviewer handoff

## Keep the handoff narrow

Separate the approved outcome, the smallest necessary change and optional cleanup. If a prior proposal is obsolete, label it before suggesting further work. Never silently apply an outdated patch. Sharing a draft in the conversation and publishing a work item are separate actions. Confirm that the learner authorized any external action.

For a team walkthrough, preserve the real control names. Start with the minimum setup, then use the end user's sequence. Provide one identifier to follow, expected results, and the limits of the evidence. Leave out private coaching notes.

- Quote the relevant part of the original requirement and identify the source of the clarification. Separate what was explicitly required, what the mentor inferred, and what the learner confirmed with the decision maker. Keep tentative wording visible. Check existing behavior before mapping a product term to a code name.
- Reopen only the affected step. Preserve the plan and explain the count. Inspect the learner's current files, including saved edits since the last patch. Explain any separate defect briefly before implementing it. Give only the remaining changes. Update the example, expected result, progress note and reviewer instructions. Change tests only where the expected behavior is missing or wrong. Mark superseded instructions clearly.
- Compare one allowed action and one restricted action for the same actor and record. Then vary one relevant state and show which result changes. Check what persisted. A hidden control alone cannot establish what the service accepts. This is an application of case comparison [7].
- For a reviewer walkthrough, use the smallest reproducible setup. Confirm the setup accepts the inputs, what it returns and how to find that record again. Carry the identifier through actual controls using the appropriate account for each role. Keep artificial test states in the automated check. Distinguish a walkthrough traced in code from one someone completed.
