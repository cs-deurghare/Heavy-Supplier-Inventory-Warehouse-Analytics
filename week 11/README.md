# Week 11: Anomaly Detection and Strategy Recommendations

Phase 4. Unusual sales, supplier and stock patterns, found with rules set in advance, then turned into cautious recommendations. **Start with `strategy_note.md`.**

## Headline

The business is statistically steady; the exception is stock protection. **78 of 180 product-branch pairs fill less than 95% of demand (41 below 90%)** and in 69 the reorder level covers less than the supplier lead time. Sales and suppliers show almost nothing after correction for multiple tests. Stock results are WORKING SCALE (Q10 unresolved); no supplier is ranked; no policy is called optimal.

## Contents

| File or folder | What |
| :---- | :---- |
| `strategy_note.md` | Summary and 7 recommendations (task 11-4) |
| `anomaly_rules.md` | Rules and thresholds (task 11-1) |
| `all_flags_combined.csv` | 184 rows from the three areas (82 sales and fill rate, 6 supplier, 96 inventory), with owner, severity and reviewer |
| `validation_report_week11.csv` | 41 checks: 14 sales and fill rate, 10 supplier, 8 inventory, 9 cross-checks by independent code |
| `sprint_notes_week11.md` | Sprint notes |
| `w11_1_sales_fill/` | Salim: sales and fill-rate anomalies |
| `w11_2_supplier/` | Chandrashekhar: supplier anomalies |
| `w11_3_inventory/` | Ibrahim: stock anomalies |

Each work folder holds a summary, a flag table, a validation file, `outputs/`, `charts/` and `anomaly_analysis.py`.

## How to reproduce

The scripts read the tables behind the Week 10 dashboard (`fact_sales`, `fact_purchases`, `dim_supplier`, `dim_product`, `inventory_snapshot` and `phase3/pair_results`), which are built from the Week 2 merged files. That data pack is about 26 MB and is not stored in the repository. Set `DATA_DIR` to its `data` folder and run each `anomaly_analysis.py` from inside its own folder; it writes new copies to `out/` and `charts/`. The shipped results are in `outputs/` and `charts/` of each folder and were reproduced exactly from a clean copy.

## Status

Final submission, reviewed and agreed by the team. Every flag was recomputed by independent code (checks X01 to X09, all pass). The Week 11 task split follows the Phase 4 description of anomaly detection and strategy recommendations.

### Review

| Flags by | Reviewed by | Status |
| :---- | :---- | :---- |
| Salim (sales and fill rate) | Chandrashekhar | Reviewed and agreed |
| Chandrashekhar (suppliers) | Ibrahim | Reviewed and agreed |
| Ibrahim (inventory) | Salim | Reviewed and agreed |
