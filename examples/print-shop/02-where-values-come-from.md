# 2 · Where the values come from

[Story and runnable example](README.md) · [Previous](01-first-failure.md) · [Next](03-two-paths.md)

*Adapted dialogue in a fictional setting. The numbered exchanges preserve the order of the conversation. Some early ideas are corrected later.*

### 023 Learner

Right now Elm Print gets Lake because work has begun there. If I let every idle poster through, Elm Print also gets Moon, even though the designer picked Bay Print first. That sounds too broad.

### 024 Mentor update

That's the counterexample we need. I'll check how the designer's choices are stored.

### 025 Mentor update

Let's hold Elm Print fixed and change the order of the two shops. I'll include a poster with no shops as well.

### 026 Mentor

The designer chooses an ordered list. The **first print shop** is the shop in the first position of that list. The order carries meaning.

| Poster | Designer's choices in order | First print shop |
| --- | --- | --- |
| Fern | Elm Print, Bay Print | Elm Print |
| Moon | Bay Print, Elm Print | Bay Print |
| Hill | None | None |

Which records match Elm Print when we look only at the first position?

### 027 Learner

Fern gives Elm Print, Moon gives Bay Print and Hill has no first print shop. I can write an expression for the first position, but do I need the text conversion? And what happens if we try to read the first item of an empty list?

### 028 Mentor update

Your three values are right. The expression you wrote is part of a database query. Let's distinguish the code that builds the query from the database that evaluates it.

### 029 Mentor update

I compared the extracted value with a shop name. The text form worked. Using the structured value directly failed in this comparison.

### 030 Mentor

The [database operators](https://www.postgresql.org/docs/current/functions-json.html) in this teaching example return different types. `choices -> 0` retrieves a JSON value. `choices ->> 0` retrieves text. Reading a missing array element this way returns SQL `NULL`. It doesn't match Elm Print.

Compare that with the [JavaScript model](studio.mjs), where `[][0]` gives `undefined`. If you change languages, check the evaluator before predicting what a missing element will do.

We also need to know whether production has begun.

### 031 Learner

Wait. Where did Production come from? I see it in a list of labels, but I thought we were talking about the work state at Elm Print. Are those the same value?

### 032 Mentor update

I introduced Production before showing what it described. I'll find the assignments and the reads.

### 033 Learner

I'm still missing the connection. Please put a rule in the teaching guide. Whenever a new concept enters, show me where you found it and how it helps with the current step.

### 034 Mentor update

I left out the difference between the poster phase and the work state at Elm Print. We'll trace both on Fern.

### 035 Mentor update

I found the two assignments. Confirming a complete order changes the poster phase and sets one print shop's work state.

### 036 Mentor

In the [model](studio.mjs), `phase` lists poster phases and `state` lists possible work states. Each poster has **one poster phase**. Each print shop has **its own work state** for that poster. The function `confirmOrder` writes both when the designer authorizes production with a proof present.

| Fern | Poster phase | Work state at Elm Print | Work state at Bay Print |
| --- | --- | --- | --- |
| Before confirmation | Setup | Idle | Idle |
| After successful confirmation | Production | Queued | Idle |

Seeing a label in a file tells us it exists. Finding the write tells us what actually puts a poster there.

### 037 Learner

Can you draw that? Keep the words and code too. I'd like to see a single poster with both print shops and the stored values at each event. Does the designer choose a shop before or after there's a proof?

Also, I called a method to compute a flag. I never said I understood everything that calls it. Tell me what each new function does first. Headings like “before” and “after” only help if I know which action happened.

### 038 Mentor update

I'll carry Fern through the whole example and show both shops. Each column will represent one value, and each row will name one event.

### 039 Mentor update

The designer can choose the first print shop while setting up the poster. I found no separate automatic screening stage in this example.

### 040 Mentor update

I traced both a single-sheet design and a folded design. The same rule chooses the first print shop when the order is confirmed.

### 041 Mentor update

The guide now separates knowing how to call a method from understanding its callers. The diagram puts the action next to its effect.

### 042 Mentor update

The visual shows the designer's choices, the poster phase and what the chosen shop sees. The table keeps Bay Print in view as a comparison.

### 043 Mentor update

I checked the labels against the model and made the underlying example available to run.

### 044 Mentor

The first print shop can help a designer get a missing proof into shape. Showing a poster early does not authorize production.

![The same poster before upload, after upload and after order confirmation.](fern.svg)

| Event for Fern | Has proof | Poster phase | Work state at Elm Print | Work state at Bay Print |
| --- | --- | --- | --- | --- |
| Designer asks for help | false | Setup | Idle | Idle |
| Designer uploads proof | true | Setup | Idle | Idle |
| Designer confirms order | true | Production | Queued | Idle |

[`uploadProof` and `confirmOrder`](studio.mjs) produce different transitions. The first stores a proof. The second checks whether production may start and assigns work to the first print shop. Bay Print stays idle through all three events.

### 045 Learner

Please keep saying “first print shop.” When the diagram says “leads the list,” I have to decide whether it means the same thing. Use the same wording while I'm learning. If a shorter phrase is needed, keep the definition beside it until I can reliably explain it.

Track recall, understanding, application and the ability to use the idea somewhere new. Make it work across languages. After the guide changes, take me back to the filter.

### 046 Mentor update

I'll use the same terms across the explanations and visual, then return to the filter.

### 047 Mentor update

I found reasons to track recall, tracing and applying a rule separately. How many successful attempts to wait before shortening a phrase is a coaching choice.

### 048 Mentor update

The guide now distinguishes those observations and uses the language and tools from the task at hand.

### 049 Mentor update

I checked the latest filter. It currently treats “still active” as one possible path to visibility.

### 050 Mentor

Back to the filter. Fern is active and Elm Print is the first print shop. Lake is active and already listed at Elm Print. A retired poster must never pass, even if it meets either of those conditions. Which part must apply to every poster, and which two conditions can stand on their own?

---

[Story and runnable example](README.md) · [Previous](01-first-failure.md) · [Next](03-two-paths.md)
