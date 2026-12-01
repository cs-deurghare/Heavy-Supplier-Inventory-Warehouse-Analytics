# Phase 3 Summary (Weeks 7 to 9): Supplier, Customer and Predictive Analytics

**Owner:** Salim Bello Muhammad (BI Analyst) · **Week 9, W9-1**
**Covers:** W7-1 to W7-4 and W8-1 to W8-4 (225 notebook checks plus 8 cross-checks, all passing) and the Week 9 work items W9-2 to W9-4 (lead-time seasonality and region failure, forecast-linked reorder, reorder cost scenarios; 65 notebook checks, all passing).
**Basis:** corrected Week 2 merged data: 20,000 sales orders (18,033 delivered, net revenue ₹22.96B), 24,000 purchase orders (21,630 received), 500 customers, 180 product-branch stock pairs.

## What Phase 3 found

| Area | Finding | Confidence | Where |
| :--- | :--- | :--- | :--- |
| **Forecasting** | A plain level forecast (average per-day rate times days in the month) is enough for all 40 monthly series: it misses a month by about 6% for totals and 13% for products and branches, and its 95% interval held in 96.1% of 960 back-tested months. No trend or seasonality survives adjustment. 2025 revenue ₹3.82B, 3.9% above 2024. | Strong | W7-1 |
| **Customers** | Customers are alike: median 36 orders, one about every 60 days; the top 10% hold 14.3% of revenue, as chance would produce; no difference by region or type. | Strong | W7-2 |
| **Customer segments** | Five conventional RFM segments can be drawn but are not stable between 2019-2021 and 2022-2024 (adjusted Rand index 0.005), do not predict later revenue (p = 0.61), show no structure beyond chance and do not differ by region, type or industry after adjustment. | Strong | W8-4 |
| **Priorities** | Ten class A products make 81.5% of delivered revenue at a 20.33% margin against 21.56% for the portfolio; four of the ten (TB-900, TA-800, TC-45, EB-600) are the only four of 30 products below it. Branches differ in orders a month (34.4 to 51.1), not in order size. | Strong | W7-3 |
| **Suppliers** | The 8 suppliers cannot be told apart: on time 84.2% to 85.3%, cancelled 9.4% to 10.3%, spend share 12.1% to 12.9%, all Holm-adjusted p = 1.0. Lead time differs by contract (10 to 28 days) but varies only about 1.7 days within a supplier. No product depends on one supplier; all suppliers are in China (East China 62% of spend). | Strong | W8-1 |
| **Supplier risk** | A three-pillar score puts SUP0003 first, but the ranking is not firm: no pair keeps its order in 95% of 5,000 resamples and two halves of the data do not reproduce it. | Strong (that the ranking is not firm) | W8-2 |
| **Stock and reorder** | On the sales-scale assumption, existing reorder levels leave 78 of 180 pairs below 95% fill in 2023-2025 (93.8% of demand met). A lead-time-aware reorder point fitted on 2019-2022 meets 99.3% for 25.6% more stock value and wins in every simulated path; `reorder_level` alone ranks the at-risk pairs as well as the full risk score. No policy is called cost-optimal. | Moderate (rests on Q10 and a short, regular history) | W7-4, W8-3 |
| **Lead-time seasonality** | Supplier lead time does not change by month: across 21,630 received purchase orders and 8 suppliers the Holm-adjusted p-values are 0.19 to 1.00, and a supplier's best and worst month differ by only 0.23 to 0.58 days. SUP0008's raw permutation p of 0.017 does not survive correction (Holm 0.87). | Strong | W9-2 |
| **Region failure (scenario)** | East China carries 62.4% of purchase spend. If it failed and its spend moved proportionally to the other two regions, each would carry 165.76% more (₹397.60B total incl. GST unchanged). A scenario, not a forecast. | Moderate (scenario) | W9-2 |
| **Forecast-linked reorder** | Re-computing the reorder point daily from a demand forecast does not beat the fixed Week 8 point: all earlier days fill 99.29%, the same as the fixed point, and 90- and 30-day windows fill 0.26 and 0.36 points less at the same stock. Demand has no trend or seasonality to follow (0 of 180 pairs after Holm). | Moderate (rests on Q10 and a regular history) | W9-3 |
| **Reorder costs** | Under assumed costs (holding 20% of stock value a year, ₹10,000 per order, a lost sale costing its margin) every demand-based policy costs about ₹110M to 112M a year against ₹129M for the existing levels, in all 500 paths; the saving survives unless holding costs more than about 25% to 48% of stock value. The cheapest demand-based policy changes with the assumed costs, so none is supported. The costs are assumptions, not data. | Weak to moderate (assumed costs) | W9-4 |
| **Data dictionary** | 184 fields marked usable, usable with caution, unusable or not tested; supplier fields updated in Week 8. | n/a | W7-4, W8-3 |

## What holds and what does not

- **Holds:** the level forecast, the revenue concentration in class A products, customer similarity, supplier similarity, no monthly lead-time pattern, and the finding that existing reorder levels are not tied to demand or lead time. A fixed lead-time-aware reorder point is enough; a daily forecast adds nothing.
- **Does not hold, so should not be built on:** customer segments as treatment groups, any churn, tenure or lifetime claim, a supplier ranking, and any claim that a reorder policy is cost-optimal (the W9-4 costs are assumed).
- **Consistent across weeks:** every comparison across suppliers, customers, regions and months comes back flat. The data are unusually regular, so the dashboards should show levels and spread honestly rather than invent contrast.

## What it means for Phase 4

1. **Dashboards** use the 17-KPI shortlist in `kpi_shortlist.md`: 11 report as they stand, six carry a label (stock, procurement spend, receivables). A list of seven things not to show, with the evidence, sits beside it.
2. **One at-risk count:** the dashboard uses 78 pairs (Week 8, out-of-sample, lead times drawn per order), not the 72 from Weeks 6 and 7.
3. **Strategy slides** can state three things with confidence: revenue sits in ten products, four of which earn below-portfolio margin; existing reorder levels leave 43% of pairs under 95% fill; and suppliers are interchangeable on timing, so lead time and single-country exposure are the supplier decisions that matter.
4. **Open limits to carry into the final delivery:** Q10 (stock and purchase scale) with no data owner; no holding, ordering or stock-out cost data; no price or quality data for suppliers; no customer start dates; payment data only partly reliable.

## Open items after Phase 3

- Ask the business for holding cost, ordering cost and a service target; until then quote the reorder comparison as fill against stock and as assumed-cost scenarios (W9-4).
- Q6 margin-concentration redo (W7-3 now carries the correct 30-product margin table). Q7 lead-time seasonality is closed by W9-2 (21,630 received purchase orders, no monthly seasonality after Holm correction).
- Week 4 notebook section 4.4: change "8%" to "about 6% (10 of 180)".
- W8-2 supplier risk is still waiting for review by another team member.
