# Analysis questions: Week 9

Questions asked this week, with the answer and where it lives. Merge into `week-03/analysis_questions_locked.md`.

| ID | Question | Answer | Where |
|---|---|---|---|
| W9-1 | Which Phase 3 results go into the Phase 4 dashboards, and which must stay off? | 17 KPIs recomputed and checked against the published figures: 11 report as they stand, six carry a label (stock, procurement spend, receivables). Seven items must not be shown as dashboard measures. The dashboards use 78 at-risk stock pairs, not 72. | `standalone_question_reports/w91_phase3_closeout/` |
| W9-2 | Does supplier lead time change by month, and what if one region fails? | No monthly seasonality (Holm-adjusted p 0.19 to 1.00 across 8 suppliers and 21,630 received purchase orders; best and worst month differ by 0.23 to 0.58 days). If East China (62.4% of spend) failed, each other region would carry 165.76% more spend; scenario only. | `standalone_question_reports/w9_2_lead_time_seasonality/` |
| W9-3 | Does a forecast-based reorder trigger beat the Week 8 reorder point? | No. A daily forecast from all earlier days fills 99.29%, the same as the fixed point; 90- and 30-day windows fill 0.26 and 0.36 points less at the same stock. Demand has no trend or seasonality to follow. Both fill about 5.4 points more than the existing levels (93.8%) for about 25% more stock. | `standalone_question_reports/w93_forecast_reorder/` |
| W9-4 | How do the reorder policies compare under assumed holding and ordering costs? | Under the illustrative base case every demand-based policy costs about ₹110M to 112M a year against ₹129M for the existing levels. The saving survives unless holding costs more than about 25% to 48% of stock value a year. No single demand-based policy is supported. Costs are assumptions. | `standalone_question_reports/w9_4_reorder_cost_scenarios/` |

Stock results carry: *WORKING SCALE - sales scale assumed (Q10 unresolved); results rest on this assumption.* Purchase-spend results carry: *PROCUREMENT SCALE - purchase spend is about 14x sales revenue (Q10 unresolved); money figures are descriptive.*
