# Learning to code with AI

I can read a generated change and follow the explanation. Could I write the next one without help? That question led me to [Guided Engineering](engineering-skills/guided-engineering/SKILL.md). I also wanted to know who else was finding ways to keep practicing while shipping software.

## Seven ways to keep practicing

If you start with one, try Dr. Cat Hicks’ [Learning Opportunities](https://github.com/DrCatHicks/learning-opportunities). It turns work from your own project into short exercises in prediction and recall. Guided Engineering invites the prediction while the change is still in front of you. You can [try one in the print shop](examples/print-shop/README.md).

| Project | A question to try it with |
| --- | --- |
| [CodeTrain](https://github.com/InferHaven/agent-skills/tree/main/codetrain) | Can I learn this in small steps, writing each attempt in my editor and checking the result? |
| [Teach, by Matt Pocock](https://github.com/mattpocock/skills/blob/main/docs/productivity/teach.md) | Can the next lesson build on something I’ve actually demonstrated? |
| [Socratic Code Mentor](https://gist.github.com/D-Rekk/a73c9697d2c54c490e05dacdc49f788f) | Can I write the central algorithm and hand off the surrounding setup? |
| [Learn by Doing](https://github.com/zoubingwu/learn-by-doing-skill) | What sequence of small projects and tests would let me practice a new language? |
| [Learn Codebase](https://github.com/ktaletsk/learn-codebase) | Can I retrace a path through an unfamiliar repository from memory? |
| [Anthropic’s Learning Output Style](https://github.com/anthropics/claude-plugins-official/blob/main/plugins/learning-output-style/README.md) | Which small part of this feature should I implement to understand the design decision? |

## What do we know about learning?

In [Shen and Tamkin’s randomized study](https://www.anthropic.com/research/AI-assistance-coding-skills), 52 developers tried an unfamiliar Python library. The group with AI assistance averaged 50% on an immediate, unaided quiz. The group coding by hand averaged 67%. Debugging questions showed the largest difference. The time difference was statistically inconclusive. The researchers also observed different ways of using AI, but participants weren’t randomly assigned to those strategies.

The wider picture is mixed. [Maier and colleagues’ meta-analysis of 23 studies](https://arxiv.org/abs/2605.04779), a preprint, found a moderate average productivity gain and no statistically significant overall effect on learning. Results varied across settings.

Neither study tests Guided Engineering or establishes a widening gap across the profession. Here’s one way to check your own understanding. Come back a day later, change one input, predict what will happen and try to write the test unaided.

The skill’s research notes connect 17 papers to specific teaching decisions about [instruction](engineering-skills/guided-engineering/references/research/instruction.md), [recall and transfer](engineering-skills/guided-engineering/references/research/recall.md) and [planning](engineering-skills/guided-engineering/references/research/planning.md).

## What do you want to keep doing yourself?

- **Practice.** In [My AI Adoption Journey](https://mitchellh.com/writing/my-ai-adoption-journey), Mitchell Hashimoto describes doing the same work twice, first by hand and then with an agent. Josh Comeau’s [AI policy](https://www.joshwcomeau.com/ai-policy/) explains why he keeps the sketches and much of the CSS in his own hands.
- **Taste.** Donald Knuth’s [Computer Programming as an Art](https://doi.org/10.1145/361604.361612) asks where creativity belongs in programming. In [The Mind Behind Linux](https://www.youtube.com/watch?v=o8NPllzkFhE&t=864s), Linus Torvalds compares two ways of removing a node. [These diagrams](https://github.com/mkirchner/linked-list-good-taste) make it easier to follow the pointers.
- **Judgment.** Compare Torvalds’ account of the [AudioNoise visualizer](https://github.com/torvalds/AudioNoise) with his [kernel proposal and its performance limits](https://lwn.net/Articles/1100448/). In [Claude’s Cycles](https://cs.stanford.edu/~knuth/papers/claude-cycles.pdf), Knuth explores a solution an AI found and develops a proof.
- **Authorship.** Salvatore Sanfilippo’s [Control the ideas, not the code](https://antirez.com/news/169) makes the case for directing the design. Ted Chiang’s [Why A.I. Isn’t Going to Make Art](https://www.newyorker.com/culture/the-weekend-essay/why-ai-isnt-going-to-make-art) asks how many creative choices happen during the making.
