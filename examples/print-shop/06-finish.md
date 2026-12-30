# 6 · A decision after a long day

[Story and runnable example](README.md) · [Previous](05-smaller-change.md)

*Adapted dialogue in a fictional setting. The numbered exchanges preserve the order of the conversation. Some early ideas are corrected later.*

### 134 Learner

I've sent the changes for review. I'm tired enough that I'm tempted to hand every follow-up straight to an assistant. I don't think another long explanation will stick.

There's a new request. The product lead thought that uploading the last proof should start production and keep the poster visible. How big is that change? I don't know where to start.

### 135 Mentor update

I'll trace what the upload stores and what actually starts production. I'll keep the answer short.

### 136 Mentor question

Given where we are, how much of the typing do you want me to do?

1. Make the smallest edit and explain it.
2. Give me a worked change for my editor and leave my files alone.

### 137 Mentor update

I found the gap. Uploading saves the proof. Confirming the order is what checks whether work may begin. In the interval, the poster may have lost both reasons for appearing.

### 138 Learner answer

Give me the worked version for my editor. Please don't touch the files.

### 139 Mentor update

I'll leave them as they are and try the idea in a separate example.

### 140 Mentor update

A last file isn't always the last requirement. Some orders also need a size chosen. An upload cannot read unsaved choices in the designer's browser.

### 141 Mentor update

I reproduced the gap in both example formats when all other requirements were met. The proof was stored and the poster phase was still Setup.

### 142 Mentor update

In an experimental version, I made completion of the proof start production immediately. The shop kept seeing the order.

### 143 Mentor update

I checked what would happen if the designer confirmed again later, and what an unfinished size selection would do.

### 144 Mentor update

The experimental version fits in the shared upload handler. A few existing stand-ins for stored orders would need to support the readiness check.

### 145 Mentor update

The worked proposal is separate from the implementation. The diagram compares the two possible decisions.

### 146 Mentor

**7/8 complete.** If the upload is meant to authorize production, the key change would be to check readiness before and after storing it. The transition from missing to ready would call the existing production function once.

Leave your editor as it is for now. This is a proposed behavior. The question that determines the change is whether adding a file gives the shop permission to start work. You can stop here today.

### 147 Learner

I followed up. Designers should deliberately confirm an order. The problem is that they see “Proof saved” and assume they're done. The editor never explains the remaining step. It may be better to revisit the message after the new editor is ready. Could this just be a follow-up for the interface?

### 148 Mentor update

That changes the decision. Keep confirmation explicit. I'll check what the editor actually displays after an upload.

### 149 Mentor update

I'll check for an earlier reminder request and correct the earlier worked proposal so nobody treats it as pending work.

### 150 Mentor question

I found work on the shop list, but nothing about the designer's reminder. Should I record a follow-up about confirming after an upload or keep a draft here?

### 151 Learner answer

Record the follow-up. Leave scheduling and ownership open.

### 152 Mentor update

In an isolated form check, uploading a proof saved the file without confirming the order. Neither leaving the page nor closing the browser produced a warning.

### 153 Mentor update

I recorded the reminder separately with scheduling and ownership left open. I'll mark the earlier example as superseded.

### 154 Mentor

**7/8 complete.** Keep confirmation explicit. The reminder should survive the refresh of the proof list and disappear after a successful confirmation. Canceling or failing confirmation should leave it in place.

Fern can still disappear from Elm Print's list after upload. [The diagram](fern.svg) shows why. The reminder addresses the designer's next action. Continuous visibility would require a separate decision.

### 155 Learner

We can close out the learning work. I'd like to keep the materials privately, take them out of the working project, and use the conversation as an example for other developers. Please rewrite identifying details throughout. I'd like a small teaching skill that pulls in the right guidance only when needed, plus a reusable way to create other skills like it.

### 156 Mentor update

**8/8 complete.** I'll separate the original material from the public example and verify the archive before clearing the working copies.

### 157 Mentor question

Does closing the walkthrough also mean changing the shared review status while the proposed changes are still awaiting review?

### 158 Mentor update

I found the teaching materials and the question-and-answer exchanges. The pattern for loading extra guidance only as needed is called progressive disclosure.

### 159 Learner answer

Keep the shared review open. Only the walkthrough is complete.

---

[Story and runnable example](README.md) · [Previous](05-smaller-change.md)
