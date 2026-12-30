# From a long prompt to a small skill

## Find the decisions

Take one successful attempt and one place the user had to correct the assistant. For each, write down the signal, the decision it should change, the useful output and the evidence for it. An exact invocation such as “generate a release checklist from these commits” tells you more than an abstract description such as “improve productivity.”

| Evidence from real use | Place to put it | Reason |
| --- | --- | --- |
| Every run must preserve the input | `SKILL.md` body | A reader who stops here must still work safely. |
| Only a multi-file import needs encoding rules | `references/encoding.md` | Most requests can skip that procedure. |
| A file is copied into an output | `assets/` | Load only for the requested deliverable. |
| An exact transformation repeats or is easy to get wrong | `scripts/` | Prefer a small tested command to re-generating the logic. |
| A realistic prompt with an expected result | Evaluation cases | Keep answer keys outside normal execution. |
| A teaching example regularly changes the response | One short, linked example | Preserve the key ambiguity, inputs, answer and why it helps. |
| A biography, private conversation, obsolete patch or one-off workaround | Outside the skill | It risks disclosure or needless work on future tasks. |

## Give each file one job

For each proposed file, finish the sentence “Read this when …”. If the answer is “always,” keep the indispensable rule in the entry file. If two files answer the same question, give the material one home. If a reference is needed to find another reference, link the latter directly from the entry file. Subdirectories may organize topics without adding hops.

A useful routing line is “If the user asks to restore a deleted draft, read the recovery procedure.” “More information” gives no decision criterion. A file name and a natural-language condition are enough. A separate index that the agent must open on every request defeats the benefit.

## Refactor without losing behavior

1. Put original instructions in a private working copy. Identify any names, default tools and conventions people already depend on.
2. For each instruction, record a destination or reason for retirement. Preserve safety boundaries and user's control over writes in the entry file.
3. Read the entry file alone. Can the agent handle the ordinary request? Can it tell which reference to open for each unusual request?
4. Move detailed explanations and citations to the relevant resource. Give the routine case no reason to fetch them.
5. Test the same realistic prompts before and after. A shorter entry is useful only if the behavior still holds.

The folder conventions come from [Agent Skills](https://agentskills.io/specification). [Anthropic](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices) describes conditional detail and shallow references. [OpenAI](https://developers.openai.com/codex/skills/) documents discovery and invocation. Matt Pocock’s [TDD skill](https://github.com/mattpocock/skills/blob/main/skills/engineering/tdd/SKILL.md) demonstrates small, topic-specific examples. Use those sources as design references. Their particular workflows are independent of the skill you are building.
