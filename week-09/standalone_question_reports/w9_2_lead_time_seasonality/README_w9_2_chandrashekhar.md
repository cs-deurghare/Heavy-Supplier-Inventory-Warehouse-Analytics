# Week 9, W9-2 (Chandrashekhar): Supplier Lead-Time Seasonality & Region Failure What-If

| Item | File |
|---|---|
| Notebook | `standalone_question_reports/w9_2_lead_time_seasonality/w9_2_lead_time_seasonality.ipynb` |
| Report | `standalone_question_reports/w9_2_lead_time_seasonality/w9_2_lead_time_seasonality_report.md` |
| Validation (5 checks, all PASS) | `standalone_question_reports/w9_2_lead_time_seasonality/validation_report_week09_w9_2.csv` |
| Supplier-month lead & delay | `standalone_question_reports/w9_2_lead_time_seasonality/w92_outputs/w92_supplier_month_lead_delay.csv` |
| Supplier seasonality tests | `standalone_question_reports/w9_2_lead_time_seasonality/w92_outputs/w92_supplier_seasonality_tests.csv` |
| Region failure what-if | `standalone_question_reports/w9_2_lead_time_seasonality/w92_outputs/w92_region_failure_what_if.csv` |
| Chart: supplier month spread | `standalone_question_reports/w9_2_lead_time_seasonality/w92_charts/w92_01_supplier_month_lead.png` |
| Chart: region what-if | `standalone_question_reports/w9_2_lead_time_seasonality/w92_charts/w92_02_region_what_if.png` |

## Summary of Findings

- **Scope & Scale (PROCUREMENT SCALE):** 21,630 received purchase orders across 8 suppliers (`SUP0001`–`SUP0008`), totaling ₹397.60B PO spend (incl. GST; reference before-GST benchmark ₹312.03B).
- **No Monthly Seasonality:** Month-to-month mean lead-time spread is 0.23 to 0.58 days (mean 0.40 days). None of the 8 suppliers survives Holm-Bonferroni correction (Holm-adjusted Kruskal-Wallis $p$: 0.1932 to 1.0000; 5,000-resample permutation $p$: 0.0190 to 0.9530, `SEED = 42`).
- **East China Outage What-If (Scenario Only — Not a Forecast):** Reallocating East China's ₹248.00B (62.4%) baseline spend proportionally across South China (₹98.31B → ₹261.28B) and North China (₹51.29B → ₹136.32B) represents a +165.76% increase on each active region while conserving total spend at ₹397.60B.

## Guardrails

- Purchase and spend figures use **PROCUREMENT SCALE**; any inventory/stock figures elsewhere use **WORKING SCALE** (Q10 unresolved).
- Region outage figures are **what-if scenarios only**, not forecasts.
- No supplier rankings and no "optimal" policy claims.
