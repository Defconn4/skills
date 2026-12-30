# Attribute merge request actions

Start from dated events for the selected account. For each event, find the project that owns the merge request and its project-local number. A comment's ID identifies the comment. Its parent identifies the merge request. For a fork, the source project can differ from the project holding the discussion.

| Action | Evidence to count | Common false positive |
| --- | --- | --- |
| Opened | Creation time and author match | An older request updated this week |
| Reviewed | A dated review or substantive feedback from this actor | Reviewer assignment or a system notification |
| Commented | A dated note by the actor with enough context to summarize | A quoted reply written by someone else |
| Replied in a thread | A dated reply by the actor linked to the discussion and request | A notification or someone else answering the actor's question |
| Approved | An identifiable approval event with time | Current approval state without a date |
| Merged | Merge time and the actual merge actor | The author's request was merged by someone else |
| Resolved conflicts | A linked resolution commit or explicit account of that action | An ordinary branch update |

When the event stream is partial, use targeted author, reviewer, branch and commit searches as leads. Read relevant notes, replies, activity and commits through the last available page. Recheck action dates. A later edit to a note cannot establish that the review was given that day. Combine repeated actions per request and local day. Summarize the substantive topic without quoting private discussion text.

For a missing page, record which project, interval and category remain uncertain. Avoid scanning unrelated histories to make an incomplete report appear complete. Use the selected host's equivalent data fields when working from an export.
