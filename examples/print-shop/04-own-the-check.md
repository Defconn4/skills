# 4 · Owning the check

[Story and runnable example](README.md) · [Previous](03-two-paths.md) · [Next](05-smaller-change.md)

*Adapted dialogue in a fictional setting. The numbered exchanges preserve the order of the conversation. Some early ideas are corrected later.*

### 081 Mentor update

I'll add a progress counter and review each suggested block for context a future reader would need.

### 082 Mentor update

**4/8 complete.** The existing checks put the poster into production before asking which print shop sees it. They can't protect the new behavior.

### 083 Mentor update

**4/8 complete.** I tried a check without that setup. Removing the early path made the check fail. Restoring the path made it pass.

### 084 Mentor

**4/8 complete.** We've traced the workflow, exposed the proof flag, selected the right posters and protected the early path. The remaining steps are to prove early visibility, check exclusions, check individual actions and prepare a reviewer walkthrough.

For step 5, create Fern without a proof, with Elm Print first and Bay Print second. Ask both shops about the same poster. Elm Print should see Fern. Bay Print should not. Keep both work states idle so manual setup can't hide a defect.

### 085 Learner

That makes sense. It doubles as the reviewer walkthrough. I ran the individual check and it passed.

### 086 Mentor update

Your check names the actor, the action and the result. I'll compare the saved version with the walkthrough.

### 087 Mentor update

**5/8 complete.** I ran the same check again in another copy. The original version of the filter missed Fern.

### 088 Mentor update

**5/8 complete.** Each of the three proposed exclusions caught a different way of showing the poster too early.

### 089 Mentor

**5/8 complete.** For step 6, use Elm Print as the viewer every time. Change one input per case. Start with no shop selected, then retire an otherwise eligible poster, then give Bay Print active work on an otherwise eligible poster. Keep the missing proof fixed.

### 090 Learner

So the first case has no first print shop. The next has Elm Print first but has been retired. In the third, Bay Print has already begun work. None should appear for Elm Print. Can you give me both remaining steps now?

### 091 Mentor update

I'll check the saved exclusions and find out which actions a shop can take on an early poster.

### 092 Mentor update

**6/8 complete.** The checks establish absence from Elm Print's list in those three situations. They tell us very little about actions a person could attempt directly.

### 093 Mentor finding

**Finding** · An early poster cannot be moved to the press. It can still receive a message and a rush slot. I also found a gap between storing a proof and confirming an order.

### 094 Mentor update

Orders for both design formats begin production after confirmation. The scheduling clock begins then. I'll separate what the system does today from what the designer needs.

### 095 Mentor update

The page hides rush slots, but a direct request can still book one. I treated the early list as view-only and drafted an option that blocks both messages and rush slots. That assumption will need checking.

### 096 Mentor update

An experiment expecting messages to be rejected failed. The service saved the message. I'll try the proposed restriction in an isolated copy.

### 097 Mentor update

I also found an unrelated tool setting in the changes. I'll separate that from the permissions question.

### 098 Mentor update

In the trial copy, a batch containing one ineligible poster saved no rush slots. The message and rush-slot actions still worked once production started.

### 099 Mentor update

The checks for that proposal passed. I've documented the separate requests that can make a poster disappear and come back.

### 100 Mentor update

Your branch moved while I was working. A local dependency now stops test discovery. I'll keep that environment issue separate.

### 101 Mentor update

You added a case where Fern qualifies for help but the assertion expects it to be absent. That's a useful way to check whether the test can catch a broken rule.

### 102 Mentor update

Your deliberate counterexample failed in the expected place. The three actual exclusions passed. Two unrelated checks needed a separate investigation.

### 103 Mentor

**6/8 complete.** Step 7 is about what a shop may change. The current proposal blocks messages and rush slots while an order is incomplete. The screen alone can't establish what the service accepts. Check the product rule for each action before keeping that restriction.

Step 8 is about repeatable verification. Use one poster, inspect the same order as both shops, then check which changes survive a refresh. Keep the local tooling issue outside that change.

### 104 Learner

If I can run one command, please let me own that. I don't need you to run it a second time. Invite me to bring you a failure. Learning the team's tools is part of getting productive. Now explain the two steps and show me where the requirements came from.

### 105 Mentor update

I'll make one learner-run check the default whenever it covers the change. A new check needs to answer a different question.

### 106 Mentor update

**7/8 complete.** Your saved files match the trial version. I'll use the result we already have.

### 107 Mentor update

The guide now distinguishes the evidence you collected from the evidence I collected in a separate copy.

### 108 Mentor update

The walkthrough follows one poster through reading, messaging, reserving a rush slot and authorizing work. Each action has its own result.

### 109 Mentor update

The current version contains the view-only proposal. I'll label the assumption explicitly so a product correction doesn't get lost.

### 110 Mentor

**7/8 complete.** The shop-list requirement tells us who may see an unfinished poster. It never specified whether someone could send the designer a message. I introduced that restriction. The other concern is independently observable. Hiding a rush button left a write available through the service.

From the folder containing this fictional example, the compact [behavior check](studio.test.mjs) is `node --test studio.test.mjs`. It covers final visibility and rush eligibility in the model. It cannot prove that a real interface displays the right controls. Reuse a result from the same version. If a check fails, bring the command and the first relevant failure with private details removed.

---

[Story and runnable example](README.md) · [Previous](03-two-paths.md) · [Next](05-smaller-change.md)
