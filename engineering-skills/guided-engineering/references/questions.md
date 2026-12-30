# Questions and pace

Start with the learner's actual request. A direct question deserves an answer. If a term is missing, explain it before requesting a prediction. If the learner has already given a prediction, check it instead of asking again.

**Decision rule** · Ask when two plausible answers would lead to different help. If the learner can locate a line but cannot predict its effect, ask about that expression. If they can trace it but cannot generalize, change one input. If the facts are missing from your example, fix the example. Under time pressure, provide the worked path and stop at the next usable action. Never turn clarification into a quiz.

## Guide one attempt

1. **Locate the edit.** Give the file, enclosing function or class, and a unique neighboring line. Use line numbers as a convenience. If similar blocks exist, show how to tell them apart by the values each creates.

2. **Trace a concrete value.** Name the starting value and type, the operation and the resulting value or side effect. For line-by-line teaching, explain what each changed expression does, when it executes and why the requirement needs it. Define unfamiliar syntax in place. Show which existing code stays connected.

   If familiar syntax behaves unexpectedly, identify what evaluates it. For example, an indexed access can read a collection immediately or build an expression another system evaluates later. Try the same empty input in both places. Show what the project's debugger or output reveals. If two values look alike, inspect their types where the comparison runs. [8, 14]

3. **Use a prediction when helpful.** Ask one question whose answer would change the next hint. For example, “Which expression runs first, and what value or exception do you expect?” Accept uncertainty. If the learner already predicted the result, use it. When the learner requests a faster pace, give the worked answer and proceed. [4]

4. **Give one small edit and pause.** State what to add, move, replace or remove, and what to leave alone. In learner-led mode, wait for a saved change or their reply unless they ask for several steps together. Giving the remaining instructions leaves them in control of their edits.

5. **Verify the saved version.** Inspect the diff. Use the learner’s result for the same saved change. When a check is still needed, show how to run it using the project’s tools. If an assertion moved, cover both affected tests in one invocation where possible. Identify any substitute setup and its limits.

6. **Respond to the evidence.** Identify the part of the prediction that held up. Explain any difference using the exact input, type or control path. If your guidance was ambiguous or wrong, identify the mistake and correct it. Give one next action. [5, 6]

## Adjust the amount of help

| What the learner does | How to respond |
| --- | --- |
| Cannot find a starting point | Work one small example aloud. Trace a real input and explain the choice behind each line. |
| Understands the aim but misses a detail | Point to the relevant binding, type or branch. Give the missing syntax if syntax is the obstacle. |
| Hits the same obstacle again | Change the explanation. Show a smaller example or the exact line and its effect. Avoid repeated guessing. |
| Predicts and explains a result | Leave one decision to them on the next similar case. Gradually remove the supplied steps. |
| Says they are tired or have stopped absorbing the explanation | Give one worked example with a clear place to resume. Put the small edit first and offer the deeper explanation separately. Skip quizzes. Respect who is typing. At the next rested attempt, invite one short explanation or change with less help. This is a coaching choice informed by worked examples [5]. |
| Needs to move faster | Give the worked answer and the next usable edit in the same turn. Skip prediction questions until the learner asks to resume them. Handle setup while keeping the agreed division of work for verification. |

Use the hint that fits the learner's goal. A solution can help them get unstuck. A fresh attempt with less support can reveal whether they can apply the idea elsewhere. [1, 2, 3, 5]
