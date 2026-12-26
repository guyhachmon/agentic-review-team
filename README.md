# Agentic review team

**A team of AI agents checks your plan before you commit.** Give them the plan and the documents behind it, and they will show you what doesn't hold up.

![Four steps. You share a plan and its documents. Four AI agents check it separately. They compare notes in one shared file. You get the weak spots and what to do next.](assets/how-it-works.png)

[Website](https://guyhachmon.com/tools/agentic-review-team/) · [Example report](examples/orders-database/run/REPORT.md) · [Method and sources](references/METHOD.md) · [Related essay](https://guyhachmon.com/writing/dont-clone-your-coworkers/)

## Install

Claude Code:

```bash
git clone https://github.com/guyhachmon/agentic-review-team ~/.claude/skills/agentic-review-team
```

Codex:

```bash
git clone https://github.com/guyhachmon/agentic-review-team ~/.agents/skills/agentic-review-team
```

Other tools that read [Agent Skills](https://agentskills.io/specification) should work too. You can also download a ZIP from [Releases](https://github.com/guyhachmon/agentic-review-team/releases). You need Python 3.9 or later. There are no packages to install and no API key to add.

## Use

Start a new session and ask:

> Use agentic-review-team on plan.md. The decision is in goal.md and the documents behind it are in sources/.

You get `REPORT.md` for people and `report.json` for other agents. A run takes nine agent sessions, so save it for decisions that are hard to undo.

## The team

| Reviewer | Sees first | Asks |
| --- | --- | --- |
| Source check | Everything | Where did this fact come from, and is it still true? |
| Assumptions | The plan, not the sources | What are we being asked to take on trust? |
| Premortem | Everything | It failed. How? |
| Devil's advocate | The sources, not the plan | What is the best case against going ahead? |

They work separately, then challenge each other in one shared file. A referee rechecks the documents and gives each finding a verdict. The report also counts how many independent sources support it, so three reports of one test count once.

## Run the steps yourself

```bash
python3 scripts/review.py start  RUN --goal goal.md --draft plan.md --sources sources/
python3 scripts/review.py open   RUN    # after round 1
python3 scripts/review.py merge  RUN    # after round 2
python3 scripts/review.py report RUN    # after the referee
```

Run the tests with `python3 -m unittest discover -s tests`.

## Limits

It checks that every quote exists, not that every conclusion is right. It hasn't been benchmarked against a single careful reviewer. The final call is yours. [More on limits](references/METHOD.md#what-it-cant-do)

## Licence

Published by [Guy Hachmon](https://guyhachmon.com/about/). Code and instructions: MIT. The fictional example documents: CC BY 4.0. To cite it, use [CITATION.cff](CITATION.cff).
