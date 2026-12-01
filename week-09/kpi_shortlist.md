# Phase 4 KPI shortlist

**Owner:** Salim Bello Muhammad (BI Analyst) · **Week 9, W9-1** · **Notebook:** `w91_phase3_closeout.ipynb` (29 of 29 checks pass)

Seventeen KPIs from Weeks 3 to 8, each recomputed from the corrected merged data (or read from the Week 6 and Week 8 output tables) and checked against the figure already published. **Report** means reproducible from clean fields; **Report with label** means every display carries the sentence shown; the list after the table is what must not be shown as a dashboard measure.

## Sales

| ID | KPI | Value | Status | Limit | Suggested visual |
| :--- | :--- | ---: | :--- | :--- | :--- |
| S1 | **Net revenue** (line_total before GST of Delivered orders) | 22.96 INR B (6 years) | Report | Cancelled orders are not revenue; do not mix with GST-inclusive totals | Annual bars with year-on-year change |
| S2 | **Delivered orders** (distinct orders with status Delivered) | 18,033 orders | Report |  | Count tile with monthly line |
| S3 | **Average order value** (net revenue / delivered orders) | 1,273,165 INR | Report |  | Tile with yearly values |
| S4 | **Cancellation rate** (cancelled orders / all orders) | 9.84 % | Report | No cancellation concentration beyond chance (Week 5, Q3) | Tile with monthly line |
| S5 | **Gross margin** ((line_total - quantity x unit_cost) / line_total, Delivered lines) | 21.56 % | Report | Four of 30 products fall below the portfolio margin (Week 7, W7-3) | Tile; product margin bars |
| S6 | **Delivery lead time** (mean days from order to delivery, Delivered orders) | 8.06 days | Report |  | Tile |

## Customers

| ID | KPI | Value | Status | Limit | Suggested visual |
| :--- | :--- | ---: | :--- | :--- | :--- |
| C1 | **Active customers a year** (customers with a Delivered order in the year) | 498 to 500 customers (range over 6 years) | Report | Nearly every customer orders every year; the measure barely moves | Hold off the main page |
| C2 | **Top-10% revenue share** (revenue of the top 50 of 500 customers / net revenue) | 14.3 % | Report | Matches what chance would produce (Week 7, W7-2); no key-account story | Single tile |

## Receivables

| ID | KPI | Value | Status | Limit | Suggested visual |
| :--- | :--- | ---: | :--- | :--- | :--- |
| R1 | **Outstanding on invoices** (outstanding_amount on invoices with reliable payment data) | 5.8 INR B incl. GST, as of 2025-03-14 | Report with label | 393 invoices with a repeated id are excluded; payment data is only partly reliable | Tile with overdue count |
| R2 | **Overdue invoices** (invoices past due date among reliable rows) | 5,375 invoices | Report with label | Do not read as bad debt | Count tile |

## Suppliers

| ID | KPI | Value | Status | Limit | Suggested visual |
| :--- | :--- | ---: | :--- | :--- | :--- |
| P1 | **PO on-time rate** (received POs on or before the expected date) | 84.9 % | Report | All 8 suppliers sit within 84.2% to 85.3%; do not rank suppliers by it (Week 8, W8-1) | Tile; supplier dot plot with intervals |
| P2 | **PO cancellation rate** (cancelled POs / all POs) | 9.88 % | Report | Suppliers range 9.4% to 10.3%, within chance | Tile |
| P3 | **Lead time above contract** (mean actual lead time minus contracted lead time, received POs) | 0.51 days | Report | Within one supplier the lead time varies only about 1.7 days | Tile; lead time against contract by supplier |
| P4 | **Supplier spend concentration (HHI)** (sum of squared supplier shares of received spend) | 0.125 index (min 0.125) | Report with label | All suppliers are in one country; East China holds 62% of spend | Tile with region split |

## Inventory

| ID | KPI | Value | Status | Limit | Suggested visual |
| :--- | :--- | ---: | :--- | :--- | :--- |
| I1 | **Stock turnover** (annual cost of units sold / average stock value at cost) | 6.93 times a year | Report with label | No holding cost data | Tile |
| I2 | **Median days of cover** (median over 180 pairs of on-hand units / daily demand) | 52.6 days | Report with label |  | Tile; cover distribution by category |
| I3 | **Fill rate and pairs below 95%** (simulated share of demand met under existing reorder levels; pairs under 95%) | 93.8% ; 78 of 180 fill rate ; pairs | Report with label | Back-test of 2023-2025 with lead times drawn per order; Week 7's 72 pairs came from a different test and is not comparable | Tile; list of the 78 pairs |

## Labels every display must carry

- **Stock and reorder figures (I1 to I3):** *WORKING SCALE - sales scale assumed (Q10 unresolved); results rest on this assumption.*
- **Purchase-spend figures (P4):** *PROCUREMENT SCALE - purchase spend is about 14x sales revenue (Q10 unresolved); money figures are descriptive.*
- **Receivables (R1, R2):** state the as-of date (2025-03-14) and that open amounts are an exposure range, not a collection forecast.

## Do not show as a dashboard measure

| Measure | Evidence | Why |
| :--- | :--- | :--- |
| Customer segment as a treatment group | Week 8, W8-4 | Segments are unstable (adjusted Rand index 0.005), do not predict later revenue and show no structure beyond chance. A segment list can be shown as a snapshot, never as groups to treat differently. |
| Churn rate, customer tenure, lifetime value | Week 6 Q13; Week 7 W7-2 | The master dates are unusable and every customer ordered in 2019 and 2024; none of the three can be measured. |
| Supplier ranking by reliability or risk score | Week 8, W8-1 and W8-2 | Suppliers are not separable on timing, cancellation or share; the risk ranking does not hold in resamples or across data halves. Show the measure by supplier with its interval, not a league table. |
| Cost-optimal reorder policy or best service level | Week 6 Q11; Week 8 W8-3 | There is no holding, ordering or stock-out cost data. Show fill rate against stock value; call no policy optimal. |
| Collections forecast or bad-debt estimate | Week 6 Q4 | Open amounts are an exposure range; payment data is only partly reliable. |
| Seasonality or trend lines as findings | Week 5 Q7; Week 7 W7-1; Week 9 W9-2 | No trend or seasonality survives adjustment in the 40 monthly series (W7-1). Lead-time seasonality (Q7) is now tested: W9-2 used 21,630 received purchase orders and found no monthly seasonality after Holm correction. |
| Stock value or stock KPIs without the label | Week 6 stock note | Receipts are about 18 times sales (Q10 unresolved); every stock figure rests on the sales scale. |

## Notes for the dashboard build

1. **One at-risk count.** Use 78 pairs (Week 8, out-of-sample with lead times drawn per order); the 72 in the Week 6 and Week 7 reports came from a different test and should not sit beside it.
2. **Show spread, not rank.** Supplier measures (P1 to P3) belong in a dot plot with intervals, which shows the eight suppliers overlap, not in a ranked table.
3. **Cancellation rate (S4):** 9.1% in 2019 to 10.9% in 2024; the 2024 rise was singled out after looking and is weak evidence, so show the level, not a trend call.
4. **Fixed values.** C1 hardly moves (498 to 500 customers a year); keep it off the main page.
