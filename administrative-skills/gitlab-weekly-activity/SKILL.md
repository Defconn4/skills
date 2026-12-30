---
name: gitlab-weekly-activity
description: Compile a read-only weekly or date-range report of a contributor’s verified commits and merge request actions in GitLab. Use for time entry descriptions, personal activity summaries or stand-up notes. Skip code review and project-wide delivery metrics.
---

# Report a contributor’s activity

Answer who did what, where and when. Use an authorized read-only GitLab connection or a supplied export. A local Git history can establish commits only. Say which source you used. Return the report to the requester without publishing it.

1. **Set the scope.** Resolve the actor, verified author identities, exact projects or group, reporting dates and time zone from the request and available context. For “my work” use the authenticated identity when verified. For group enumeration, date boundaries or ambiguous identities, see [Scope and dates](references/scope.md).
2. **Build the evidence.** Page through the actor's events, relevant refs and merge requests. Verify the person and timestamp separately for every action. A push alone cannot establish authorship. Assignment alone cannot establish review. Use [Commit history](references/commits.md) for branch coverage and [Merge request actions](references/actions.md) for attribution and incomplete event feeds.
3. **Group by local day.** Deduplicate commits by project and full commit ID. Combine one person's actions on the same merge request per project and day. Keep distinct projects separate even when their local numbers match.
4. **Return the result.** Follow the requested format. Otherwise use one copyable text block with newest days first, one short entry per commit and per merge request per day, then a coverage note. Separate days with no verified activity from future dates and incomplete searches. Omit confidential data and unnecessary identifiers.

Use [the report example](assets/report.md) when a layout, length limit or stand-up section matters. Include a stand-up section only when requested or configured by the user. For timesheets such as QuickBooks, draft descriptions only. Leave hours to the contributor and never submit time entries. GitLab timestamps and activity counts cannot establish hours worked or productivity.
