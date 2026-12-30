# The poster that vanished

*A fictional print studio. A real sequence of mentoring decisions.*

A designer picks Elm Print first and Bay Print second for a poster called **Fern**. The first shop can help while the proof is missing. Once production begins, each shop sees the work in its own queue.

## Can Elm Print see Fern?

Predict **yes** or **no** before opening each answer. Keep track of what changes at each step.

<details>
<summary>1. The designer asks for help. The proof is missing and both shops are idle.</summary>

**Yes.** Elm Print is first, so it can help the designer finish the order. Bay Print cannot see Fern yet.

</details>

<details>
<summary>2. The designer uploads the proof and closes the tab without confirming.</summary>

**No.** Only <code>hasProof</code> changed. The proof is saved. Elm Print has finished its early role, and its queue is still empty. Fern disappears from the list.

</details>

<details>
<summary>3. The designer comes back and confirms the order. The proof is unchanged.</summary>

**Yes.** Confirmation moves Fern into production and queues work at Elm Print. The poster now appears because Elm Print has a job to do.

</details>

<details>
<summary>Try one change. What if Bay Print had been first instead?</summary>

**Elm Print would see Fern zero times.** Bay Print would see Fern before the upload and after confirmation. Changing the order of the shops changes which shop can help and which shop gets the first job.

</details>

## Check your predictions

![Fern at Elm Print before uploading the proof, after uploading it and after confirming the order. The poster is visible, absent, then visible again.](fern.svg)

In the [adapted conversation](03-two-paths.md#072-learner), the learner asks for the inputs back. The mentor puts three examples next to one condition. Which part of the condition does the program skip when the shop already has work?

Try [Guided Engineering](../../engineering-skills/guided-engineering/SKILL.md) on the [model](studio.mjs) or run `node studio.mjs` here with Node.js 20 or newer. To check the other posters and rush slots, run `node --test studio.test.mjs`. Both commands work offline with no extra packages.

| Designer action | Has proof | Poster phase | Work state at Elm Print | Visible at Elm Print |
| --- | --- | --- | --- | --- |
| Sends Fern with a proof missing | false | Setup | Idle | Yes |
| Uploads the proof | true | Setup | Idle | No |
| Confirms the order | true | Production | Queued | Yes |

## Read the dialogue

Each numbered entry corresponds to one visible message, question, answer or update. The setting, phrasing, controls, code and data were rewritten for publication. Repetition, the mentor's mistakes, the learner's objections and the change in direction are intentional. This is an adaptation, unsuitable for verbatim attribution. The original transcript remains private.

| Entries | Question to follow |
| --- | --- |
| [001–022](01-first-failure.md) | When does an assertion actually run? |
| [023–050](02-where-values-come-from.md) | Which system evaluates that expression? |
| [051–080](03-two-paths.md) | Why does a poster with a proof stay on the list? |
| [081–110](04-own-the-check.md) | What evidence can the learner produce independently? |
| [111–133](05-smaller-change.md) | How much work remains after a requirement changes? |
| [134–159](06-finish.md) | How do you help a tired learner finish without taking over? |

**For a short read**, begin with [the two paths](03-two-paths.md#072-learner) at entry 072. For an example of the learner correcting the mentor, jump to [entry 124](05-smaller-change.md#124-learner). The longer story lives outside the installable skills. Its fictional diagnostics illustrate the discussion. The executable model covers the final visibility, rush slot and confirmation rules only.
