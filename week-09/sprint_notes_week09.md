# Sprint notes: Week 9

## Scope
Phase 3 (Weeks 7 to 9), close. Work items proposed from the Phase 3 outline: close-out and KPI shortlist for Phase 4, lead-time seasonality with a region failure scenario, a forecast-linked reorder test and reorder cost scenarios.

## Work done in this package
| Item | Owner | Package | Checks |
|---|---|---|---|
| W9-1 Phase 3 close-out | Salim Bello Muhammad | `w91_phase3_closeout/` | 29 |
| W9-2 Lead-time seasonality | Chandrashekhar Deurghare | `w9_2_lead_time_seasonality/` | 5 |
| W9-3 Forecast-linked reorder | Salim Bello Muhammad | `w93_forecast_reorder/` | 30 |
| W9-4 Reorder cost scenarios | Ibrahim Khalil Umar | `w9_4_reorder_cost_scenarios/` | 30 |
| Master notebook | Everyone | `09_deep_dive_analysis.ipynb` | runs all four and the section notebooks |

Combined validation: `validation_report_week09.csv`, every check passing, re-run end to end from a fresh copy of the repository.

## Decisions and treatment
- **W9-1 uses 78 at-risk pairs.** The Week 8 out-of-sample figure replaces the 72 from the Week 6 and Week 7 simulation (constant lead times); the two are not comparable.
- **W9-2 is a null result, reported as one.** No monthly pattern in supplier lead time; SUP0008's raw p of 0.017 is shown with its Holm value (0.87). The region failure table is a scenario, not a forecast, and its money figures say "incl. GST" (₹397.60B; ₹312.03B before GST).
- **W9-3 answers "no" and says why.** A daily forecast does not beat the fixed point; the comparison is made at equal stock so more stock cannot pass for a better forecast.
- **W9-4 costs are assumptions.** The holding, ordering and lost-sale values are an illustrative grid with break-evens; no policy is called optimal.
- **One validation schema.** All per-question files carry `Check_ID, Check_Item, Expected, Actual, Status` and `combine_validation_week09.py` adds the `Question` column (it also accepts files that already have one).

## Open items
1. **Costs:** ask the business for holding cost, ordering cost and a service target before choosing a reorder policy.
2. **W8-2 review** by another team member is still outstanding.
3. **Q6** margin-concentration redo (W7-3 carries the correct table); **Q7** is closed by W9-2.
4. **Locked questions:** merge `analysis_questions_week09.md` into `analysis_questions_locked.md`.
5. **Week 4 notebook section 4.4:** change "8%" to "about 6% (10 of 180)".
