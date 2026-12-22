# Week 9, W9-3 (Abdibasid): Forecast-Linked Reorder Trigger Evaluation

| Item | File |
|---|---|
| Notebook | `standalone_question_reports/w9_3_forecast_reorder/w9_3_lead_time_seasonality.ipynb` |
| Report | `standalone_question_reports/w9_3_forecast_reorder/w93_forecast_reorder_report.md` |
| Validation (30 checks, all PASS) | `standalone_question_reports/w9_3_forecast_reorder/validation_report_week09_w93.csv` |
| Policy summary | `standalone_question_reports/w9_3_forecast_reorder/w93_outputs/w93_policy_summary.csv` |
| Paired vs fixed W8-3 | `standalone_question_reports/w9_3_forecast_reorder/w93_outputs/w93_paired_vs_fixed.csv` |
| Paired vs existing | `standalone_question_reports/w9_3_forecast_reorder/w93_outputs/w93_paired_vs_existing.csv` |
| Stock-matched comparison | `standalone_question_reports/w9_3_forecast_reorder/w93_outputs/w93_stock_matched.csv` |
| Forecast accuracy | `standalone_question_reports/w9_3_forecast_reorder/w93_outputs/w93_forecast_accuracy.csv` |
| Demand pattern tests | `standalone_question_reports/w9_3_forecast_reorder/w93_outputs/w93_demand_pattern_tests.csv` |
| Service-level check (90%, 95%, 99%) | `standalone_question_reports/w9_3_forecast_reorder/w93_outputs/w93_service_level_check.csv` |
| Pair results (180 rows) | `standalone_question_reports/w9_3_forecast_reorder/w93_outputs/w93_pair_results.csv` |
| Chart: fill vs stock & forecast error | `standalone_question_reports/w9_3_forecast_reorder/w93_charts/w93_01_fill_vs_stock_and_forecast_error.png` |
| Chart: same-stock comparison | `standalone_question_reports/w9_3_forecast_reorder/w93_charts/w93_02_same_stock_comparison.png` |

## Summary of Findings

- **No Gain Over Fixed W8-3 Point:** Across 500 common lead-time paths (`SEED = 42`, 2023–2025), `F-all` matches `S fixed (W8-3)` at 99.29% fill (+0.003 pts, ₹497.4M vs ₹498.8M).
- **Short Windows Hurt at Equal Stock:** Stock-matched fixed points outperform `F-90` by 0.26 pts and `F-30` by 0.36 pts; `F-30` uses 38.9% more stock than `A existing` (₹551.5M vs ₹397.1M).
- **No Demand Trend or Seasonality:** Across 180 pairs (71 complete months), 0 pairs survive Holm-Bonferroni correction for trend or 12-month seasonality.

## Guardrails

- Every stock and cost figure uses **WORKING SCALE - sales scale assumed (Q10 unresolved); results rest on this assumption**.
- No holding or ordering cost data; no policy is called optimal or best, and no suppliers are ranked.
