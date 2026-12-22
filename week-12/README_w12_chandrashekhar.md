# Week 12 (Chandrashekhar): Suppliers Section & Repository Handover

| Item | File |
| --- | --- |
| Presentation (PPTX) | `week-12_Chandrashekhar_Suppliers_Section.pptx` |
| Presentation (PDF) | `week-12_Chandrashekhar_Suppliers_Section.pdf` |
| Week 9 Owner README | `../week-09/README_w9_2_chandrashekhar.md` |
| Week 9 Report | `../week-09/standalone_question_reports/w9_2_lead_time_seasonality/w9_2_lead_time_seasonality_report.md` |
| Validation Report (W9-2) | `../week-09/standalone_question_reports/w9_2_lead_time_seasonality/validation_report_week09_w9_2.csv` |

## Summary of Contributions

- **W9-2 Lead-Time Seasonality & Region What-If (Deck):** Summarized 21,630 received purchase orders across 8 suppliers (`SUP0001`–`SUP0008`, ₹397.60B PO spend incl. GST). No monthly seasonality detected (0.23–0.58 days spread; Holm-adjusted $p$: 0.19–1.00). Modelled East China outage what-if (+165.76% load shift to South & North China; scenario only, not a forecast).
- **Task 12-2 Repository Hygiene:** Added missing Week 9 owner READMEs (`README_w9_2_chandrashekhar.md`, `README_w9_3_abdibasid.md`, `README_w9_4_ibrahim.md`) in `week-09/` and aligned Week 10 dashboard references to `Executive_Supplier_Inventory_Dashboard.pbix`.

## Guardrails

- Spend figures use **PROCUREMENT SCALE** (incl. GST; before-GST benchmark ₹312.03B); stock figures elsewhere use **WORKING SCALE** (Q10 unresolved).
- Region outage figures are **scenario only — not a forecast**.
- No supplier rankings and no "optimal" policy claims.
