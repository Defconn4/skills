# Verify an observation

## Follow one example through the system

1. Find related changes through linked tasks, callers and discussions. If a claim crosses two changes, read both published diffs, requirements, threads and relevant tests. Record both revision IDs, targets and the versions actually exercised. Respect a user who limited the review to one component.
2. Keep the actor, record and exact field constant. Trace the initiating action through the caller, transport or function boundary, receiving code, transformation and returned or stored value. Use a populated example to assess an item. Read it back after a write. For an asynchronous effect, observe completion separately from acceptance.
3. Identify who supplied each value. A stub demonstrates the consumer's handling of that input. A schema declares a contract. A direct function call establishes behavior inside that call. To claim the assembled system produced a value, exercise that path on the identified revisions or cite a test that did. A previous release establishes evidence about that release.
4. Include the exact fixture assignment or the request and assertion. State what was simulated. For timing or concurrency concerns, give the ordering that triggers the failure and check the controlling transaction or synchronization boundary.
5. Compare a second input only after the original is clear. Identify the changed value, what remained fixed and why the variation is allowed. If the expected result depends on a rollout sequence or an unconfirmed exception, ask before treating it as settled.

## When an engineer contradicts the finding

Pause the finding and any related fix, blocking recommendation or draft. Start with the engineer's firsthand observation, request, response or screenshot. Check version, account, data and settings before replaying the same action on safe inputs. If the evidence refutes the claim, withdraw it explicitly and revise the decision. If it remains disputed, cite both observations, specify the missing fact and mark it **INVESTIGATE**. Draft a correction for an existing discussion. Publish only if authorized.

## Worked example

A chart test injects an empty list and the chart displays “No samples.” A maintainer shows a successful request with twelve values. The test proves the empty state is rendered. It supplies no evidence that the reader drops samples. Verify the reader on the same input and revision before asking anyone to change it. If the chart displays twelve values, withdraw the data-loss finding.
