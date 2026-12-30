---
name: review-open-mrs
description: Review the open merge or pull requests in a selected repository, including drafts. Coordinate evidence checks and produce a consolidated report with comment drafts. Use for batch review. For one specific request, use a focused review instead.
---

# Review open requests

Review every author in comments-only mode, including the requester. Default to a private report. Posting requires explicit permission for the selected scope. Never edit source, approve, merge, resolve threads, change descriptions or update issues. Only the coordinator may publish.

1. **Choose the repository.** Verify the requested host, owner and repository against its remote or supplied URL. The directory where you started may be unrelated. If multiple targets are plausible, ask which one before enumerating requests.
2. **Take a snapshot.** Page through all open requests including drafts unless excluded. Record each URL, local number, author, source project and branch, target, both revision IDs and latest check status. Report an empty list only after confirming coverage. For concurrency, forks or overlapping changes, read [Coordinate the batch](references/coordination.md).
3. **Assess each request.** Read its description, requirements, published diff, tests and discussions. Inspect later commits before repeating a concern. Verify realistic triggers and compare the target. Record clean requests too. Use [Evidence and feedback](references/evidence.md) for disputed results, linked changes, naming issues and comments. For execution or stored data, use [Verification](references/verification.md).
4. **Reconcile.** Recheck open state, revisions and replies before reporting or posting. Revisit changed evidence. Withdraw disproved claims and hold unresolved ones. Read [Publishing](references/publishing.md) only if posting is authorized or a prior write must be reconciled.
5. **Deliver.** Re-list open requests and account for additions, closures and changed revisions. Honor a narrower output request first. For drafts only, return just the drafts and necessary limitations. Otherwise save a [batch report](assets/report.md) at the requested location or a new private scratch path. Link the saved file and summarize recommendations, gaps and unresolved decisions. If saving is unavailable, return the report inline.

The skill works independently. If an available `review-one-change` skill is used for extra depth, constrain it to findings only on the selected revisions. Keep all fixes and publication outside that delegation.
