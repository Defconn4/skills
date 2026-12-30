# Skills

I built [Guided Engineering](engineering-skills/guided-engineering/SKILL.md) because I could explain both halves of a condition and still get the result wrong. I wanted to keep writing code while I worked with an AI assistant.

Two questions guide the skill. **Did the change work?** And **could I make a similar change on my own tomorrow?** A passing test answers only the first.

## Try Guided Engineering

Start with [The poster that vanished](examples/print-shop/README.md). Predict what a print shop can see as a designer uploads a proof and confirms an order. Open each answer when you're ready. The story is fictional and runs right here on GitHub.

For a change in your own editor, try this after installing the skill.

```text
$guided-engineering I'll type. Help me trace one input through this change.
Ask me to predict the result, give me one hint, then wait for my attempt.
Leave the first test to me.
```

You decide when to hand over the keyboard. See [the learner push back on a bigger patch](examples/print-shop/05-smaller-change.md#124-learner) or [ask for a shorter explanation](examples/print-shop/06-finish.md#134-learner). For other approaches and the evidence behind the teaching choices, see [Learning to code with AI](SOURCES.md).

## Engineering skills

| Skill | When to use it |
| --- | --- |
| [`guided-engineering`](engineering-skills/guided-engineering/SKILL.md) | Learn during a real change. Trace a value, try an edit and check what you can do independently. |
| [`skill-template`](engineering-skills/skill-template/SKILL.md) | A **meta-skill for creating other engineering skills**. Turn a repeated workflow into instructions, supporting files and test cases. |
| [`resolve-merge-conflicts`](engineering-skills/resolve-merge-conflicts/SKILL.md) | Reconcile both sides of a Git merge. Start with “analysis only” to inspect intent without staging changes. |
| [`review-one-change`](engineering-skills/review-one-change/SKILL.md) | Check one branch, PR, MR, commit range or discussion against its requirements. Ask for “findings only” to skip local fixes. |
| [`review-open-mrs`](engineering-skills/review-open-mrs/SKILL.md) | Review a repository’s open merge or pull requests, including drafts. Get a private report and draft comments. |

## Administrative skills

I use [`gitlab-weekly-activity`](administrative-skills/gitlab-weekly-activity/SKILL.md) to prepare my QuickBooks time entries. It groups my commits, merge request reviews, approvals, comments and thread replies by day. It needs read-only GitLab access or an export. I supply the hours and submit the entries myself.

```text
$gitlab-weekly-activity Use my GitLab export for last week.
Give me a short description for each day, group replies by merge request
and flag any gaps in the export.
```

## Install one skill

Copy the entire folder for the skill you want from `engineering-skills/` or `administrative-skills/`. Keep its `SKILL.md`, references, scripts and assets together. Check for an existing copy before installing.

| Agent | Personal directory | Project directory | Example |
| --- | --- | --- | --- |
| [Codex](https://developers.openai.com/codex/skills/) | `~/.agents/skills/` | `.agents/skills/` | `$guided-engineering` |
| [Claude Code](https://code.claude.com/docs/en/skills) | `~/.claude/skills/` | `.claude/skills/` | `/guided-engineering` |

For example, the personal Codex entry file should end up at `~/.agents/skills/guided-engineering/SKILL.md`. You can also use the [short opt-in instructions](engineering-skills/guided-engineering/assets/agent-instructions.md) with a repository-aware assistant.

## Run the examples

From this repository’s root, use Node.js 20 or later to inspect three stages of the same order and run the [behavior tests](examples/print-shop/studio.test.mjs).

```sh
node examples/print-shop/studio.mjs
node --test examples/print-shop/studio.test.mjs
```

To try the meta-skill with Python 3.9 or later, start with [the sample brief](engineering-skills/skill-template/assets/brief.json). The generator creates a new skill under `trial/` and refuses to overwrite it.

```sh
python3 engineering-skills/skill-template/scripts/scaffold.py engineering-skills/skill-template/assets/brief.json --out ./trial
```

The [build guide](engineering-skills/skill-template/references/build.md) explains how to adapt the brief. [Evaluation prompts](evals/README.md) cover all six skills.
