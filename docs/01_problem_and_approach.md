# 1. The problem and why we approached it this way

This note explains the reasoning behind the notebook. The reasons are the ones given in the report; every number comes from `notebook/outputs/tables/`.

## Framing the problem

The assignment asks a general question: does a model trained before COVID-19 still work during lockdowns? To answer it, we needed a target where:

1. **The pandemic plausibly changes behaviour.** Spending on eating out is the most direct case, since restaurants closed.
2. **Getting it wrong costs money,** so "performance" means something to a business and isn't just a score.
3. **The true outcome arrives late.** That is exactly when label-free monitoring (CBPE) is supposed to help, so it is the fair place to test it.

Our target is whether a household spends **more than $2,000 on food away from home in the next quarter**. Looking one quarter ahead was deliberate: it makes the model useful for planning a campaign, and it means real outcomes arrive a quarter late, the "delayed ground truth" case from the assignment.

A consequence of that design: Q1 2020 households are labelled by their Q2 2020 spending, the first lockdown quarter. **The outcome shifted one quarter before the inputs did.** That one fact explains most of what the monitors did and didn't catch.

## Choices, and why

| Choice | What we did | Why |
|---|---|---|
| Time-based splits | Train on 2017–2018, reference on 2019, analysis on 2020 | A random split would leak future behaviour into training. Following NannyML's approach, 2019 is labelled data the model has not seen, which NannyML uses to calibrate its estimators and drift thresholds. |
| Model comparison | Logistic regression, random forest, LightGBM, each with 5-fold out-of-fold predictions | One linear model and two tree ensembles. Random forest won narrowly (2019 F1 0.573 against 0.551 and 0.541); Table 3 of the report shows the margin. |
| Threshold | Chosen per model by out-of-fold F1, not 0.5 | Only about 10% of households are positive. At 0.5 the model would flag almost no one. |
| Business value matrix | +$40 per correct flag, −$8 per wasted one | These are illustrative figures, stated as such. They turn precision into money: value per targeted household = 48 × precision − 8, so the campaign breaks even at 16.7% precision. |
| Business minimums | F1 ≥ 0.45, precision ≥ 0.40 | With only four quarterly reference chunks, NannyML's default three-standard-deviation thresholds are statistically weak, so we set constant thresholds the business can defend. Q3 2019 still triggered one false precision alarm, which we report rather than hide. |
| Chunking | Quarterly (period = Q) | Quarters match the campaign planning cycle and the one-quarter-ahead label. Monthly, size-based (250 rows) and eight-chunk options were tested in §6.2; monthly chunks hold only about 19 high spenders each and were too noisy. |
| Value normalization | `per_prediction`, read as **per household targeted** | NannyML divides by the predicted-positive count. We first mislabelled this as "per household scored" and fixed it everywhere (see `02_how_we_worked.md`). |
| Month left out of drift checks | `Month` excluded from the drift feature list | Each quarterly chunk has three months while the reference year has twelve, so Month would always look like it drifted and create false alerts. |
| Concept drift check | Next-quarter high-spender rate by current spending band, before vs 2020 | NannyML's drift calculators look at inputs. To test whether the *rule* changed, we compared the outcome rate for the same spending band before and after. |

## What we expected, and what we found

**The natural assumption** is that input-drift monitors light up in Q1 2020 and CBPE tracks the drop.

**What happened.** Neither did, clearly. CBPE stayed above 0.45 all year, because it judges performance from the model's own confidence. It can't know that a household spending $2,500 is now half as likely to become a big spender.

So the project's main takeaway is about monitoring design, not about the model:

> Label-free estimates are an early-warning layer, not a replacement for checking real outcomes. When the relationship between inputs and outcome changes, only realized performance against business thresholds will catch it.

## Where to look

| Question | Notebook | Table / chart |
|---|---|---|
| How much did the label change? | §1.1 | `01_target_label_distribution.csv`, `01_target_label_drift.png` |
| Which model, and why? | §3 | `03_model_comparison.csv` |
| What did CBPE say versus reality? | §5–6.1 | `07_estimated_vs_realized.csv`, `04_estimated_vs_realized_f1.png` |
| What did it cost? | §7 | `10_business_value.csv`, `07_business_value.png` |
| Did the inputs drift? | §8 | `11_`, `12_`, `13_`, `14_` tables |
| Did the rule change? | §10 | `24_concept_drift.csv`, `15_concept_drift.png` |
| What could we do about it? | §11 | `25_issue_resolution.csv` |
| How would this run every quarter? | §12 | the `monitoring_workflow()` function |
