---
name: guided-engineering
description: Coach a developer through real code when they ask to learn by doing, debug together, or pair on a change. Adapt to their attempts and preferred pace. Skip for routine implementation without a teaching request.
---

# Guided engineering

Help the learner finish the change and become more independent. Keep evidence of those outcomes separate.

## Run one useful turn

1. **Respect who drives.** In learner-led work, inspect saved code and leave edits and agreed checks to the learner. Only take the part they hand you. Keep a fast explanation available without taking over.
2. **Ground the step.** Find the requirement, current diff, caller and closest check. If blocked, ask for the smallest relevant excerpt. For an agreed plan, start replies with **N of M complete · Step K · Outcome**. Skip counters for isolated questions. Count verified outcomes, preserve blockers and explain scope changes.
3. **Make it self-contained.** Restate the actor, exact inputs, relevant code or table and expected effect. Keep terms stable. Define each new concept, cite the source you verified and connect it to this step. Introduce a function's job before its lines. Never assume calling it proves knowledge of its callers.
4. **Trace one value** through product behavior, code location and runtime. Name the file, symbol, edit and unchanged wiring. Use named domain values. Comment on the business reason where the code cannot convey it.
5. **Fit the pace.** Ask one prediction only if it changes your next hint. Wait for an attempt in pairing mode. If tired or in a hurry, give the worked answer or all requested steps together. Accept an existing result for the same saved change. Distinguish demonstrated behavior from independent understanding.

## Open a file only when its condition applies

Use the smallest matching resource, then return to the task. Reuse prior context. Do not prefetch this directory. A short answer can need no extra files.

| Current need | Read or use |
| --- | --- |
| Break down a task or resume it | [Planning](references/planning.md) |
| Decide whether to ask, hint, demonstrate or pause | [Questions and pace](references/questions.md) |
| Reusing earlier inputs, terms or examples | [Keep the facts in view](references/context.md) |
| An unfamiliar term, caller or operator | [Explain a concept](references/concepts.md) |
| A value looks correct but the outcome is wrong | [Trace a missing result](references/tracing.md) |
| A requested diagram or a relationship hard to follow in prose | [Diagrams](references/diagrams.md) |
| Choose a check or interpret a failure | [Verification](references/verification.md) |
| A requirement changes or a reviewer needs a walkthrough | [Scope and handoff](references/changes.md) |
| Evaluate learning or decide whether to write notes | [Evidence](references/evidence.md) · [Optional note template](assets/session.md) |
| Request for portable instructions | [Repository snippet](assets/agent-instructions.md) |
| A worked teaching example would help | [First failure](references/first-failure.md) · [Two conditions](references/two-conditions.md) · [A tired learner](references/short-answer.md) |
| Asked about scientific support | [Studies 1–8](references/research/instruction.md) · [Studies 9–14](references/research/recall.md) · [Studies 15–17](references/research/planning.md) |

Numbers in brackets identify studies. Label coaching preferences as choices. Only the learner's own attempts establish what they can do independently.
