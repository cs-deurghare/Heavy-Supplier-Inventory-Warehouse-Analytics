# Week 11 strategy note: anomalies and recommendations (task 11-4)

**Authors:** Salim Bello Muhammad, Chandrashekhar Deurghare, Ibrahim Khalil Umar. **Status:** final. Reviewed and agreed by the team.

## Summary

We searched sales, supplier and stock data for unusual patterns using rules set in advance (`anomaly_rules.md`). **The business is statistically steady; the exception is stock protection.** Sales and suppliers show almost nothing that survives correction for multiple tests. Fill rate does: under the existing reorder levels **78 of 180 product-branch pairs fill less than 95% of demand (41 below 90%)**, and in **69 pairs the reorder level covers fewer days of demand than the supplier's lead time**. A lead-time-aware reorder point removes every shortfall in the simulation. Stock results are on the WORKING SCALE (Q10 unresolved).

| Area | Flags | What stands out |
| :---- | :---- | :---- |
| Sales and fill rate | 82 rows: 1 month, 3 product-month leads and 78 fill-rate pairs (41 high, 37 medium) | July 2020 revenue per day (₹13.15M against a ₹10.34M median); no month with abnormal cancellation after correction |
| Suppliers | 0 statistical flags (6 rows: 1 summary, 3 closest cases not established, 2 context) | No supplier, year or region differs after correction; East China holds 62.4% of spend (context, PROCUREMENT SCALE) |
| Stock | 96 rows: 69 reorder-level pairs, 14 known mismatches, 11 forecast exceptions, 1 summary and 1 data-limit row | Reorder levels too low; no overstock or slow movers |

Total: 82 + 6 + 96 = 184 rows in `all_flags_combined.csv`. Rule labels are explained in `anomaly_rules.md`.

## Recommendations

| # | Recommendation | Evidence | Confidence |
| :---- | :---- | :---- | :---- |
| 1 | Review reorder levels for the 78 pairs below 95%, the 41 below 90% first, and raise them to cover demand over lead time | Fill rate 93.8% overall; trigger policy 99.3% in simulation at about 25.6% more average stock value | Medium: simulation on the sales-scale assumption |
| 2 | Keep a fixed 95% reorder point; do not adopt a forecast-linked point | W9-3: no gain; 11 pairs do worse | Medium |
| 3 | Treat East China concentration (62.4% of spend) as a planning risk and ask the business about substitutes | Region share; scenario only (+165.8% for each other region) | Medium: no price or capacity data |
| 4 | Do not open supplier-specific follow-ups, and do not rank suppliers | 0 of 144 supplier-year tests flagged; W8-2 ranking not firm | High |
| 5 | Ask the business about July 2020 | One month of 72 beyond the cut-off; cause not in the data | Low: single month |
| 6 | Obtain holding cost, ordering cost and a service target before choosing a policy | Costs are assumed; Week 9 saving ₹129M to about ₹112M a year rests on them | High |
| 7 | Correct the 14 master balances to match the ledger | Q12 | High |

## What we do not claim

- No policy is optimal, and no supplier is ranked or called worse than another.
- A stock-level change is not proven in live operation; the evidence is a simulation on 2023 to 2025.
- Flags not established after correction (cancellation in June and July 2023, supplier-years, product-months) are not findings.
- Recorded `current_stock` is unusable (not on the sales scale), so no overstock claim is made.

## Review status

All flags were recomputed by independent code (`validation_report_week11.csv`, X01 to X09, all pass) and each owner's flags were read through by a teammate: Chandrashekhar reviewed Salim's, Ibrahim reviewed Chandrashekhar's and Salim reviewed Ibrahim's. The team agreed the flags and the recommendations.
