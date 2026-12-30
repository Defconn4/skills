# Recover and attribute commits

1. Gather branch names, commit IDs and ranges from the actor's push events. Page through current branches for each selected project. Follow relevant published merge request source histories as well. Deleted and rewritten branches may have recoverable tips in events or review records.
2. Query each distinct history using the available GitLab commit listing or verified local refs. Filter by confirmed author identifiers. Where server filters use the committer timestamp, widen the search or examine relevant history without that filter. A late rebase can put the author timestamp well outside the committer range. State any remaining coverage limit.
3. Validate the actual author and author timestamp before counting. A committer, pusher or merger can be a different person. For a report explicitly about pushes use the push timestamp and label the event accordingly. Do not silently mix the two measures.
4. Use the full commit ID plus project identity for deduplication across refs. Keep distinct authored merge or squash commits. Note overlapping work if a squash and its individual commits both appear. Honor any requested exclusions.
5. Read the subject and body. Inspect the smallest relevant diff if the message leaves the effect unclear. Summarize the change in past tense. Preserve uncertainty when a diff is unavailable. Never turn a commit description into a claim about deployment.

**Check** · A contributor pushes three commits written by colleagues and one of their own. Their own commit also appears on two other branches. There is one verified authored commit for that project. The push is a different kind of evidence.
