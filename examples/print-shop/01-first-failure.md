# 1 · The first failure

[Story and runnable example](README.md) · [Next](02-where-values-come-from.md)

*Adapted dialogue in a fictional setting. The numbered exchanges preserve the order of the conversation. Some early ideas are corrected later.*

### 001 Learner

I can explain what the designer needs. The first print shop should see a poster while its proof is missing so someone can help. I've tried to connect that to the code and come away with an empty diff twice. Can you pair with me and explain each line? The print system is also being replaced. I want to get this moving.

### 002 Mentor update

I'll trace which posters reach the shop list and where the proof flag comes from. Then we'll pick the smallest visible change.

### 003 Mentor question

I found your two notes in the list builder. Which way of pairing feels useful?

1. Give me exact edits to type.
2. Make the change and explain the result.
3. Let me try one decision at a time, then check it with me.

### 004 Mentor update

Your notes point to two separate decisions. The search can lose a poster early. The list item can also give an incorrect answer about its proof.

### 005 Mentor update

There's another boundary to keep in view. A file can be stored before the designer confirms the order. I'll check what that means for visibility.

### 006 Learner answer

The third option seems likely to teach me the most. Use the approach with the strongest evidence you can find.

### 007 Mentor update

Let's try one small worked example followed by your own attempt. I'll adjust based on what you can already explain.

### 008 Mentor update

The existing display check builds a poster that has a proof. It never checks what the shop sees in the proof column.

### 009 Mentor

You drive in your editor. First, open the display check. Find the line that builds `card` and check whether `card.hasProof` equals `true`. That single assertion asks a product question. Does a stored proof reach the shop display?

Before you change the builder, predict the first failure. An assertion can fail because it received the wrong value. It can also fail before it compares anything.

### 010 Learner

I expect false because I gave the field a fixed default. I also noticed that in the storage check there is no `card` at all. Wouldn't that fail first?

Please keep a separate guide as we learn. I want actual research references, a way to use the guide on other projects and a way to improve it when I tell you something is confusing.

### 011 Mentor update

Good distinction. The storage check and the display check are neighbors. Only the second one builds the card.

### 012 Mentor update

Both stopped before the comparison. The first tried to read a name that didn't exist. The second called a method on an object that didn't have it.

### 013 Mentor update

Your saved edit moved the assertion into the display check. The storage check now finishes. The display check still stops in the builder.

### 014 Mentor question

For one attempt, remove the argument that tries to call `file.canPreview()`. Keep the default of false on the card. What result do you predict now, and why?

### 015 Mentor update

The reusable guide now includes a worked debugging example and links to the studies behind the teaching choices. I'm keeping the personal record separate.

### 016 Learner answer

I'd still expect the display check to fail. It's using the false value I supplied.

### 017 Mentor update

The debugger shows an important difference. This time there is a card, the existing method on that card returns true, and the field is false.

### 018 Mentor

This is your prediction, now observable. Here's the same case at three points.

| Expression | Result | What it tells us |
| --- | --- | --- |
| `card.canPreview()` | true | The card can recognize a usable proof. |
| `card.hasProof` | false | The displayed field is still using its default. |
| Displayed value | false | The incorrect value already existed before rendering. |

In the [getter](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Functions/get) for `hasProof`, return the result of the method the card already owns. That will calculate the answer for each poster. Replacing false with true would make the next poster with no proof look complete.

### 019 Learner

I returned `this.canPreview()` from the getter. That asks the card whether the right files are there.

### 020 Mentor update

That reuses the existing check. I'll verify it against the version you saved.

### 021 Mentor update

The focused checks pass. When I manually put a poster in a print shop's queue it appears. That leaves a different question open. What happens before anyone touches it?

### 022 Mentor

The field now answers correctly for a poster that reaches the list. Next, look at which posters reach the list in the first place. Find the first filter that looks at the work state at Elm Print. Trace a poster with a proof and another whose proof is still missing.

---

[Story and runnable example](README.md) · [Next](02-where-values-come-from.md)
