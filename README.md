# When the model keeps running but stops working

**BSMM 8740 · Data Analytic Methods and Algorithms · Odette School of Business, University of Windsor**
Anushka Pradeep, Xinyun Gu, Wasima Tanzim, Yifan Chen · Instructor: Dr. Ali El-Sharif · December 2026

We built a model that picks households likely to spend more than $2,000 eating out next quarter, so a restaurant marketer can send them offers. We then monitored it with NannyML through 2020 to see whether a monitoring system would notice when the pandemic broke it.

It did not notice in time, at least not without real outcomes. This repository shows why, and how we got there.

**Start here:** open the live dashboard at **https://wasimatanzim.github.io/ces-drift-monitoring/dashboard/** (no sign-in needed), then read the walkthrough below. Offline, double-click `dashboard/index.html`. Each step points to the notebook section and the dashboard panel that back it up.

---

## The walkthrough (10 minutes)

### 1. The question
The assignment asks whether a model trained before COVID-19 still works during lockdowns, and whether a monitoring system can tell. We picked a target where the answer matters in money: households that will spend more than $2,000 on food away from home in the next quarter. A false positive is a wasted $8 offer, and a true positive is worth $40.

*Notebook §1–2 · Report: Introduction, Data*

### 2. The model
We compared logistic regression, random forest and LightGBM on 2017–2018, choosing each threshold by out-of-fold F1. Random forest won narrowly (2019 F1 0.573, against 0.551 and 0.541). Spending on food away from home this quarter is by far its most important input. That matters later: the model's main rule is "families who eat out a lot keep eating out a lot."

*Notebook §3 · `outputs/tables/03_model_comparison.csv`, `05_permutation_importance.csv`*

### 3. The monitoring setup
- **Reference:** 2019, which the model never trained on.
- **Analysis:** 2020, treated as live use.
- **Chunks:** quarterly.
- **Business minimums:** F1 0.45 and precision 0.40, the point where the campaign stops paying for itself.

We ran every monitor the assignment covers: CBPE (label-free performance estimation), realized performance, business value, multivariate drift (PCA reconstruction and a domain classifier), univariate drift, output monitoring, data quality, and summary statistics.

*Notebook §4–9*

### 4. What happened
In Q1 2020, CBPE estimated F1 at **0.57**. The real F1 was **0.21**. The campaign went from making **$15.70** per household targeted in 2019 to losing **$1.79**. Real F1 stayed below 0.45 for all of 2020, but the estimate never raised an alarm.

*Dashboard: headline, "The estimate said fine. Reality said no.", "From $15 a household to a loss"*

### 5. Why the label-free monitors missed it
CBPE assumes the link between inputs and outcome stays the same. In 2020 it didn't:
- Households spending $2,000–3,000 this quarter used to become high spenders next quarter 39.8% of the time. In 2020 that fell to 20.5%.
- The share of high spenders fell from 10.0% to 3.8%.

This is concept drift and label shift, not just input drift. The input-drift checks gave only weak signals in Q1 2020: PCA just crossed its line and there was one out-of-range value. Only the checks that use real outcomes caught every 2020 quarter.

*Notebook §8, §10 · Dashboard: "Which alarms went off", "Same spending, different outcome"*

### 6. What we tried, and what we recommend
On Q3–Q4 2020, we compared the original model with three fixes: re-thresholding, retraining, and retraining with 2020 weighted 3x. None reached F1 0.45, because behaviour was still changing.

Our recommendation:
- Re-tune the threshold now and spend less on the campaign.
- Retrain once behaviour settles, adding context such as lockdown status.
- Keep checks on real outcomes in place, because no label-free check could have caught this.

*Notebook §11–12 · Dashboard: "What we tried in late 2020"*

---

## How we built this

The modelling, monitoring and analysis are the team's work, in the notebook and the report. The dashboard and the final consistency pass were built together with an AI assistant (Claude). One of us set the direction and judged each version, and Claude wrote most of the code.

We documented that process instead of hiding it, because the decisions are where the understanding shows:

- [`docs/01_problem_and_approach.md`](docs/01_problem_and_approach.md): how we framed the problem and why we made each modelling and monitoring choice.
- [`docs/02_how_we_worked.md`](docs/02_how_we_worked.md): who decided what, what the AI executed, and the mistakes we caught along the way.
- [`docs/03_dashboard_design.md`](docs/03_dashboard_design.md): every dashboard panel, the question it answers, and the design choices behind it, including the ones we rejected.

## What's in the repository

```
notebook/
  CES_Drift_Monitoring_Code.ipynb   the full analysis, sections 1–13
  ces.csv                           pre-processed CES data (course-provided)
  outputs/charts/                   the 15 charts in the report
  outputs/tables/                   the 25 result tables everything else is built from
src/
  build_dashboard_data.py           reshapes outputs/tables into the dashboard's data (no new numbers)
dashboard/
  index.html                        the interactive dashboard; works offline
  dash-runtime.js                   small loader so the page runs outside the original host
  data/                             data built by the script above
docs/                               the reasoning, process and design notes
deliverables/
  Algorithms_Report.pdf             the report (Appendix B covers the dashboard)
  Presentation.pptx / .pdf          the slides, with the talking points in the speaker notes
  Video_Script.pdf                  the script on its own, by presenter and slide
```

## Run it yourself

```bash
python3.9 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt            # Mac: brew install libomp first
cd notebook && jupyter notebook CES_Drift_Monitoring_Code.ipynb   # Run All; writes outputs/
cd .. && python src/build_dashboard_data.py notebook/outputs/tables dashboard/data
open dashboard/index.html
```

NannyML 0.13.1 needs Python 3.9–3.11. It does not install on Python 3.12 or newer.

## Contributions

| Team member | Contribution |
|---|---|
| Anushka Pradeep | *to be filled in by the team* |
| Xinyun Gu | *to be filled in by the team* |
| Wasima Tanzim | Final review and consistency pass of the report, slides and notebook; directed and reviewed the dashboard and this repository (see `docs/02_how_we_worked.md`); *add earlier work* |
| Yifan Chen | *to be filled in by the team* |

## Sources

- U.S. Bureau of Labor Statistics. *Consumer Expenditure Surveys* (pre-processed course extract, 2017–2020).
- NannyML. *NannyML documentation*, version 0.13.1.
- DataCamp. *Monitoring Machine Learning in Python*.
- Full APA references are in the report.
