# Week 9: Phase 3 close (complete)

**Status:** Phase 3 (Weeks 7 to 9) closes this week. This folder holds all four work items: the Phase 3 close-out and Phase 4 KPI shortlist (W9-1), lead-time seasonality and region failure (W9-2), forecast-linked reorder (W9-3) and reorder cost scenarios (W9-4). Every work item re-runs from a fresh copy of the repository; `09_deep_dive_analysis.ipynb` runs them all and rebuilds `validation_report_week09.csv`.

## What is here

| Item | Question | Owner | Where | Checks |
| :--- | :--- | :--- | :--- | ---: |
| W9-1 | Which Phase 3 results go into the Phase 4 dashboards, and which must stay off? | Salim Bello Muhammad | `standalone_question_reports/w91_phase3_closeout/` | 29 |
| W9-2 | Does supplier lead time change by month, and what if one region fails? | Chandrashekhar Deurghare | `standalone_question_reports/w9_2_lead_time_seasonality/` | 5 |
| W9-3 | Does a forecast-based reorder trigger beat the Week 8 reorder point? | Salim Bello Muhammad | `standalone_question_reports/w93_forecast_reorder/` | 30 |
| W9-4 | How do the reorder policies compare under assumed holding and ordering costs? | Ibrahim Khalil Umar | `standalone_question_reports/w9_4_reorder_cost_scenarios/` | 30 |

Combined: `validation_report_week09.csv` (columns `Question, Check_ID, Check_Item, Expected, Actual, Status`) holds the four work items' checks plus the README output checks; every check passes. The section notebooks in `section_notebook/` (W9-2, W9-3, W9-4) are self-contained and re-run from the master.

Also in this folder:

| File | Contents |
| :--- | :--- |
| `09_deep_dive_analysis.ipynb` | Master: runs the four work items and the section notebooks, checks every README output opens, writes the combined validation |
| `phase3_summary.md` | What Weeks 7 to 9 found and which findings hold |
| `kpi_shortlist.md` | 17 KPIs with value, status, label and limit, plus the measures not to show |
| `analysis_questions_week09.md` | The four questions and answers, to merge into `week-03/analysis_questions_locked.md` |
| `data_dictionary_week09.csv` / `.md` | Field usability, with the W9-4 cost parameters recorded as assumed |
| `sprint_notes_week09.md`, `corrections_log_week09.md` | Scope, decisions, open items and corrections |
| `README_w9_2_chandrashekhar.md`, `README_w9_3_abdibasid.md`, `README_w9_4_ibrahim.md` | Per-owner file lists |
| `check_readme_outputs.py`, `readme_outputs_check.csv` | Opens every output a README names |
| `combine_validation_week09.py` | Builds `validation_report_week09.csv` from the per-question files |

## Answers

- **W9-1:** 17 KPIs recomputed and checked against the published figures; 11 report as they stand, six carry a label; seven things must not be shown as dashboard measures. The dashboards use 78 at-risk stock pairs, not 72.
- **W9-2:** supplier lead time does not change by month (Holm-adjusted p 0.19 to 1.00; best and worst month differ by 0.23 to 0.58 days). If East China (62.4% of spend) failed, each other region would carry 165.76% more spend; a scenario, not a forecast.
- **W9-3:** a reorder point re-computed daily from a forecast does not beat the fixed Week 8 point (99.29% fill for both); shorter forecast windows fill less at the same stock. Demand has no trend or seasonality to follow.
- **W9-4:** under assumed costs every demand-based policy costs about ₹110M to 112M a year against ₹129M for the existing levels; no single demand-based policy is supported, and the costs are assumptions.

## How to run

Open any notebook anywhere inside the repository checkout and run all cells. Each finds the corrected merged files (`week-02/reports/week_02/merged`) by searching its own folder and every parent folder, or set `CADETX_MERGED`; W9-1 and W9-3 also read the Week 6 and Week 8 output tables from the repository root (or `CADETX_REPO`). To re-run everything, open `09_deep_dive_analysis.ipynb` here and run all cells (about five minutes). Seed 42; 5,000 resamples; 500 lead-time paths in the reorder work.

## Labels

Stock and reorder figures carry: *WORKING SCALE - sales scale assumed (Q10 unresolved); results rest on this assumption.* Purchase-spend figures carry: *PROCUREMENT SCALE - purchase spend is about 14x sales revenue (Q10 unresolved); money figures are descriptive.* No reorder policy is called optimal: there are no holding, ordering or stock-out cost data.
