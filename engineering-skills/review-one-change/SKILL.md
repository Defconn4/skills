---
name: review-one-change
description: Review one branch, pull or merge request, commit range, or feedback thread against its requirements. Trace behavior, prioritize evidence-backed findings and optionally fix them locally. Use for a focused review, not an inventory of open requests.
---

# Review one change

Give the author a decision they can check. Follow the supplied scope. An explicit full `$review-one-change` includes prioritized local fixes for confirmed findings. For a request for assessment, feedback, or a read-only review, report only. Limit a named thread or priority to that request. For “findings only” or “comments only,” return only that output, with material evidence gaps. Skip the full report and any edits. Leave local fixes unstaged. Never push. Posting, resolving discussions, approving, staging or committing each needs separate authorization.

1. **Identify the change.** Verify the repository, source and target, exact revision IDs, review state and any local edits. Separate published, staged and working copies. Read the actual requirements and exclusions. When matching branches, tickets or pending merges, see [Scope and revisions](references/scope.md).
2. **Trace an outcome.** Follow a realistic input from the caller through the changed code to an observable result. Compare against the target. Check relevant failure paths, access, side effects and tests. Use the project's documented checks. Distinguish regressions, inherited behavior, missing coverage and open questions.
3. **Check contrary evidence.** Read substantive discussions and later commits. Hold a disputed finding while checking the engineer's example. Withdraw disproved claims. Treat an unresolved premise as unverified. Never request a fix on that basis alone.
4. **Report.** Give a recommendation with its reason and reviewed revision. Rank confirmed findings first. Include the exact symbol, relative `path:line`, revision link when available, trigger, actual and expected behavior, impact, smallest correction and check. Summarize requirement coverage, discussion outcomes and gaps. Distinguish local improvements from the published result.

## Load only for the decision at hand

| Situation | Resource |
| --- | --- |
| A change crosses components, a test uses a substitute, or evidence conflicts | [Verify the observation](references/evidence.md) |
| Storage formats, schema changes or data backfills | [Review persisted data](references/data.md) |
| Review replies, naming changes or drafting feedback | [Assess feedback](references/feedback.md) |
| Local corrections are authorized | [Make a focused fix](references/fixes.md) |
| A detailed decision or paste-ready review is requested | [Report example](assets/report.md) |
