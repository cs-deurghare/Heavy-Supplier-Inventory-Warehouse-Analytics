# Sprint Notes — Week 11
**Scrum Master:** Salim Bello Muhammad (BI Analyst)
**Phase:** BI, Strategy & Final Delivery (Phase 4)

## Sprint goal
Find unusual patterns in sales, supplier and stock data, check each flag, and turn the confirmed ones into cautious recommendations.

## Tasks and who did them
| Task | Owner | Status |
|---|---|---|
| 11-1 Anomaly rules and thresholds | Salim Bello Muhammad | Done |
| Sales and fill-rate anomalies (flag table, summary) | Salim Bello Muhammad | Done |
| Supplier anomalies (flag table, summary) | Chandrashekhar Deurghare | Done |
| Stock anomalies and reorder-policy exceptions (flag table, summary) | Ibrahim Khalil Umar | Done |
| 11-4 Strategy note | All three | Done, agreed by the team |
| 11-5 Combined checks (41 checks incl. 9 cross-checks), README, sprint notes | Salim Bello Muhammad | Done |

The former Data Scientist's share is divided equally across the three of us.

## What we found / problems
- Sales and suppliers are steady: after correction for multiple tests only July 2020 revenue is flagged and no supplier or region is.
- 78 of 180 pairs fill below 95% (41 below 90%); in 69 pairs the reorder level covers less than the lead time.
- No overstock or slow movers. 14 ledger mismatches remain (known, Q12).
- Recorded `current_stock` cannot be used (not on the sales scale); stock results come from the simulation.
- The task list for Week 11 was assumed from the portal's Phase 4 description (anomaly detection, strategy recommendations); confirm against the Week 11 page.
- Flags were recomputed by independent code and each owner's flags were reviewed by a teammate; the team agreed the findings and recommendations.

## Decisions made
- Fix thresholds before reading results; use Holm correction for tests across many series.
- Report "not established" rather than a finding when a flag fails correction.
- Show suppliers by ID, rank none, call no policy optimal; label WORKING SCALE and PROCUREMENT SCALE.

## Deliverables in this folder
- `README.md`, `anomaly_rules.md`, `strategy_note.md`, `all_flags_combined.csv`, `validation_report_week11.csv`, `sprint_notes_week11.md`
- `w11_1_sales_fill/`, `w11_2_supplier/`, `w11_3_inventory/` (summary, flag table, outputs, chart, script)

## Next week's plan
- Week 12: final presentation and a complete, professional repository (README, Week 11 and 12 packages).
