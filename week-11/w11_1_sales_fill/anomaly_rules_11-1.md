# Task 11-1: Anomaly rules for sales and fill rate (Salim)

Thresholds were fixed in the analysis script before the results were read. Data: Week 2 merged sales (delivered revenue by order date, 2019 to 2024) and the Week 8 reorder simulation (`pair_results.csv`, 180 product-branch pairs).

| Rule | Series | Test | Flag if |
| :---- | :---- | :---- | :---- |
| R1 | Delivered net revenue per day, by month (72) | Robust z: (value - median) / (1.4826 x MAD) | abs(z) > 3.5 |
| R2 | Cancellation rate by month (72) | Two-sided binomial test against the overall rate 9.84%, Holm-adjusted across 72 months | adjusted p < 0.05 |
| R3 | Delivered revenue, product by month (2,160) | Robust z within each product | abs(z) > 4 |
| R4 | Fill rate under the existing reorder levels, by pair (180) | Fixed cut-offs | below 95% = medium; below 90% = high |

Revenue is divided by days in the month so short months are not flagged for being short. R2 uses Holm correction because 72 months are tested. R3 is a lead list, not a test: a product-month holds few orders, so z-scores overstate how rare a value is.

**Rules that stay in force:** an anomaly is a flag to review, not a finding. Fill-rate results carry the WORKING SCALE label (Q10 unresolved). No supplier is ranked and no policy is called optimal.

Reviewer column in `flag_table_salim.csv` is empty until a teammate has checked each flag.
