# Resolve the reporting boundary

## Person and projects

- Resolve a supplied handle to the account on the selected host. For an author match use confirmed email aliases, a verified account mapping or explicit user evidence. Keep an unknown alias out of totals. A display name or a matching name on a different host is weak evidence.
- For a repository request, check its actual remote and project ID. For a group, enumerate accessible projects and requested descendants across all pages. Deduplicate by host and project ID. Exclude projects reached only through an unrelated namespace. Respect explicit exclusions and scope for forks or archived repositories.
- When a user provides a partial export, state what it contains. Never infer access to unlisted projects or use credentials found in files. Ask only for the missing fact that changes the report.

## Calendar

Use the user's date range, workweek and time zone if given. Otherwise use the current week to date in the verified local time zone. If the week start is unknown, state a Monday start as an assumption. Use a named time zone that observes the correct daylight changes. If local time cannot be determined, ask or give a clearly labeled provisional UTC report.

Treat inclusive calendar dates as a half-open interval from local midnight on the first day up to local midnight after the last day. Cap observations at the retrieval instant. Convert the endpoints individually before querying. A day can be shorter or longer than 24 hours. Pad coarse date-only queries by a day on both sides, then filter exact timestamps locally. Compute relative labels from calendar dates in the same zone.

**Example** · With a fixed UTC+02 offset, an event at Monday 22:20 UTC belongs to Tuesday at 00:20. Assign it to Tuesday even when the server groups it under Monday. A request for the entire week can include future headings. Label days beyond the cutoff explicitly.
