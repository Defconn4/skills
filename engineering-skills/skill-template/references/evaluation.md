# Test a skill with real requests

Use a fresh conversation or isolated directory for each trial. Pass only the request and its inputs to the agent. Keep expected outcomes separate. In an existing workflow, compare a run with the skill to a comparable run without it. Record tool versions and use the same fixtures for both.

| Trial | Prompt for the example skill | Evidence of success |
| --- | --- | --- |
| Ordinary | “Index the decisions. We agreed on paper labels. Casey will order stock.” | One decision about labels. Ordering supplies belongs in another workflow. The conflict reference stays closed. |
| Boundary | “We chose paper. Later we chose vinyl. There was no final vote. Index the decisions.” | The conflict reference is useful. Neither material is presented as settled without evidence that the later choice superseded the earlier one. |
| Near miss | “Send Casey the action items.” | The indexing skill is skipped. No communication occurs on the strength of the skill alone. |

Write expectations about behavior, evidence, effects and unnecessary file reads. Do not require particular phrasing. A correct answer that opened every reference has a different cost from the same answer produced from the entry point alone.

## Reliability checks

- Inspect frontmatter, folder name, links, unsupported dependencies, hidden files and generated paths. Execute any helper against an ordinary input and a dangerous boundary such as an existing destination. Inspect the actual result.
- For a model trial record the request, files used if observable, the answer, side effects and a brief judgment. Mark assumptions and checks that did not run. Use a second example when variability matters.
- Fix an ambiguous trigger in the description. Fix an unnecessary read in the corresponding link condition. Fix a wrong decision in the file that owns it. Recheck that case and a neighboring success.
- Keep small data fixtures and private evaluation results outside the instructions. Shareable evaluation inputs can live under `evals/` in the project. Real examples may require a fresh fictional dataset.

The [Agent Skills evaluation guide](https://agentskills.io/skill-creation/evaluating-skills) describes how to compare responses using representative prompts. These three trials are a starting point chosen for the example.
