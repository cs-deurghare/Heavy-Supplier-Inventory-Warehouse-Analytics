# Week 10 - BI Dashboards & KPI Framework

**Phase 4 (Weeks 10 to 12): BI, Strategy & Final Delivery.** Week 10 turns the tested Phase 3 findings into a three-page Power BI dashboard and a KPI framework.

## Contents
| Item | File |
|---|---|
| Power BI dashboard | `week-10/Executive_Supplier_Inventory_Dashboard.pbix` |
| Dashboard as PDF | `dashboards/Week10_Dashboard.pdf` |
| Page screenshots | `dashboards/1_Executive.png`, `2_Supplier.png`, `3_Inventory.png` |
| KPI framework | `KPI_framework.md` |
| Dashboard number checks | `dashboard_checks.csv` |

## Pages and owners
| Page | What it shows | Owner |
|---|---|---|
| 1 Executive | Net revenue, fill rate, pairs below 95% fill, assumed annual cost; fill rate by reorder policy; supplier lead time by month | Salim Bello Muhammad |
| 2 Supplier | PO on-time rate, PO cancellation rate, lead time above contract, spend concentration; lead time against contract by supplier; spend share by region | Chandrashekhar Deurghare |
| 3 Inventory | Stock turnover, median days of cover, fill rate and pairs below 95%, stock value; fill rate against stock held; pairs below 95% by category | Ibrahim Khalil Umar |

## Data
The dashboard reads the validated tables from the repository: `sales_orders_full`, `purchase_orders_full`, `inventory_with_ledger` (Week 2 merged data) and the Phase 3 results in `week-09/standalone_question_reports/*/w9*_outputs/`. Every number on a page traces to one of these files and to a row of `KPI_framework.md`.

## Limits that apply to what the dashboard shows
- **Working scale.** Stock and cost figures rest on the sales scale (Q10 unresolved).
- **Procurement scale.** Purchase spend is about 14 times sales revenue (Q10 unresolved); money figures are descriptive.
- **Assumed costs.** The annual cost tile uses assumed holding (20% of stock value a year), ordering (Rs 10,000 an order) and lost-margin costs. They are assumptions, not data.
- **No ranking, no optimal policy.** Suppliers are shown by ID and not ranked: they are not separable on timing, cancellation or share. No reorder policy is called optimal.
- Items the Phase 3 close-out lists as not for a dashboard (segments as treatment groups, churn, collections forecast, trend or seasonality lines as findings) are not shown.

## Checks
`dashboard_checks.csv` compares the value on each of the 12 tiles with the expected value from `week-09/.../w91_kpi_shortlist.csv` and the Phase 3 outputs.

## How to open and refresh
Open `Executive_Supplier_Inventory_Dashboard.pbix` in Power BI Desktop (Windows). If the data path has moved, use Home > Transform data > Data source settings and point each source at the repository's data files.
