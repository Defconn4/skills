# Worked exchange · When the learner wants to stop

**Learner** · “I'm tired. Please show me what to do about the reminder. I want to type it tomorrow.”

**Given** · The fictional editor's requirement says “Show a reminder until Save succeeds.” Its `Editor.onUpload` currently only refreshes the file list. `Editor.onSave` waits for the save request. Both handlers run on a previously saved document. No overlapping uploads are allowed.

**Mentor** · “Leave the upload and save requests separate. The upload can finish while the document still needs saving. I left your files alone.”

```js
// In Editor.onUpload, after the upload succeeds
setReminderVisible(true)

// In Editor.onSave
await saveDocument()
setReminderVisible(false)
```

“Show the reminder as soon as the file is stored. [`await`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/await) waits for the save result. Here `saveDocument` rejects on failure, so the last line runs only after success. If the request returns an error value instead, check that value first. When you come back, start at `Editor.onUpload`. Check that canceling Save leaves the reminder visible.”

**Why this works** · There is one place to resume. The mentor names the error contract, gives the useful answer and respects who is typing. No quiz or extra homework.
