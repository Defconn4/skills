---
name: skill-template
description: Turn a repeatable workflow, long instruction file, or teaching example into a reusable Agent Skill. Use for designing, splitting, scaffolding or evaluating skills with on-demand references. Skip when the user wants the underlying task performed once.
---

# Create a skill another agent can actually use

This meta-skill creates other engineering skills from repeatable workflows. Deliver a working directory. Keep each decision close to the situation that requires it.

1. **Establish the job.** Extract a realistic request, the desired result, one nearby request to skip, who may act and how to tell when to stop. Reuse existing examples. Ask only about a missing decision that changes the deliverable. If source material is private, use [the publication check](references/publication.md) before building examples.
2. **Choose the smallest structure.** For one path, write a single `SKILL.md`. For multiple paths or a long existing prompt, use [the routing guide](references/routing.md). Preserve names and working behavior when updating. Separate team preferences from universal constraints.
3. **Write the skill.** Match the directory name to the frontmatter name. Say when to invoke it, what to deliver and which adjacent work to skip. Put shared operating rules in the body. For each conditional resource, include a direct relative link and the condition for opening it. Keep complete conversations outside the skill.
4. **Build from a brief if useful.** For a repeatable start, adapt the [working example](assets/brief.json), then run [the generator](scripts/scaffold.py) with the [entry template](assets/skill.md.tmpl). [Build instructions](references/build.md) explain the inputs and manual alternative. Write the content before generating. Never overwrite an existing directory.
5. **Try the result.** Use [the evaluation guide](references/evaluation.md) for a normal request, a boundary and a request that should skip the skill. Check links and observable behavior. Correct the narrowest rule responsible for a miss. Report what ran, what remains untested and where the files live.

Deliver the editable directory and a short example invocation. Install, publish or share it only within the scope the user gave you. Avoid putting source transcripts, personal records or testing answers in the active instructions.
