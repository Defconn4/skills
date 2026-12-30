# 3 · Two paths to the same list

[Story and runnable example](README.md) · [Previous](02-where-values-come-from.md) · [Next](04-own-the-check.md)

*Adapted dialogue in a fictional setting. The numbered exchanges preserve the order of the conversation. Some early ideas are corrected later.*

### 051 Learner

Every poster must still be active. Inside the alternatives, I'd put existing work at the shop and the early case for the first print shop.

### 052 Mentor update

Yes. I'll check your saved grouping and trace what it lets through.

### 053 Mentor

The three conditions can be written as `active && (alreadyListed || early)`. The active check protects both choices. Now give the object built inside the loop a name before adding it to the output. If all the arguments stay the same, what response would you expect?

### 054 Learner

I expect the same response. We are giving an existing value a name and adding the same value as before.

### 055 Mentor update

That's the expected result. Naming the value gives us a place to inspect it before adding it.

### 056 Mentor update

Both checks pass. I compared the arguments as well. The list builder receives the same inputs.

### 057 Mentor

Now you have a place to use the proof flag. The earlier filter passed posters for two reasons. Which posters will make it to the end if we skip every poster without an existing listing?

### 058 Learner

I think Fern is out. I can't tell for the others without knowing which shop they picked. Can you please put the earlier examples in the message every time you use them? I don't want to hunt through the conversation for the inputs.

### 059 Mentor update

I'll restate the posters, the viewing shop and the rule together.

### 060 Mentor update

I also changed the work state for Moon between examples without saying so. That made the question ambiguous. The original Moon is idle. In a separate variation, Moon has work at Elm Print.

### 061 Mentor update

Your saved check currently skips everything without an existing listing. I'll follow the original cases through that check.

### 062 Mentor

Elm Print is viewing the list. Here's what `if (!alreadyListed) continue` does before any further change.

| Poster | First print shop | Work state at Elm Print | Result |
| --- | --- | --- | --- |
| Fern | Elm Print | Idle | Skip |
| Lake | Bay Print | Proofing | Keep |
| Moon | Bay Print | Idle | Excluded earlier |
| Moon, changing only the work state | Bay Print | Queued | Keep |

That check would undo the new reason for selecting Fern. Your question about the inputs exposed my change to the example.

### 063 Learner

Why do we calculate `alreadyListed` again? Isn't that what the filter already checked?

### 064 Mentor update

I'll show the two decisions side by side. The first one passes a poster. The second needs to know why it passed.

### 065 Mentor update

You're right about the overlap. One expression is repeated. The search result doesn't tell us which of the two alternatives made it pass.

### 066 Mentor update

In the latest saved version, the early exit is gone. The new variable alone has no effect on the list.

### 067 Mentor

The first question is “Can this poster reach the loop?” The second is “Can we skip this poster when its proof exists?” Look at the same three active posters for Elm Print.

| Poster | First print shop | Poster phase | Work state at Elm Print | Has proof |
| --- | --- | --- | --- | --- |
| Fern | Elm Print | Setup | Idle | false |
| Lake | Bay Print | Production | Proofing | true |
| Rain | Elm Print | Setup | Idle | true |

The search admits all three. Only Lake is already listed. If the search can pass that fact along, reuse it. Otherwise recompute that part from the returned data. We still need to decide what to do about the proof.

### 068 Learner

I don't think any reach the end. Nobody has both Elm Print as the first print shop and work already underway there.

### 069 Mentor update

I'll check that interpretation against the actual operator. Let's leave the same three posters in place.

### 070 Mentor update

Requiring both facts would indeed reject every one of them. The saved filter uses the other operator.

### 071 Mentor

Elm Print is viewing these active posters. **Early** means Setup with Elm Print as the first print shop. **Already listed** means the work state at Elm Print is different from Idle.

| Poster | Already listed | Early | Both required | Either sufficient |
| --- | --- | --- | --- | --- |
| Fern | false | true | false | true |
| Lake | true | false | false | true |
| Rain | false | true | false | true |

The search uses [logical OR](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/Logical_OR), the last column. Only after selection does the loop run the proof check.

### 072 Learner

Lake already appears at Elm Print and has a proof. Why doesn't that mean we skip it? I need the original input table again, too. Please explain the result and give me the next step in the same reply. I've spent long enough getting here.

### 073 Mentor update

I'll put the exact inputs next to the condition and walk Lake through the reversal.

### 074 Mentor

Elm Print is viewing these active posters.

| Poster | First print shop | Poster phase | Work state at Elm Print | Has proof |
| --- | --- | --- | --- | --- |
| Fern | Elm Print | Setup | Idle | false |
| Lake | Bay Print | Production | Proofing | true |
| Rain | Elm Print | Setup | Idle | true |

```js
if (!alreadyListed && hasProof) continue
posters.push(poster)
```

Lake is already listed. That's `true`. The [exclamation point](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/Logical_NOT) reverses it to `false`. [Logical AND](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/Logical_AND) stops there. Lake has a proof, but this condition never needs to read it. The loop adds Lake.

Fern reaches the proof check with no proof, so we keep Fern. Rain reaches it with a proof, so we skip Rain.

**Next edit** · Protect the early path if another print shop has already started work. Keep the existing-listing exception. The final shape in [`showsAt`](studio.mjs) returns a Boolean for one poster. Returning false there has the same effect on the list as skipping that iteration.

### 075 Learner

I get it now. Can we add a one-line comment explaining why that block exists? I might read it next month and understand the syntax without remembering the product decision.

### 076 Mentor update

I'll look at the saved condition and keep the comment to one sentence.

### 077 Learner

Also, please use the names of the states. If you write a list of numbers I can't tell whether the rule agrees with the product. The comment should explain why the shop can see the poster early.

### 078 Mentor update

I'll use the existing state names and explain the reason for the early exception.

### 079 Mentor

The [state definitions](studio.mjs) give those values their meaning. The comment that belongs here is “Only the first print shop may help with missing proofs before work begins.” That tells the next reader what must survive a refactor.

### 080 Learner

Check future edits for business reasons that deserve a comment. Let's keep going. I'd also like to see how many steps I've finished out of the total. Eventually I need to be able to plan a task like this myself.

---

[Story and runnable example](README.md) · [Previous](02-where-values-come-from.md) · [Next](04-own-the-check.md)
