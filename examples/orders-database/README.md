# Example: moving an orders database

The company, plan and documents are fictional. The review is real: nine Claude Sonnet agent sessions on 26 December 2026, using the files in this folder. Nothing in `run/round-1`, `run/round-2` or `run/referee.md` was edited.

Read [the plan](plan.md), then [the report](run/REPORT.md). [The shared file](run/SHARED.md) shows the discussion.

## What was hidden in the documents

Claude wrote six problems into the case before the run. The reviewers weren't told about them.

| Problem | Finding |
| --- | --- |
| Three reports of a six-minute restore repeat one test, which held no orders | F3 |
| The warehouse connected after the client inventory was written and still needs the column | F2 |
| Going back would lose new orders | F1 |
| The database engineer leaves two hours early | F4 |
| Saturday is the busiest day in the table | F6 |
| At the listed read speed, a full restore would miss the limit | F3, after the reviewers challenged the estimate |

The team found all six. It also raised three problems Claude hadn’t planned: no timing for the pause (F5), too narrow a rule for going back (F7) and other systems that might keep writing (F8).

This shows how a run works. One case built by the same author can't tell you how often the tool is right.

## What happened in round 2

- Three reviewers had separately worked out a 58-minute restore. All four then challenged it, because no document gives the size of the backup.
- All four added a problem nobody had raised in round 1: keeping the column would not save the warehouse feed if it still pointed at the old database.

## One change after the run started

Four findings quoted the goal document, which the first version of the script didn't accept as a source of quotes. The script was changed to allow it. The findings were not.
