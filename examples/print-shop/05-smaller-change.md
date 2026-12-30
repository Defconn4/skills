# 5 · A smaller change

[Story and runnable example](README.md) · [Previous](04-own-the-check.md) · [Next](06-finish.md)

*Adapted dialogue in a fictional setting. The numbered exchanges preserve the order of the conversation. Some early ideas are corrected later.*

### 111 Learner

The test discovery issue is local. The product lead clarified something important. A print shop can message the designer before work starts. Reserving a rush slot is allowed only during Proofing or Press check. Queued and Paused don't qualify. Can we adjust the reviewer walkthrough?

### 112 Mentor update

**6/8 complete.** I'm reopening just step 7 because its expected result changed. Step 8 still covers handoff. The total stays the same.

### 113 Mentor question

How do you want to handle this correction?

1. Show me the change and let me apply it.
2. Make the changes here.

### 114 Mentor update

The page checks the work state for the print shop making the request. That's useful evidence for the two states the product lead named.

### 115 Learner answer

I've already applied the change.

### 116 Mentor update

I see the message change. At the moment the assertion still expects a rejection and an empty message history.

### 117 Mentor update

I checked that a reviewer can start with a fictional order whose first print shop is Elm Print and whose proof is missing.

### 118 Mentor update

The walkthrough now asks the reviewer to find the same poster, send a message, reopen it and confirm that the message persisted.

### 119 Mentor update

I drafted a follow-up change for the service and an expanded check in a separate workspace.

### 120 Mentor update

The guide now asks the mentor to say which part of a proposal came from an assumption.

### 121 Mentor update

Your saved assertion now expects success and one message. I'll preserve that update.

### 122 Mentor update

I revised the proposed change to keep your assertion. It still includes additional coverage for the restriction on rush slots.

### 123 Mentor

**6/8 complete.** The product decision is clear now. A message helps the designer finish a poster. A rush slot allocates a scarce resource. The service should decide those actions separately. I've prepared the reviewer notes and an optional wider patch.

### 124 Learner

I've already made the smallest change needed for messages. Why would I take the rest of this patch? AI assistants keep growing the tests and the scope. Put optional cleanup somewhere else. Explain the remaining rush-slot issue briefly, then make that change yourself this time.

### 125 Mentor update

I'll compare your saved work with the two product rules and leave the working message path alone.

### 126 Mentor update

Your existing change covers messages. I added too much to the proposed patch. The issue left is that Queued and Paused posters can still receive a rush slot through the service.

### 127 Mentor update

I traced the rush-slot operation. Its old check only recognized an unfinished order in Setup. It missed several ineligible work states after production began.

### 128 Mentor update

**7/8 complete.** The isolated example accepted a rush slot in Queued before the change. With the new rule the same request is rejected, while Proofing still works.

### 129 Mentor update

The review notes distinguish checks that live in the project from the temporary demonstration.

### 130 Mentor

**7/8 complete.** Your message change stands. I narrowed the change to the decision about reserving a rush slot. The corresponding function in the [fictional model](studio.mjs) looks up the work state for the shop making the request and allows Proofing or Press check. No additional message changes are needed.

### 131 Learner

When you say “the restriction,” which restriction do you mean? How is an unfinished order related to a rush slot?

### 132 Mentor update

I'll follow one request all the way to the old decision, then show what changes if we vary the work state.

### 133 Mentor

The restriction belonged to **reserving a rush slot**. The old code tried to answer that question by asking whether the poster was unfinished in Setup. Once the poster entered Production, that check stopped protecting it.

Keep the poster phase at Production. Change only the work state at Elm Print.

| Work state at Elm Print | Old decision | Required decision |
| --- | --- | --- |
| Queued | Allow | Reject |
| Proofing | Allow | Allow |
| Press check | Allow | Allow |
| Paused | Allow | Reject |

[`mayReserveRushSlot`](studio.mjs) asks the narrower question directly. A different shop being in Proofing cannot qualify Elm Print. I should have named the operation before describing the eligibility check.

---

[Story and runnable example](README.md) · [Previous](04-own-the-check.md) · [Next](06-finish.md)
