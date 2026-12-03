# 2. How we worked: our thinking, AI execution

We used an AI assistant (Claude) in the last stage of this project. This note records the split plainly, because we think *how* the pieces came together is part of the work.

## Who did what

| Stage | Who | What |
|---|---|---|
| Problem, model, monitoring, report draft | The team | Chose the target and the business framing, built the notebook (sections 1–13), ran NannyML, wrote the report and slides. |
| Final review | Wasima, with Claude | Wasima took over the finished project and asked for a full consistency check across the report, slides and notebook. Claude checked every number against the notebook's outputs; Wasima decided what to change. |
| Dashboard | Wasima directing, Claude building | Wasima set the goals, judged each version and asked for every revision listed below. Claude wrote the code and proposed designs. |
| This repository | Wasima directing, Claude building | Wasima asked for a repo that walks a reader through the work and shows the reasoning. Claude drafted the files, and every claim in them is checked against the report and notebook. |

The modelling and monitoring results are the team's. The AI did not choose the target, the model, the thresholds or the business assumptions.

## The process, round by round

Each round started with a direction from us and ended with us judging the result. The AI's job was to execute, and to say plainly when something was wrong.

| # | Our direction | What the AI did | What we decided |
|---|---|---|---|
| 1 | "Check all the documents, the code and everything; make sure it's consistent and coherent." | Cross-checked every figure in the report and slides against the notebook's tables. | Approved the fixes, including the business-value label error (see below). |
| 2 | "Check the report for redundancies; no repetition or unnecessary info." | Proposed cuts and merges section by section. | Kept the cuts that didn't lose a fact. |
| 3 | "Let's build a dashboard. Let's get creative with it." | Built the first version: quarter picker, inspector, six panels. | Asked for a critique and update rather than accepting the first version. |
| 4 | "Critique and update." | Listed weaknesses (a remediation chart that couldn't be read, a mislabelled metric) and fixed them. | Asked "is there any more to update?", then "fix it", for the business-value label everywhere. |
| 5 | Asked for a scroll-story draft, then plain language: "make it simpler, in a story format." | Rewrote every caption in plain words. | Chose to also try a visual-analysis layout. |
| 6 | "Change the font to something less Claude-esque." | Swapped the default serif headings for a neutral sans-serif. | Approved. |
| 7 | "Is everything factually correct?" | Re-checked every sentence against the data. Found four overstatements (below). | Approved the corrections. |
| 8 | "Match the colours to the PPT." | Took the exact palette from the slide theme and the notebook's chart style. | Approved the colours, but **rejected the new layout**: "don't leave anything out, keep everything necessary, I just wanted the aesthetics to match." |
| 9 | "Remove BSMM 8740 from the top." | Done. | Approved. |
| 10 | "Check, critique and suggest." | Found three design bugs and two wording gaps (below), and listed five optional improvements. | Chose to keep the background white in every viewing mode rather than build a dark version. |
| 11 | "Show how my thoughts and your execution and ideas merged." | This repository. | Asked that it show the reasoning, not just the code, and say honestly how AI was used. |
| 12 | "Can we adapt the PowerPoint presentation in a storytelling perspective?" | Retold the deck from the campaign owner's seat ("The monitor said fine. The campaign lost money."), rewrote the speaker notes as a script, and found that slide 14's rows for options 3 and 4 did not match the notebook. | Approved; the slide 14 numbers were corrected to the notebook's final table. |
| 13 | Asked for a marketing point of view. | Proposed judging the campaign on break-even (1 hit in 6 offers) rather than F1 alone. | Adopted: the report, deck and script now say the campaign lost money only in Q1 2020 and stayed above break-even after, so the call is to shrink it, not stop it. |
| 14 | "Make the dashboard viewable by everyone." | Prepared the standalone page and the GitHub Pages steps. | Published the repository and turned on GitHub Pages. |
| 15 | "Put the dashboard on the PPT as a walkthrough, give us a script, and write up the whole process in the report." | Added three walkthrough slides with links, a timed script, and Appendix B in the report. Fixed a rounding difference ($0.56 vs $0.57 for option 3). | Reviewed the deck, script and appendix. |
| 16 | "Do marketing managers understand F1? Make this realistic, as if I had to work in the real world." | Reframed the video as the analytics team's post-incident review for the marketing lead; translated precision into hit rate (estimated 1 in 2 offers, real 1 in 8, break-even 1 in 6) and value into return per offer; added a "who sees what" slide; noted real-world limits (the chain's own sales data, incrementality). | Kept F1 for the modelling and monitoring parts, where it is graded; used business terms everywhere the campaign is discussed. |

Round 8 is the clearest example of the split. The AI's redesign changed the layout and dropped two panels. We said no: the original structure was deliberate, and only the look should change.

## Mistakes caught along the way

We think these matter more than the polished result, because each one is a place where a number could have misled a reader.

| What was wrong | How it was caught | Fix |
|---|---|---|
| Business value labelled "per household **scored**". NannyML's `per_prediction` divides by predicted positives, so it is per household **targeted**. | The consistency check in round 1 | Relabelled in the notebook (cells 22 and 36), the chart, the report and slide 9. The remediation table really is per household scored, and is now labelled that way. |
| The remediation table's dollar column uses a different denominator (every household scored) from the value chart (households targeted), so the two look inconsistent side by side. | Same check | Both are labelled with their denominator, and a note under the table explains why its values are smaller. |
| "The estimate barely moved in 2020." In fact it fell from 0.57 to 0.46, but stayed above 0.45. | Fact-check in round 7 | Reworded: it stayed above the target and never raised an alarm. |
| "In 2019 the estimate and the real score stayed close." In Q3 2019 they were 0.10 apart. | Round 7 | "Never more than about 0.1 apart." |
| "The input checks barely reacted in Q1 2020." PCA did cross its line (2.451 against 2.444), and one out-of-range value appeared. | Round 7 | Each signal is now named. |
| "Four fixes" counted the original model as a fix. | Round 7 | "The original model and three fixes." |
| In the F1 chart, the "est." and "real" labels swapped places in quarters where the real score was higher. | Critique in round 10 | Each label is now anchored to its own dot. |
| Every 2020 dot in the concept-drift chart was rose, although most bands barely changed (4.3% to 4.2%). | Round 10 | Rose only where the rate fell 10 points or more. |
| Amber meant "estimate" in one chart and "flagged" in another. | Round 10 | Flagged is now slate; amber always means the CBPE estimate. |

## What we would tell another team

- **Use the AI for execution and checking, not for judgement.** Every decision about what to claim stayed with us. When the AI over-reached, as in round 8, the fix was to say so.
- **Ask it to check its own work against the source.** Two of our rounds were nothing but "is this correct?", and they found real errors.
- **Keep the assumptions visible.** The $40/−$8 figures are illustrative, and the page and report both say so.
