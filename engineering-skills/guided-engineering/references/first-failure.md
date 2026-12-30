# Worked exchange · Find the earliest failure

**Learner** · “The preview flag defaults to false. Does that explain both failures?”

**Inputs** · These fictional JavaScript fragments come from separate scopes. Read them as two independent checks. In the storage check, `preview` was never declared. In the display check, `file` has a width and a height. The helper `canPreview` belongs to the resulting view.

```js
// Storage check
assert.equal(preview.visible, true)

// Display check
const file = { width: 80, height: 60 }
const preview = makePreview(file, file.canPreview())
assert.equal(preview.visible, true)
```

**Mentor** · “Your explanation predicts what a comparison could see. First check whether either comparison runs.”

| Independent check | First expression that fails | What follows |
| --- | --- | --- |
| Storage | `preview.visible` reads an [undeclared variable](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Errors/Not_defined) | The comparison never runs. Put the visibility assertion with the preview. |
| Display | `file.canPreview()` calls an [absent method](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Errors/Not_a_function) | The call fails while evaluating arguments, before `makePreview` runs. |

“Remove the extra argument and keep the default for one run. Now we can check your prediction. On the same preview, compare the width and height, `preview.canPreview()`, and `preview.visible`. If the helper gives true and the field stays false, use the existing helper when computing the field. Check an empty image too. Forcing the default to true would hide the original bug.”

**Teaching decision** · The learner correctly anticipated a later failure. Preserve that insight and separate it from the earliest failure. For a real session, show the verified diagnostics and the actual constructor contract.
