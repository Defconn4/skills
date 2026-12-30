---
name: resolve-merge-conflicts
description: Reconcile conflicting Git changes on the current source branch or an explicit set of branches or change requests. Reconcile both parents, verify affected behavior and optionally run a per-branch skill or publish authorized results. Skip ordinary code review, rebase and cherry-pick conflicts.
---

# Resolve Git merge conflicts

Treat an explicit source list as the complete write scope. Otherwise use the current source branch. Verify the selected repository, branch, target and both tips. Keep existing work and unrelated worktrees intact. Never reset, stash, clean or abort someone else’s work. Never force-push.

- **Default** · Resolve and stage locally. Honor analysis-only, user-managed staging and local-commit-only instructions. Starting a merge can change the index. If the index must stay untouched, use [Isolation and permissions](references/worktrees.md) before doing anything.
- **Publication** · An explicit `--push` or equivalent request allows a verified resolution commit and ordinary push to the named source only. It does not authorize updating the target, merging a hosted request, messaging, approving or resolving discussions. Treat options as natural-language instructions, never as shell input.

## For each distinct source

1. Inspect status, staged and unstaged changes, untracked files, worktrees, unmerged entries and operation state. Pin source, target and merge base. For forks, multiple sources, uncertain targets, busy checkouts or pending work, read [Isolation and permissions](references/worktrees.md).
2. Compare both histories and the changes on each side, including overlapping paths merged automatically. Resume only a matching merge. For a new permitted merge, merge the verified target into the source without committing. Use [Resolve and verify](references/resolution.md) for index stages, changed behavior and focused checks.
3. If a stored format, database migration or versioned data transformation changed, read [History and stored data](references/data.md). If `--skill NAME` or a follow-up was requested, use [Per-branch work](references/per-branch-skills.md). Additional instructions never expand permissions.
4. Check the result against **both parents**. Run only relevant checks from the selected revision. Preserve unverified work. Before committing, pushing or cleaning up a temporary worktree, use [Publication and cleanup](references/publication.md).
5. Report per source the revisions, resolutions, affected paths, checks and remaining decisions. Distinguish working, staged, committed and remotely verified results. Identify any retained worktree and why it remains.

For an example of merging intent across paths, see [Worked decisions](references/examples.md).
