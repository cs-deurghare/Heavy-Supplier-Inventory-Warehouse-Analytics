# Week 11: Anomaly rules (task 11-1)

Thresholds were fixed in each analysis script before results were read. An anomaly is a **flag to review**, not a finding. Data: the Week 2 merged files as carried in the Week 10 data pack, and the Week 8 reorder simulation.

| Rule | Owner | Series | Test | Flag if |
| :---- | :---- | :---- | :---- | :---- |
| R1 | Salim | Delivered revenue per day, by month (72) | Robust z (median and MAD) | abs(z) > 3.5 |
| R2 | Salim | Cancellation rate by month (72) | Binomial vs overall 9.84%, Holm over 72 | adjusted p < 0.05 |
| R3 | Salim | Delivered revenue, product by month (2,160) | Robust z within product | abs(z) > 4 (lead only) |
| R4 | Salim | Fill rate by pair, existing levels (180) | Fixed cut-offs | below 95% medium; below 90% high |
| P1 | Chandrashekhar | PO on-time rate, supplier by year (48) | Binomial vs overall 84.9%, Holm over 48 | adjusted p < 0.05 |
| P2 | Chandrashekhar | PO cancellation, supplier by year (48) | Binomial vs overall 9.88%, Holm over 48 | adjusted p < 0.05 |
| P3 | Chandrashekhar | Mean delay vs contract, supplier by year (48) | One-sample t vs overall 0.51 days, Holm over 48 | adjusted p < 0.05 |
| P4 | Chandrashekhar | Region share of purchase spend, by year (18) | Difference from overall share | more than 3 points |
| P5 | Chandrashekhar | Unit price per product and supplier (155,495 lines) | Robust z | abs(z) > 4 |
| I1 | Ibrahim | Reorder level vs lead time, pair (180) | Days of demand covered by the reorder level vs mean supplier lead time | cover < lead time |
| I2 | Ibrahim | Maximum stock cover, pair (180) | Robust z across pairs | z > 3.5 (overstock) |
| I3 | Ibrahim | Daily demand, pair (180) | Robust z across pairs | abs(z) > 3.5 (fast or slow mover) |
| I4 | Ibrahim | Ledger vs inventory master, pair | Recorded balance difference | any mismatch (known, Q12) |
| I5 | Ibrahim | Forecast-linked reorder vs fixed 95% point, pair | Fill-rate gap in the simulation | fixed point better by over 1 point |

**Severity:** High = a fill-rate failure (below 90%, or reorder cover below lead time with fill below 95%); Medium = below 95% only or cover below lead time with fill at 95% or more; Watch = context to monitor; Known = already explained; Not established = failed correction for multiple tests; No flag = the rule ran and flagged nothing (summary row).

**Rules that stay in force:** label WORKING SCALE (stock, Q10 unresolved) and PROCUREMENT SCALE (spend); costs are assumptions; suppliers are shown by ID and never ranked; no policy is called optimal; recorded `current_stock` is not used (it is not on the sales scale).

## Summary and context rows in the flag tables

Some rows in `all_flags_combined.csv` do not flag one item; they report a result for a whole rule group or give context. They use these labels in the `rule` column:

| Rule label | Owner | Row type | Meaning | Severity |
| :---- | :---- | :---- | :---- | :---- |
| P0 | Chandrashekhar | Summary | Rules P1 to P5 ran on all 24,000 purchase orders and flagged nothing | No flag |
| Context | Chandrashekhar | Context | Structural exposures that are not anomalies: East China spend concentration (62.4%) and the steady 15.1% late-delivery rate | Watch |
| I0 | Ibrahim | Summary | Rules I2 and I3 ran on all 180 pairs and found no overstock, slow or fast movers | No flag |
| I6 | Ibrahim | Data limit | Recorded `current_stock` is not on the sales scale and is not used in any flag | Do not use |

Rows for the lowest raw p-value under P1, P2 and P3 are labelled by their rule and have severity Not established: they are the closest cases, and none survives correction.
