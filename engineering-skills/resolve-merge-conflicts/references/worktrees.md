# Identify the checkout and permitted operation

## Capture the starting state

Read the applicable repository instructions. Use explicit working directories. Inspect before any operation that could alter a branch or index.

```sh
git status --short --branch
git worktree list --porcelain
git diff --stat
git diff --cached --stat
git ls-files -u
git rev-parse --verify -q MERGE_HEAD
```

Read actual staged and unstaged diffs for affected files. Respect restricted paths and avoid printing credentials. A missing merge parent is normal outside a merge. Check status for a rebase, cherry-pick, revert or another operation before treating unmerged entries as an ordinary merge.

## Select and pin

- Resolve links, fork remotes and branch names to the source project and full branch. Deduplicate on that pair. Verify the open request, actual target, pipeline and relevant feedback when available. Compare a user-specified target with any existing merge and the hosted target. Resolve material disagreement before writing. Never guess a default branch.
- In a writable operation fetch only the needed refs from their verified remotes. In read-only mode leave refs and files unchanged. Record the precise source, target and merge base. Check for shallow history or multiple bases before attributing an absent change. Compare the local and published source, including local-only commits. Keep unrelated commits out of any publication.
- Resume an in-progress merge only when the current branch, its pre-merge tip and merge parent match the requested operation. Preserve partial resolutions. If the target advanced, distinguish the original parent from the new remote revision. Never restart over the user's work. Explain what needs reconciling.

## Pick the working location

Treat an existing operation, unrelated staged changes, or a file that could be overwritten or mixed into the resolution as a busy checkout. An unrelated, non-overlapping untracked file can remain in place. Compare its path with both sides, including renamed destinations and directory collisions. If safe isolation is uncertain, use a separate checkout. Never remove a file just to make the checkout appear clean.

| Case | Action |
| --- | --- |
| Analysis only | Inspect existing state. Explain proposed resolutions. Create no merge, worktree or index change. |
| Matching pending merge | Work in place. With user-managed staging, edit permitted working files only and leave stage entries unchanged. |
| User owns staging, no merge underway | Avoid starting a merge in their checkout. If a temporary simulation is permitted, produce a reviewed patch or instructions in isolation. Explain what still needs applying and staging. |
| Available source and default mode | Use the actual source checkout with the verified target. |
| Source busy, local history diverged or multiple branches | Keep the existing checkout intact. Use a separate clean worktree at the verified source revision for each independent operation. Identify detached results clearly. |
| Remote-only source | Verify the publishing destination first. Use a tracking branch if appropriate, or an isolated detached checkout based on the exact remote tip. |

Record each temporary path and its purpose. Do not remove pre-existing worktrees. Give each source a single writer. Where scoped parallel work is authorized and available, assign a branch and checkout to each worker, with pinned inputs, operation permissions, relevant instructions and follow-ups. Queue capacity limits or proceed serially. Keep repositories with shared state isolated and prevent workers from publishing independently.
