# Review output

Adapt the sections to the scope. Replace the illustrative details with verified evidence. In a brief review, omit empty sections.

## Decision

Give change and issue links when available. Name both revisions. Explain whether to approve the change, approve with follow-ups, request corrections or withhold judgment. The recommendation has no effect on the hosting service.

## Findings

Order by impact. Name the affected actor, triggering input, outcome, expected behavior, practical impact and smallest fix. Explain likelihood separately using known exposure or state that it is unknown. Use the team's priority scheme if one exists. Link the exact changed line and any supporting code. Say explicitly when there are no supported findings.

**Fictional example** · In `layout/wrap.ts:28`, `fitLine` starts a new line when the next word exactly fills the available width. The specification allows an exact fit. With a five-column line and the text `a b c`, the last word moves unexpectedly. Allow equality and check widths four and five. A real review would include the revision and a verified source link.

## Coverage

| Requirement | Result | Evidence | Remaining question |
| --- | --- | --- | --- |
| One observable outcome | Met, partial, unmet or unverified | Test, observation or finding | Only if relevant |

## Discussion and checks

Record one decision per distinct concern, its original link, current code status and next action. Separate commands actually run from proposed reproductions. State whether each result came from the published change, a local edit or a substitute.

## Local corrections

When applicable, identify the files, explain the changed result and include a copy-ready commit proposal for each independent fix.
