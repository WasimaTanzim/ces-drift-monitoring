# 3. The dashboard: what each part is for

The report argues a point in order. The dashboard lets a reader test it, one quarter at a time. We designed it around one question: **would this monitoring setup have warned a marketer in time, and if not, why?**

Open [`../dashboard/index.html`](../dashboard/index.html) alongside this note.

## Principles we held to

1. **Every number comes from the notebook.** `src/build_dashboard_data.py` only reshapes `notebook/outputs/tables`. The page computes three values: value per targeted household (48 × precision − 8), its 2019 average, and the alarm count. Their formulas are written in the page code.
2. **Colour has one meaning each.** These are the same colours as the notebook charts and the slides:
   - Teal: real results.
   - Amber: the label-free estimate.
   - Rose: problems only (alarms, losses, values below the business minimum).
   - Grey: the 2019 reference year.
   - Slate: secondary series.
3. **Assumptions stay visible.** The $40/−$8 figures are labelled as illustrative wherever money appears, and every dollar figure states its denominator.
4. **Show the weak spots too.** The Q3 2019 false alarm stays in, and so does the line saying no fix restored performance.

## Panel by panel

| Panel | Question it answers | Why it is drawn this way |
|---|---|---|
| **Headline** | What went wrong, in one sentence? | Every number in the sentence is filled from the data, so the words can't drift from the figures. |
| **Pick a quarter** | What did each monitor say in a given quarter? | Eight buttons, each with six dots (one per monitor), so the whole year's alarm pattern shows before any click. Picking a quarter highlights it in every chart and fills five numbers below. |
| **The estimate said fine. Reality said no.** | Did label-free estimation catch the drop? | Estimate (dashed amber) and real F1 (teal) on one axis with the 0.45 line. The rose band between them in 2020 *is* the silent failure. |
| **From $15 a household to a loss** | What did it cost? | Bars for the real value, with amber diamonds for what CBPE expected. Q1 2020 drops below zero while the diamond stays near $15. |
| **Which alarms went off, and when** | Which kind of monitor caught it? | A table rather than a chart, because the point is to compare rows. Monitors are grouped into "available right away" and "needs real outcomes", which is the split the project is about. Each cell shows the actual reading, not just on/off. |
| **It kept flagging. Fewer became high spenders.** | Why did precision collapse? | Flagged share against actual share per quarter. In Q1 2020 the model flagged 16.1% while only 3.8% were high spenders. |
| **Restaurants down, groceries up** | Did the inputs change? | Two spending lines, with the restaurant low and the grocery peak labelled. This is the covariate drift the input monitors were built to see. |
| **Same spending, different outcome** | Did the rule itself change? | A dumbbell per spending band, before against 2020. The $2–3k band fell from 39.8% to 20.5%. This is concept drift, the reason CBPE was fooled. |
| **What we tried in late 2020** | Can it be fixed? | A table, because readers compare exact values across options. Re-thresholding is highlighted as the recommendation, and values below the minimum are marked in rose. |
| **Definitions** | What do the terms mean? | Collapsed by default so it doesn't interrupt, but every term used on the page is defined there. |

## Options we considered and set aside

| Option | Why we didn't use it |
|---|---|
| A chart for the remediation options | The first version used one, and it was hard to read with four options and five metrics. A table is clearer. |
| One combined "health score" per quarter | It would hide which monitor fired, which is the main finding. |
| Showing value per household scored in the value chart | Spread over every household scored, the late-2020 values shrink to about $0.60, against $5.56–$8.94 per household targeted. Per household targeted is what a campaign manager pays for. Both appear, each labelled. |
| Re-laying out the page when the colours changed | Tried, and rejected: the redesign dropped the quarter inspector and the line chart. Only the look should change (see `02_how_we_worked.md`, round 8). |
| Dark mode | We chose a white page in every viewing mode so it matches the slides and prints cleanly. |

## Two versions of the same page

The dashboard first lived as an interactive page built with Claude. `dashboard/index.html` is the same page code. The only addition is `dash-runtime.js`, about 40 lines that stand in for the original host: it loads `data/bundle.js` and redraws the charts. That way the page runs from GitHub or a double-click, with no account and no server.
