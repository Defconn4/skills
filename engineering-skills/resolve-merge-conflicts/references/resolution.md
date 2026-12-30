# Reconcile the result against both parents

In commands below, use shell variables containing verified full commit IDs. Replace example paths with the actual repository-relative paths. Run each operation from the chosen checkout.

## Establish intent before choosing lines

```sh
git log --left-right --oneline "$source...$target"
git diff --find-renames "$base" "$source"
git diff --find-renames "$base" "$target"
```

Inspect relevant commits one at a time using `git show`. Include user-named files and dependencies, even if Git reports no overlap. Find behavior added on each side and behavior intentionally removed. Check renamed symbols, validation, defaults, public interfaces and side effects against callers.

For a new ordinary merge on the chosen source with permission to update its index, use `git merge --no-commit --no-ff "$target"`. Skip this when resuming. An already-contained target needs no empty commit. If the command fails, inspect status, unmerged entries and the merge parent. A blocked command without a merge in progress needs diagnosis before continuing.

## Inspect unresolved and already resolved paths

```sh
git ls-files -u
git diff --cc
git show ":1:$path"
git show ":2:$path"
git show ":3:$path"
```

In an ordinary merge the stages are base, current source and incoming target. Read only stages present at each path. Add/add can lack a base. Delete/modify can lack one side. For moves, inspect the old and new paths and surviving imports. For a staged resolution, compare the index entry, working copy and each parent. Preserve unrelated work and partial resolutions.

Reconcile compatible intent from both sides. Avoid choosing an entire file by habit. Preserve established names, distinct tests, valid fixtures and negative cases. Use the repository's own generators for derived files when appropriate. If intent is incompatible, identify the specific decision and its consequence before asking the user. Leave ambiguous paths unresolved and continue independent work.

## Verify the exact result

- Stage only resolved paths within scope when permitted. Include both ends of a rename and actual deletions. Account for automatically staged files. Never stage unrelated edits. Check unstaged changes with `git diff` and staged changes with `git diff --cached`. Inspect whitespace errors in both with `git diff --check` and `git diff --cached --check`. Check changed files for leftover conflict markers. Investigate intentional marker examples separately.
- For a staged merge, require an empty `git ls-files -u` before declaring it resolved. Run `git diff --cached --find-renames "$source"` and the equivalent against `"$target"`. Run `git diff --cached --check` against each parent. Look for dropped logic, duplicate changes and unexpected files. If staging belongs to the user, compare the working files to each parent instead and list outstanding index entries.
- Identify the affected checks from the project's instructions, test definitions and call sites. Use explicit selectors. Never run a selector that expands to the entire suite when empty. Confirm imports and dependencies point to this checkout. Isolate shared resources. Check documentation-only changes by inspection. Run scoped static checks where they add evidence.
- Record actual exits and failed prerequisites. Distinguish failures on an unchanged parent. Recheck affected behavior after fixes and hooks. A passing working tree establishes little about a different index. Ensure the tested files match the proposed commit. Hold publication if required checks failed or could not run.
