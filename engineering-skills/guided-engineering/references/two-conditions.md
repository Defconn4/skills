# Worked exchange · Why does that row survive?

**Learner** · “The poster has a proof and the shop can already see it. Why doesn't this skip it?”

**Mentor** · “We're deciding whether Elm Print can see the Lake poster. Your example gives us `alreadyListed = true` and `hasProof = true`. The first line below decides whether to skip the poster.”

```js
if (!alreadyListed && hasProof) continue
posters.push(poster)
```

“The [logical NOT operator](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/Logical_NOT) reverses `true` to `false`. [Logical AND](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/Logical_AND) then stops on that false left side. [`continue`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/continue) would skip the rest of this loop iteration. Here it never runs.”

| Poster | Already listed at Elm Print | Has proof | Left side after reversal | Right side evaluated | Loop action |
| --- | --- | --- | --- | --- | --- |
| Lake | true | true | false | No | Add Lake |
| Lake, changing only the listing | false | true | true | Yes | Skip Lake |

“The rule protects a listing the shop already has. Your observation about the proof was correct. The reversal is what changes the result.”

**Why this works** · The mentor repeats the facts, distinguishes the stored value from an evaluated operand, and changes one input. Stop here if the learner requested an explanation. The snippet assumes the only remaining decision concerns the proof.
