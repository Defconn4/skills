# Decide what to do with feedback

## Read the thread in context

Page through general notes, inline threads, replies and resolutions. Ignore automated noise. Follow later commits. If a page was truncated, try an authorized read-only source or state the gap. Group duplicates, link the original and keep the host's resolution state separate from the current code.

| Assessment | Required explanation |
| --- | --- |
| ACCEPT | The trigger is real and a proportionate change would prevent it. |
| REJECT | A specific rule, code path or observation contradicts the proposed change. |
| INVESTIGATE | A named input, version or decision would settle it. |
| Already addressed | Identify the later change or check that removed the original problem. |

## Check names before raising a concern

Compare established identifiers, public files, imports, exports and consumers against the target. Flag an incidental rename only when introduced here and consequential. Show the original and changed spellings and one affected caller, integration or test. Prefer retaining the existing contract when the requested behavior can change independently. Distinguish an intentional compatibility migration from cosmetic churn. Follow the repository's conventions for error handling, messages and shared utilities when a deviation has an observable cost.

## Write a useful comment

Start with the actor's action or a specific input. Identify the exact symbol, relative `path:line` and stable link at the reviewed revision. Check the line in the published diff. Label supporting definitions outside the diff and link them separately. Distinguish a declaration from the code that executes it. If line links are unavailable, give the revision and a precise local locator.

Explain what happens, which requirement makes that a problem and what would prove the fix. Identify simulated values. Keep the smallest useful correction and its expected result together. Match the user's requested tone. For a routine reply, a short paragraph usually suffices. Use numbered steps only when the author needs to perform several actions. Do not invent firsthand experience for the requester.

For a teaching review, show the supplied sample first, then change one value and ask a question the author can answer from the cited code.
