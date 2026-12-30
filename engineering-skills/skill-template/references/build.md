# Build from a finished brief

From the `skill-template` folder, with Python 3.9 or later, try the included example in a fresh directory.

```sh
python3 scripts/scaffold.py assets/brief.json --out ../../trial
```

From this repository, it creates `trial/index-meeting-decisions/SKILL.md` and the conditional file `references/conflicts.md`. Use a scratch path outside the installed skill when keeping the output. To create your own, copy the JSON to a work area, supply real instructions and choose a fresh output parent. Paths containing spaces should be quoted. The generator uses the standard library, creates the parent path if needed and a new child skill, and refuses an existing child.

| Field | Supply |
| --- | --- |
| `name` | 1–64 lowercase letters, digits or single internal hyphens. Match the intended folder. |
| `description` | One line. Say what the skill does, a natural trigger and the closest request to skip. |
| `title` | A specific human-facing outcome. |
| `purpose` | An observable result and who will use it. |
| `steps` | An ordered list of non-empty actions. State the evidence or boundary where a mistake is expensive. |
| `finish` | Final output, evidence and stop condition. |
| `references` | Optional array of `slug`, `when`, `title` and `body` objects. Use one file per independent decision. Omit or set to an empty array for one path. |

**Manual route** · Start with the text template. Substitute all fields, quote YAML safely, number the steps, and omit the conditional section when there are no references. If there are references, give each a direct relative link from `SKILL.md`. For an existing skill, update its actual files in place after inspecting their callers and user changes. Preserve existing platform-specific settings.

The generator creates Markdown and optional references. Add a reusable asset, script, host metadata or evaluation case only when it has a defined use. A successful build does not establish that the content is accurate or safe to publish.
