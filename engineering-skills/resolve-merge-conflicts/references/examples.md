# Two worked decisions

## Rename on one side, new behavior on the other

A source branch adds a grayscale option to a drawing tool. The target moves rendering into a shared module. Both still call the old renderer in one preview path.

Trace the command and preview through each parent. Keep the shared module. Carry the grayscale option through both live paths, preserving the default color output. Check a colored preview and an explicit grayscale export. Inspect the old path for surviving consumers before accepting its deletion. A successful build alone cannot reveal a lost option.

## Independent additions to the same test file

Two changes create the same test filename. One checks sorting with equal labels. The other checks the empty list. No base file exists. Compare both added versions and the implementation each exercises.

Keep both behaviors and reconcile duplicated setup. Check that test discovery still selects the two distinct cases. If their expectations contradict, inspect the relevant product decision before choosing one. A clean merge of the text cannot settle incompatible requirements.
