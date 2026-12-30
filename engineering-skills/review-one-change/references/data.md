# Review changes to persisted data

Use when a change alters a schema, file format, index, backfill or stored representation. Discover the repository’s migration and rollback model before assessing compatibility.

1. Identify published versions and target history. Check allowed dependencies, ordering and whether already distributed transformations would be rewritten. A clean installation alone cannot establish that existing users can upgrade.
2. Inspect assumptions before writes. Look for missing, duplicate, malformed, conflicting and oversized inputs. Establish which value is authoritative. Preserve it. Permit a fallback only if deterministic, documented and valid in the final representation. Reject guessed identities, silent truncation and unaccounted loss.
3. Follow values, relationships and counts through the conversion. Check them before dropping old data or tightening constraints. Verify the migration can distinguish converted, untouched, repaired and rejected items. Inspect restart behavior after partial failure.
4. For anomalies, look for actionable diagnostics with an operation version, safe record references, reason, action and recovery step. Check outcome totals and a read-only way to reconcile missing detail. Keep names, private identifiers, payloads and secrets out of diagnostics. Ensure failures remain diagnosable after rollback.
5. On disposable synthetic data, mix a valid record with a recoverable anomaly. Verify results and warnings. Exercise an unsafe case, safe stop, rollback or documented recovery, and retry. Where supported, compare a fresh installation and a populated upgrade at the same final version. Verify the direct upgrade from the published target. Never use live data for experiments.

Explain concrete loss, incompatible reads or blocked upgrades separately from missing test evidence. Name any path that remains untested.
