# KPI framework (Week 10)

Each KPI is defined once. Values are those on the dashboard. Source files are in the repository.

| ID | KPI | Definition | Source | Value | Page | Refresh | Label |
|---|---|---|---|---|---|---|---|
| S1 | Net revenue | line_total before GST of Delivered orders | sales_orders_full | INR 22.96 B (6 years) | Executive | When new orders load | - |
| W9-3 | Fill rate, lead-time-aware | simulated share of demand met with lead-time-aware reorder points | Week 9 W9-3 outputs | 99.3% | Executive | On re-run of the simulation | Working scale |
| I3 | Fill rate and pairs below 95% | simulated share of demand met under existing reorder levels; pairs under 95% | Week 8 W8-3 back-test | 93.8%; 78 of 180 pairs | Executive, Inventory | On re-run of the simulation | Working scale |
| W9-4 | Annual cost (assumed) | holding 20% of stock value + Rs 10,000 per order + lost margin, lead-time-aware 95% policy | Week 9 W9-4 outputs | about INR 112 M (existing levels about INR 129 M) | Executive | On re-run, if assumptions change | Costs assumed, not data |
| P1 | PO on-time rate | received POs on or before the expected date | purchase_orders_full | 84.9% | Supplier | When new POs load | - |
| P2 | PO cancellation rate | cancelled POs / all POs | purchase_orders_full | 9.88% | Supplier | When new POs load | - |
| P3 | Lead time above contract | mean actual lead time minus contracted lead time, received POs | purchase_orders_full | 0.51 days | Supplier | When new POs load | - |
| P4 | Supplier spend concentration (HHI) | sum of squared supplier shares of received spend | purchase_orders_full | 0.125 | Supplier | When new POs load | Procurement scale |
| I1 | Stock turnover | annual cost of units sold / average stock value at cost | Week 6 stock outputs | 6.93 times a year | Inventory | Quarterly | Working scale |
| I2 | Median days of cover | median over 180 pairs of on-hand units / daily demand | Week 6 stock outputs | 52.6 days | Inventory | Quarterly | Working scale |
| W9-3s | Average stock value (existing levels) | average stock value at cost in the back-test | Week 9 W9-3 outputs | INR 397 M | Inventory | On re-run of the simulation | Working scale |

## Rules for using the KPIs
1. A KPI is shown with its label wherever it appears.
2. Suppliers are shown by ID with the measure, never as a league table.
3. No reorder policy is called optimal; fill rate is read against stock held.
4. Receivables KPIs (R1, R2) are not on the dashboard; if added, they carry the exposure-range label from `w91_kpi_shortlist.csv`.
