# Verify publication and clean up safely

## Before a local commit

Check the requested mode. If the user asked to stop after resolving or staging, leave the result there. A commit request alone confers no publishing permission.

For an authorized new merge commit, record the reviewed index tree with `git write-tree`. Check the source and target tips again. If either moved, assess the new commits, refresh the resolution and repeat affected checks. Never discard user work to restart. Use the repository's message format and normal hooks. Verify `git show -s --format='%P %T' HEAD` against the two expected parents and tested tree. Investigate any difference before publishing. Keep separate follow-up commits explicit.

## For an authorized push

Verify the source project's remote and full branch destination. Compare outgoing history with the authorized work. Omit unrelated local commits by using the correct verified source checkout from the start. Stop on divergence or uncertain destination. With verified variables, use an ordinary explicit push.

```sh
git push "$remote" "HEAD:refs/heads/$branch"
git ls-remote --heads "$remote" "refs/heads/$branch"
```

Compare the remote branch ID to the intended commit independently. On a timeout, check remote state before considering any retry. Never force a push. Recheck the hosted request's conflict state and checks on the same revision if available. Distinguish pending automation from completed local verification.

## Temporary worktrees

Keep the launch checkout, pre-existing worktrees and any path the user wants to retain. For each path created solely for this operation, remove it only after its result is safely accounted for. For a resolved branch, verify the commit is present on the remote source, including when the user pushed it themselves. Retain local-only, staged, uncertain or in-progress results and report their exact paths.

Check for pending operations, unpublished history, index or working changes and untracked or ignored files. Preserve anything uncertain. From another checkout, use `git worktree remove -- "$worktree"` without forcing. Verify both the path and its entry in `git worktree list --porcelain` are gone. Keep the branch. Report cleanup failures.

## Hand off

For each source include the request link when available, both parent IDs, key decisions by path, history changes, checks run, follow-up results, staging, local commit, verified remote state, pending checks and retained worktrees. Separate unrelated edits and any decisions still needed.
