# Reconcile ordered changes and stored data

## Discover the repository's history model

Compare the source, target and pending result even if the changes merged automatically. Identify version IDs, ordering metadata, dependency edges, generated plans, snapshots, compatibility checks and consumers. Determine whether parallel updates, a linear sequence or explicit joins are supported. Distinguish published or deployed versions from private, unapplied work.

- Preserve distributed history and any protected baselines. Do not regenerate a fingerprint simply to satisfy a failing test. A version already recorded as applied might skip a dependency inserted behind it.
- Where a single sequence is required, align only demonstrably unpublished steps after the actual target tip. Preserve internal order and stable IDs. Update dependent metadata, references and tests together. Where branches are supported, follow the project's existing reconciliation mechanism. Verify the resulting graph and ordering with the project's own tooling.
- If only the incoming side changed the history, verify the merged version matches it. Avoid gratuitous edits. If two source branches introduce competing successors, keep their resolutions independent and flag the need to recheck the later one after the first lands.
- When deployment state is unknown and would change the safe choice, preserve existing history and report the missing fact. Do not silently rewrite a published step.

## Verify the data path

Check preconditions before destructive changes. Include malformed, duplicate, missing and conflicting inputs. Preserve authoritative data, use only justified fallbacks and account for every affected record. Inspect the resulting values, relationships and counts before data removal or stronger constraints.

Preserve actionable diagnostics with safe references and outcome counts. Omit private values and secrets. Check that failures are visible even after rollback and that unsafe transformations cannot be reported as successful.

Use disposable storage with representative synthetic data. Exercise the published target to the resolved version. Where applicable compare with a fresh installation at the same version. Test a valid input alongside a recoverable one, then an unsafe input with rollback or documented recovery and retry. Keep historical assertions at their intended versions. Retain tests from both sides where they cover different boundaries. State any intentionally irreversible step and any upgrade path that remains unverified.
