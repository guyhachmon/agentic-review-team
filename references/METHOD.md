# Method

The agentic review team combines established review practices. The software makes them hard to skip.

## Where each step comes from

| Step | Established practice | Source |
| --- | --- | --- |
| Write findings alone before sharing | Nominal group technique: people write ideas silently, then share them | [CDC evaluation brief 7](https://www.cdc.gov/healthyyouth/evaluation/pdf/brief7.pdf) |
| Communicate through one shared file | Blackboard systems: specialists work through a common data structure | [Hearsay-II retrospective, IJCAI 1977](https://ijcai.org/proceedings/1977/191) |
| Source check | Quality of Information Check | [CIA, *A Tradecraft Primer*, 2009](https://www.cia.gov/resources/csi/static/955180a45afe3f5013772c313b16face/Tradecraft-Primer-apr09.pdf) |
| Assumptions | Key Assumptions Check | Same primer |
| Devil's advocate | Devil's Advocacy | Same primer |
| Premortem | Assume the plan failed, then explain why | [Gary Klein, *Harvard Business Review*, 2007](https://hbr.org/2007/09/performing-a-project-premortem) |
| Count sources, not documents | Multiple reports of one study are linked and treated as one study | [Cochrane Handbook, section 5.2.1](https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-05) |

## What recent work on AI agents adds

- **Refer, don't repeat.** In tests of agent teams, agents that had never seen a piece of evidence restated it in 71% of their messages. A rule to state each item once and refer to it afterwards cut that to about 10%. [Copies or Sources?, 2026](https://arxiv.org/abs/2610.06192)
- **Agreement can hide shared mistakes.** Language models reviewing papers made scoring errors that were two to four times more correlated than people's. The authors advise leaving decisions with people. [Second Opinions or Echoes?, 2026](https://arxiv.org/abs/2612.05742)
- **Different views help more than more voices.** In a forecasting benchmark, agents given different evidence did better than agents given the same evidence. [Diverse Evidence, Better Forecasts, 2026](https://arxiv.org/abs/2607.01661)

The arXiv papers are preprints. None of them tested this tool.

## What the software enforces

- Each reviewer receives a folder holding only the documents its part allows.
- The shared file can't be written until all four reviews are in.
- Sealed reviews and input documents can't change without stopping the run.
- Every quote must appear in the document it names.
- A reply that supports or challenges a finding must bring a quote.
- The referee must place every finding, including those it rejects.

## What it can't do

- **It checks that words exist, not that they mean what a reviewer says.** The referee does that, and can be wrong.
- **It can't prove a reviewer stayed in its folder.** The agents are told to. If you need a guarantee, run each one in its own sandbox.
- **Source counts depend on the copies the source-check reviewer finds.** A copy nobody spots is counted as a separate source.
- **Agents built on the same model share blind spots.** Using different models for different reviewers may help. It won't make them independent.
- **It hasn't been compared with a single careful reviewer.** One worked example shows how it runs. It doesn't measure how often it is right.
