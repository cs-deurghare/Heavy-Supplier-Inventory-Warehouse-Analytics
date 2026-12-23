<div align="center">

<img src="assets/banner.png" alt="Heavy Supplier, Inventory and Warehouse Analytics" width="100%">

<br>

![Programme](https://img.shields.io/badge/CadetX-Virtual%20Work%20Experience-1B6B66?style=for-the-badge)
![Status](https://img.shields.io/badge/Status-Project%20Completed-2EA44F?style=for-the-badge)
![Weeks](https://img.shields.io/badge/Weeks-12%20of%2012-0B2545?style=for-the-badge)
![Validation](https://img.shields.io/badge/Week%2011%20checks-41%2F41%20passing-success?style=for-the-badge)
![Dashboard](https://img.shields.io/badge/Power%20BI-3%20pages-F2C811?style=for-the-badge&logo=powerbi&logoColor=black)

![Python](https://img.shields.io/badge/Python-3-3776AB?style=flat-square&logo=python&logoColor=white)
![Jupyter](https://img.shields.io/badge/Jupyter-Notebooks-F37626?style=flat-square&logo=jupyter&logoColor=white)
![pandas](https://img.shields.io/badge/pandas-150458?style=flat-square&logo=pandas&logoColor=white)
![NumPy](https://img.shields.io/badge/NumPy-013243?style=flat-square&logo=numpy&logoColor=white)
![SciPy](https://img.shields.io/badge/SciPy-8CAAE6?style=flat-square&logo=scipy&logoColor=white)

**[Start here](#start-here)** · **[Results](#results-at-a-glance)** · **[Recommendations](#what-we-recommend)** · **[Team](#team)** · **[Weekly findings](#weekly-findings)** · **[Dashboard](#week-10-bi-dashboards-and-kpi-framework)** · **[Final delivery](#week-12-final-delivery)** · **[How to run](#how-to-run)** · **[Limits](#documented-limits)**

</div>

---

> [!NOTE]
> **Project completed.** Twelve weeks, twelve relational tables and three analysts, from raw files to validated, board-ready recommendations. Every figure in this repository is validated, labelled and traceable to a notebook.

## Start here

| If you want to... | Open |
| :---- | :---- |
| Read the answer in one page | [`week-12/executive_summary.md`](week-12/executive_summary.md) |
| See the final presentations | [Sales and fill rate](week-12/Salim_final_presentation.pdf) · [Suppliers](week-12/week-12_Chandrashekhar_Suppliers_Section.pdf) · [Inventory](week-12/W12_Ibrahim_Inventory_Section.pptx) |
| Explore the dashboard | [`week-10/`](week-10/) (Power BI file, PDF export and page images) |
| Check what we do not claim | [`week-12/limits_and_assumptions.md`](week-12/limits_and_assumptions.md) |
| See the 184 anomaly flags | [`week-11/all_flags_combined.csv`](week-11/all_flags_combined.csv) |
| Re-run the checks | [How to run](#how-to-run) |

---

## Results at a glance

<table>
<tr>
<td align="center"><h3>₹22.96B</h3>net revenue<br><sub>18,033 delivered of 20,000 orders</sub></td>
<td align="center"><h3>21.6%</h3>gross margin<br><sub>Week 2 recalculation</sub></td>
<td align="center"><h3>93.8%</h3>fill rate today<br><sub>78 of 180 pairs below 95%</sub></td>
<td align="center"><h3>99.3%</h3>fill rate, lead-time-aware<br><sub>simulation, 95% service</sub></td>
</tr>
<tr>
<td align="center"><h3>84.9%</h3>purchase orders on time<br><sub>Week 10 dashboard</sub></td>
<td align="center"><h3>6.93</h3>stock turns a year<br><sub>median cover 52.6 days</sub></td>
<td align="center"><h3>₹129M</h3>annual cost, existing levels<br><sub>assumed costs</sub></td>
<td align="center"><h3>~₹112M</h3>annual cost, demand-based<br><sub>assumed costs</sub></td>
</tr>
</table>

> [!IMPORTANT]
> **Read this before quoting any stock number.** Every stock result rests on the **sales-scale assumption** (Q10 is unresolved) and is labelled WORKING SCALE or PROCUREMENT SCALE. Cost figures are **ASSUMED**, not data. We rank no suppliers and call no reorder policy optimal.

<details>
<summary><b>How the project flows (click to expand)</b></summary>

```mermaid
flowchart LR
    A[12 raw tables] --> B[Profile and clean<br>Weeks 1-2]
    B --> C[Merge and validate<br>5 corrected datasets]
    C --> D[Measure and lock questions<br>Week 3]
    D --> E[Deep dive<br>Weeks 4-6]
    E --> F[Forecast and robustness<br>Weeks 7-9]
    F --> G[Power BI dashboard<br>Week 10]
    G --> H[Anomaly detection<br>Week 11]
    H --> I[Recommendations and<br>final delivery<br>Week 12]
    style A fill:#0B2545,color:#fff
    style I fill:#2EA44F,color:#fff
```

</details>

<details>
<summary><b>Where the numbers come from (charts)</b></summary>

```mermaid
pie showData title Orders by outcome (20,000 orders)
    "Delivered" : 18033
    "Cancelled" : 1967
```

```mermaid
pie showData title Share of purchase spend by supplier region (PROCUREMENT SCALE, %)
    "East China" : 62.4
    "South China" : 24.7
    "North China" : 12.9
```

East China's share is a **planning risk, not a verdict on any supplier**. The outage what-if is a scenario, not a forecast.

</details>

---

## What we recommend

| # | Action | Confidence |
| :---: | :---- | :---: |
| 1 | Review reorder levels for the 78 pairs below 95% fill (the 41 below 90% first), so they cover demand over lead time | Medium |
| 2 | Keep a fixed 95% reorder point; do not adopt a forecast-linked one | Medium |
| 3 | Treat East China concentration (62.4% of spend) as a planning risk and ask the business about substitutes | Medium |
| 4 | Open no supplier-specific follow-ups and rank no suppliers | High |
| 5 | Ask the business what happened in July 2020 | Low |
| 6 | Obtain holding cost, ordering cost and a service target before choosing a policy | High |
| 7 | Correct the 14 master stock balances that disagree with the ledger | High |

Full evidence for each: [`week-11/strategy_note.md`](week-11/strategy_note.md).

---

## Programme map

| Phase | Weeks | Focus | Status |
| :---- | :---: | :---- | :---: |
| Foundation | 1 | Profile, clean and validate the 12 raw tables | ✅ Complete |
| Integration | 2 | Merge the tables into analysis-ready datasets and validate every join | ✅ Complete |
| Measurement | 3 | First KPIs and the locked analysis questions | ✅ Complete |
| Deep dive | 4 | Q1, Q2, Q8, Q10 with tested, reproducible analysis | ✅ Complete |
| Deep dive | 5 | Q3, Q5, Q6, Q7, Q12 and the Q11 gate | ✅ Complete |
| Deep dive | 6 | Phase 2 close: Q4 follow-up, Q13, stock KPIs, ABC classes, branch throughput | ✅ Complete |
| Forecasting and robustness | 7 | Forecast baseline for 40 monthly series, customer behaviour, priority pack, lead-time variation | ✅ Complete |
| Forecasting and robustness | 8 | Supplier reliability and risk, stockout and reorder prediction, customer segments | ✅ Complete |
| Forecasting and robustness | 9 | Phase 3 close-out, lead-time seasonality, forecast-linked reorder, reorder cost scenarios | ✅ Complete |
| BI and strategy | 10 | Three-page Power BI dashboard and KPI framework | ✅ Complete |
| BI and strategy | 11 | Anomaly detection and strategy recommendations | ✅ Complete |
| BI and strategy | 12 | Final presentation and complete repository | ✅ Complete |

**Dataset:** 12 source tables covering sales orders, customers, products, suppliers, purchase orders, invoices, payments, stock ledger, branches and inventory.

---

## Team
 
A three-person analytics team working in agile sprints. The former Data Scientist's share of the work is divided equally across the three.
 
| Name | Role | Focus | Week 10 dashboard page | Week 12 delivery |
| :---- | :---- | :---- | :---- | :---- |
| **Salim Bello Muhammad** | BI Analyst | Sales, customer and supplier data integration and reporting | Executive | Sales and fill-rate presentation, executive summary |
| **Chandrashekhar Deurghare** | BI Analyst | Product, inventory and warehouse data integration and reporting; repository owner | Supplier | Supplier section, repository check, final push |
| **Ibrahim Khalil Umar** | Data Analyst | Data quality, field-level cleaning and validation | Inventory | Inventory section, limits page, final validation sweep |
 
*Former team member:* Abdibasid Mohamed Ali, Data Scientist (dataset structure review, forecasting readiness and review of findings through Week 9). His Week 4 to Week 9 contributions are credited in the weekly sections below.
 
<details>
<summary><b>Who answered what in Weeks 4 and 5</b></summary>
 
| Name | Week 4 question | Week 5 questions |
| :---- | :---- | :---- |
| Chandrashekhar Deurghare | Q2 Regional concentration | Q6 Margin concentration |
| Salim Bello Muhammad | Q1 Revenue drift | Q3 Cancellation, Q5 Customer lifetime value |
| Ibrahim Khalil Umar | Q10 Stock scale | Q11 gate and scenario, Q12 Ledger mismatches |
| Abdibasid Mohamed Ali | Q8 Supplier differentiation, plus review of all four findings | Q7 Lead-time seasonality, review of all Week 5 findings |
 
</details>
 
---
 
## Authoritative data
 
Weeks 1 to 12 are complete: the project was successfully completed in Week 12. Every notebook runs end to end with no errors and stops if any of its validation checks fail.
 
**The authoritative dataset is the set of corrected Week 2 merged files** in `week-02/reports/week_02/merged/`: `sales_orders_full.csv`, `invoices_with_payments.csv`, `purchase_orders_full.csv`, `inventory_with_ledger.csv` and `stock_ledger_enriched.csv`. All later work reads these files. The single 89-column merged file described in earlier drafts is **superseded** and is not used.
 
**Revenue definition used everywhere:** net revenue is `line_total` (ex-GST) of **Delivered** orders only, by order year: ₹22.96B across 18,033 delivered orders (20,000 orders in total). The first Week 3 draft reported a higher figure that included GST and cancelled orders, and was corrected.
 
---
 
## Weekly findings
 
Open any week to see its deliverables, validation count and results.
 
 
<details>
<summary><b>Week 1: Profiling and Initial Cleaning</b></summary>
 
| Deliverable | Location |
| :---- | :---- |
| `Week_1_Complete_Data_Profiling.ipynb` | `week-01/week one/`: profiles all 12 tables, with initial cleaning (dates, text trimming, numeric parsing) |
| `Week_1_Data_Profiling_Report.md` and profiling CSVs | `week-01/reports/`: column profiles, candidate keys, relationships, duplicate and data-quality issue log |
| `data_dictionary_DRAFT.md`, `kpi_proposal.md`, `sprint_notes_week01.md` | `week-01/week one/` |
| `processed_data/` | Processed tables ready for downstream work |
 
**What we did:** profiled all 12 CSV tables (structure, completeness, uniqueness and relationships), applied initial cleaning, drafted the data dictionary and proposed the first KPIs.
 
| Finding | What we found | How we treated it |
| :---- | :---- | :---- |
| Repeated invoice identifiers | 196 `invoice_id` values appear more than once (393 rows, 197 occurrences beyond the first) | Flagged, not deleted. Week 2 confirmed they are different transactions that share an ID, not true duplicates |
| Repeated payment identifiers | `payment_id` values reused across payments | Flagged; Week 2 counted 201 and used a surrogate row key |
| Missing values | Missing `received_date` in purchase order headers | Week 2 showed all 2,370 are Cancelled purchase orders |
| Mixed-format numbers and dates | Values such as `"45230 sqft"` stored as text; date formats varied | Parsed programmatically; unparseable values flagged, not dropped |
| Stock differences | `stock_ledger` balances differ from `inventory_master` for some product and branch pairs | Reconciled in Week 2 (14 pairs); carried forward as an open question |
 
</details>
 
<details>
<summary><b>Week 2: Cleaning, Integration and Validation</b></summary>
 
| Deliverable | Location |
| :---- | :---- |
| `02_data_cleaning_integration_validations.ipynb` | `week-02/`: cleans, validates and merges the tables |
| `Week_2_Cleaning_Validation_Report.md`, `sprint_notes_week02.md` | `week-02/`: report (12 of 12 checks pass) and sprint notes |
| `reports/week_02/merged/` | The five corrected merged datasets and a manifest (see Current Status) |
| `reports/week_02/clean/` | The 12 cleaned tables |
| `reports/week_02/task*.csv` | Key and foreign-key validation (6 primary keys, 17 foreign keys, all valid), audit log, before and after comparison, unresolved issues and validation checklist |
 
&nbsp;
 
| Finding | What we found | How we treated it |
| :---- | :---- | :---- |
| Payments inflated by repeated invoice IDs | Joining payments on `invoice_id` overstated total paid by about ₹518M and caused 247 false "Paid" mismatches | Payments are joined only to unique invoice IDs; the 393 repeated-ID rows carry `payment_total_reliable = False` |
| Incorrect `line_profit` | Profit was derived from `margin_percentage`, which is a markup on cost, not a margin on price | Recalculated as quantity x (unit price \- unit cost): 21.6% margin |
| Ledger ordering | `movement_id` is not chronological | Ordered by date, then file position; 14 product and branch pairs still differ from `inventory_master` and are documented |
| Row-count inflation in an early draft | An early merge produced about 782,000 rows instead of about 130,000 | Rebuilt with `validate='many_to_one'` on every merge so non-unique keys fail loudly |
| Column name collisions | `branch_id` and `payment_terms` carried different meanings in two tables | Renamed explicitly after merging |
| Floating-point artefacts | Values like `28392.000000000004` | Rounded monetary columns to 2 decimal places |
 
Five issues needing business input are recorded in `reports/week_02/task7_unresolved_issues.csv`.
 
</details>
 
<details>
<summary><b>Week 3: KPI Calculations</b></summary>
 
| Deliverable | Description |
| :---- | :---- |
| `03_kpi_calculations.ipynb` | Sales, payment, supplier and inventory KPIs on the five corrected merged datasets, executed end to end |
| `Week3_KPI_Report.md` | Full KPI report with method, definitions and limitations (22 of 22 validation checks pass) |
| `sales_kpi_summary.md`, `inventory_kpi_summary.md`, `supplier_kpi_summary.md` | Write-ups by KPI area |
| `kpi_outputs/` | KPI result tables |
| `analysis_questions_locked.md` | 13 analysis questions locked for Weeks 4 to 6 |
| `validation_report_week03.csv`, `exploratory_charts/`, `data_dictionary_columns.csv` | Validation, charts and column dictionary |
 
**Headlines**
 
1. Net revenue is flat to slightly declining (₹3.87B in 2019 to ₹3.68B in 2024\) while order volume is steady.  
2. South and West generate 60.9% of net revenue. Two products, EB-600 and TA-800, are 36.0% of revenue at below-average margins. Gross margin is 21.6%.  
3. Payment risk is an ageing problem, not a segment problem: outstanding is 19% to 21% of value in every customer type and region, but most of it is over a year old.  
4. The 8 suppliers are practically indistinguishable on delivery, cancellation and cost.  
5. Stock-based KPIs cannot be reported yet: purchase receipts are 18 times units sold, so stock sits on a different scale from its own thresholds.
 
</details>
 
<details>
<summary><b>Week 4: Deep Dive (Q1, Q2, Q8, Q10)</b></summary>
 
`week-04/04_deep_dive_analysis.ipynb` answers all four questions (37 of 37 validation checks pass). `week-04/standalone_question_reports/` holds one self-contained folder per question for Q1, Q2 and Q10 (26, 16 and 24 checks), each with its own notebook, outputs, charts and report. All were tested from a clean copy of the repository layout.
 
| Question | Answer |
| :---- | :---- |
| **Q1 Revenue drift** | Delivered revenue fell ₹192.0M (-4.96%) from 2019 to 2024\. In the price/volume/mix bridge, volume explains 78% (-₹150.1M) and product mix 22% (-₹41.9M, not distinguishable from noise, p \= 0.47). Price cannot be tested because the data holds one price list. There is no evidence of a fall in demand. 76% of the fall lands in 2024 (-₹146.7M, \-3.8%), but that step is not distinguishable from no change (interval \-7.8% to \+0.4%). Cancellation rose from 9.1% to 10.9%, but the evidence is weak (all-years p \= 0.27) and no segment explains it. |
| **Q2 Regional concentration** | South (31.63%) and West (29.32%) hold 60.95% of revenue (interval 56.5% to 65.3%) and 61.8% of customers. A customer is worth about the same in every region (₹43M to ₹48M, p \= 0.275). The gap is the size of the customer base. Central and North East have 11 customers each and no branch. The data cannot separate a small market from an unserved one. |
| **Q8 Supplier differentiation** | Tested per purchase order, the 8 suppliers are not distinguishable on on-time rate (84.2% to 85.3%, p \= 0.97), delay (p \= 0.88), cancellation (p \= 0.91) or unit cost (p \= 0.84). They differ only on lead time (10.5 to 28.5 days). |
| **Q10 Stock scale** | Unresolved. Received units are 18.1 times units sold and purchase spend is 17.3 times cost of goods sold, in every product. PO lines are about 15 times larger than sales lines. The ledger covers about 91% of both. Adjustment quantities are stored unsigned and half reduce the balance (see Q12). Nothing in the data explains the PO quantities. The team uses the sales scale as the working reference from Week 6 and labels every stock result as resting on that assumption. |
 
Supporting files in `week-04/`: `week4_findings_summary.md` (includes a method note reconciling the two Q1 decompositions), `sprint_notes_week04.md`, `Corrections_Log.md`, `README_how_to_run.md`.
 
</details>
 
<details>
<summary><b>Week 5: Deep Dive (Q3, Q5, Q6, Q7, Q11, Q12)</b></summary>
 
`week-05/standalone_question_reports/` holds one self-contained folder per question, each with its own notebook, outputs, charts, report and validation file. **167 of 167 checks pass** (`week-05/validation_report_week05.csv`) and every notebook was re-run from a clean copy of the repository layout with identical outputs.
 
| Question | Answer |
| :---- | :---- |
| **Q3 Cancellation** (27 checks) | Not concentrated anywhere. 1,967 of 20,000 orders cancelled (9.84%, ₹2.49B). Across 12 cuts and 30 products nothing is significant after adjustment (smallest adjusted p \= 0.35 for products, 0.45 for cuts; whole-scan permutation p \= 0.37). The rise from 9.1% (2019) to 10.9% (2024) is weak, post-hoc evidence. |
| **Q5 Customer lifetime value** (34 checks) | A customer is worth about the same whatever the type (mean ₹9.9M observed gross profit, type p \= 0.41). No customer dominates (largest 0.37%, top 10% hold 14.2%). Government leads on orders because it has the most customers. Industry segment is an exploratory lead to re-test (adjusted p \= 0.059). |
| **Q6 Margin concentration** (38 checks) | EB-600 and TA-800 are 35.9% of revenue but 31.7% of gross profit and pull the 21.56% portfolio margin down by 0.91 points (about ₹210M). The portfolio margin is stable over time. A price what-if is arithmetic only (no price history); the 2024 EB-600 fall is within chance. |
| **Q7 Lead-time seasonality** (34 checks) | Not seasonal. Lead time is an even spread of 1 to 15 days (mean 8.06); month p \= 0.85, no yearly wave, and a month index does not improve a forecast. The delivery date looks generated or planned. |
| **Q11 Replenishment policy** (16 checks) | Gate and labelled scenario in Week 5; Week 6 reruns it on the agreed sales scale. Ledger receipts are 18.13 times units sold. On the sales side the existing thresholds fill 94.3% of demand; a demand-based trigger at 95% service gives 99.4% for about 19% more stock value. Not a stock finding until it is rerun on the agreed scale. |
| **Q12 Ledger mismatches** (18 checks) | The 14 pairs differ because `inventory_master.current_stock` is behind the ledger by its last one or two movements (gaps 16 to 515 units, at most 0.45%). Adjustment quantities are stored unsigned, with 1,227 applied as additions and 1,227 as reductions; this is not the cause. |
 
**Correction to a Week 4 caveat.** "Every ledger adjustment is positive" is true of the `quantity` column only: half of the adjustments reduce the balance (visible in `running_balance`). The Week 4 headline Q10 result (18.1 times) is unaffected, but the corrected-scale replay changes when adjustments are signed: at k \= 18.1 the average balance is 142 (not 330\) and the balance is below zero on 37% of days (not 28%). The Q10 notebook, report, findings summary, sprint notes and `Corrections_Log.md` in `week-04/` were updated accordingly (Q10 now has 24 checks), and `week-03/analysis_questions_locked.md` records the answered questions. These changes were agreed by the team; the reasoning is in `week-05/week4_corrections_proposal/`.
 
Supporting files in `week-05/`: `05_deep_dive_analysis.ipynb` (master notebook: re-runs all six question notebooks and rebuilds the combined validation), `week5_findings_summary.md`, `sprint_notes_week05.md`, `Corrections_Log_week05.md`, `validation_report_week05.csv`, `README_how_to_run.md`, `week4_corrections_proposal/`.
 
### Week 4 methods
 
- Revenue change is split exactly into price, volume and mix; volume is further split into orders placed, cancellation rate and basket size (log-mean method).  
- Tests: Welch t, bootstrap intervals (5,000 resamples, seed 42), permutation tests (5,000 shuffles), chi-square, Cochran-Armitage trend, Kruskal-Wallis with effect sizes, Cramér's V and ANOVA.  
- Purchase-order lines share a supplier and dates, so on-time, delay and lead time are tested per purchase order, not per line.  
- Claims are worded to match their tests: a result is called "not established" or "weak evidence" when the test does not support more.
 
</details>
 
<details>
<summary><b>Week 6: Phase 2 Close (complete)</b></summary>
 
`week-06/standalone_question_reports/` holds one self-contained folder per question. The Q4 follow-up (43 checks), the Phase 2 coverage (43), Q13 (25) and the stock KPIs with the Q11 rerun (23) are complete, 134 of 134 checks in `week-06/validation_report_week06.csv`; the open items are in the Open Items section.
 
| Question | Answer |
| :---- | :---- |
| **Q4 follow-up Payments and ageing** (43 checks) | The outstanding money is old because the invoices are old. About 20% of the value due in every full year (2019 to 2024\) is still open (chi-square p \= 0.82, no downward trend, p \= 0.77), so the 86% of outstanding that is over a year past due mirrors the 85% of invoiced value that fell due over a year ago. No payment in the data arrives more than 75 days after the due date; the 5,274 open invoices past that point (₹5.71B, 98% of outstanding) have no precedent of closing. No customer type, region, payment term, channel or customer stands out (smallest Holm-adjusted p \= 0.34). Exposure range if 25% to 100% of the past-75-day balances were never collected: ₹1.43B to ₹5.71B (5.0% to 20.0% of invoiced value). The data holds no collection or write-off records, so it cannot say whether the money will be collected. |
| **Phase 2 coverage ABC, movers, branches and forecast readiness** (43 checks) | Ten products (class A) make 81.5% of revenue (B: 7 products, 14.1%; C: 13 products, 4.4%); the classes follow unit price, not volume, and class A has the lowest gross margin (20.3% against 31.8% in class C). No product is a fast or slow mover: monthly volumes run from 548 to 593 units, only 8% apart, and are equal within chance (Kruskal-Wallis p \= 0.62; the product ranking does not hold across periods, rho \= \-0.09). Branches differ in how many orders they handle (Chennai 51.1 a month to Hyderabad 34.4) but not in order size, and none trends up or down. All 40 monthly series (totals, 30 products, 6 branches) are ready for a simple level forecast: no trend after Holm adjustment, no seasonality once months are put on a per-day basis, and no method beats the plain average in a rolling back-test. The data holds no capacity or timing records, so throughput means orders and units sold. |
| **Q13 Customer master dates** (25 checks) | The three customer master fields do not agree with the order lines. `customer_since` is after the first order for 58.4% of customers (all 242 customers dated 2020 or later had already ordered in 2019); `last_purchase_date` is earlier than the last order for 93.0%; `total_purchase_value` is 5.4% of delivered revenue and no customer is within 10% of their revenue. Rank correlations with the order-derived values are −0.04, −0.01 and −0.09, and the gaps do not differ by region or customer type (smallest Holm-adjusted p \= 0.75). All three fields are **Unusable**: tenure, recency and value for Phase 3 must be derived from the order lines, whose history covers 2019 to 2024 only. |
| **Stock KPIs and Q11 rerun** (23 checks) | On the agreed sales scale (Q10 unresolved), the existing reorder levels fill 94.3% of demand and leave 72 of 180 pairs below a 95% fill. Stock KPIs: average stock ₹392.6M at cost, turnover 6.9 times a year, median cover 52.6 days against an 18-day lead time. A trigger based on each pair's demand and lead time fills 98.9% to 99.8% for 12% to 32% more stock value (95% service: 99.4%, ₹468.3M). Recorded `current_stock` gives 38,272 days of cover and cannot be used; at the purchase scale the stored thresholds would fill only 23.8%. The data has no holding or ordering cost, so no policy is called cost-optimal. **Every figure rests on the sales-scale assumption** (`week-06/stock_scale_note.md`). |
 
</details>
 
<details>
<summary><b>Week 7: Phase 3 Start (complete)</b></summary>
 
`week-07/standalone_question_reports/` holds one self-contained folder per work item. The forecast baseline (27 checks), customer behaviour (22), the priority pack (26) and the lead-time robustness work (30) are complete, 105 notebook checks plus 8 cross-checks between the items, all passing (`week-07/validation_report_week07.csv`, 113 rows); `week-07/07_deep_dive_analysis.ipynb` re-runs all four and rebuilds that file. Open items are in the Open Items section.
 
| Work item | Answer |
| :---- | :---- |
| **W7-1 Forecast baseline** (27 checks) | A plain level forecast (average per-day rate times the days in the month, 95% prediction interval) is enough for all 40 monthly series. It misses a month by about 6% for totals and 13% for products and branches; its 95% interval held in 96.1% of 960 back-test months. A straight-line trend challenger beats it in none of the 40 series by the bar set in advance (0 of 40 after Holm adjustment); no trend or seasonality survives adjustment. 2025 revenue level ₹3.82B, 3.9% above 2024, because the average returns to the six-year mean. Package: `week-07/standalone_question_reports/w71_forecast_baseline/`. |
| **W7-2 Customer behaviour** (22 checks) | Customers are alike: a median of 36 delivered orders each over 2019 to 2024, about one order every 60 days, and the top 10% of customers hold 14.3% of revenue (interval 13.9% to 14.7%), which matches what chance would produce. No difference by region or customer type (all Holm-adjusted p \= 1.0); orders in 2019 to 2021 do not predict orders in 2022 to 2024 (Spearman \+0.004). The history covers 2019 to 2024 for every customer, so no churn, tenure or lifetime claim is made. Package: `w72_customer_behaviour/`. |
| **W7-3 Priority pack** (26 checks) | Ten class A products make 81.5% of delivered revenue at a 20.33% margin against 21.56% for the portfolio. Four of the ten earn less than the portfolio margin (TB-900 17.19%, TA-800 17.96%, TC-45 18.34%, EB-600 19.75%) and are the only four of 30 products below it. Branches differ in orders a month (Chennai 51.1 to Hyderabad 34.4), not in units per order (67.6 to 69.1). Under the existing reorder levels 72 of 180 product-branch pairs fill less than 95% of demand, led by Sensors and Seals. Stock figures rest on the sales-scale assumption. Package: `w73_priority_pack/`. |
| **W7-4 Lead-time robustness and data dictionary** (30 checks) | With lead times drawn per order from each pair's own purchase orders (7 to 35 days, 1,000 simulated paths) the existing levels fill 93.6% of demand and the demand-based trigger 98.8% (99.2% when it also plans for the lead-time spread), for 19% to 25% more stock value; the trigger wins in every path and in 159 of 180 pairs. The comparison is in-sample and rests on the sales-scale assumption. The data dictionary covers 184 fields with a usability mark (`week-07/data_dictionary_week07.md` and `.csv`). Package: `w74_lead_time_variation/`. |
 
</details>
 
<details>
<summary><b>Week 8: Phase 3 Middle (complete)</b></summary>
 
`week-08/standalone_question_reports/` holds one self-contained folder per work item: supplier reliability (29 checks), supplier risk (38), stockout and reorder prediction (31) and customer segments (22), 120 notebook checks, all passing (`week-08/validation_report_week08.csv`); `week-08/08_deep_dive_analysis.ipynb` re-runs all four and rebuilds that file (about three to four minutes). Findings: `week-08/week8_findings_summary.md`. Open items are in the Open Items section.
 
| Work item | Answer |
| :---- | :---- |
| **W8-1 Supplier reliability** (29 checks) | The 8 suppliers cannot be told apart: on time 84.2% to 85.3% of received purchase orders, cancelled 9.4% to 10.3%, spend share 12.1% to 12.9%, all Holm-adjusted p \= 1.0. Lead time differs by contract (10 to 28 days) but varies only about 1.7 days within a supplier. No product depends on one supplier; all suppliers are in China (East China 62% of spend). Package: `w81_supplier_reliability/`. |
| **W8-2 Supplier risk** (38 checks) | A transparent three-pillar score (reliability, spend concentration, lead-time spread) puts SUP0003 first, but the ranking is not firm: no pair of suppliers keeps its order in 95% of 5,000 resamples and two random halves of the data do not reproduce it. Suppliers cannot be separated on risk; do not rank them by it. Package: `w82_supplier_risk/`. |
| **W8-3 Stockout and reorder** (31 checks) | On the sales-scale assumption (Q10 unresolved), existing reorder levels would have left 78 of 180 pairs below 95% fill in 2023 to 2025 (93.8% of demand met); a lead-time-aware reorder point at 95% service, fitted on 2019 to 2022, meets 99.3% for 25.6% more stock value and wins in every one of 500 simulated paths. No policy is called cost-optimal. The 78 is not comparable with Week 7's 72, which came from the Week 6 simulation (constant lead times, same years); this is an out-of-sample test with lead times drawn per order. Package: `w83_stockout_reorder/`. |
| **W8-4 Customer segments** (22 checks) | Five RFM segments exist as labels but are not stable (adjusted Rand index 0.005 between 2019-2021 and 2022-2024), do not predict later revenue (p \= 0.61), show no structure beyond chance in k-means and do not differ by region, customer type or industry segment after adjustment. Use as a snapshot list only; no churn, tenure or lifetime claim. Package: `w84_customer_segments/`. |
 
</details>
 
<details>
<summary><b>Week 9: Phase 3 Close (complete)</b></summary>
 
`week-09/standalone_question_reports/` holds one self-contained folder per work item: the Phase 3 close-out (29 checks), lead-time seasonality (5), forecast-linked reorder (30) and reorder cost scenarios (30), all passing (`week-09/validation_report_week09.csv`); `week-09/09_deep_dive_analysis.ipynb` re-runs all four and the section notebooks and rebuilds that file (about five minutes). Also in `week-09/`: `phase3_summary.md` (what Weeks 7 to 9 found and which findings hold) and `kpi_shortlist.md` (17 KPIs for the Phase 4 dashboards, each with value, status, label and limit, and the measures that must not be shown). Open items are in the Open Items section.
 
| Work item | Answer |
| :---- | :---- |
| **W9-1 Phase 3 close-out** (29 checks) | Seventeen KPIs recomputed from the corrected data and checked against the published figures: 11 report as they stand, six carry a label (stock, procurement spend, receivables). Seven things must not be shown as dashboard measures (customer segments as treatment groups, churn or lifetime value, supplier rankings, a cost-optimal reorder policy, a collections forecast, seasonality as a finding, unlabelled stock figures). The dashboards use 78 at-risk stock pairs (Week 8), not the 72 from Weeks 6 and 7. Package: `w91_phase3_closeout/`. |
| **W9-2 Lead-time seasonality** (5 checks) | Supplier lead time does not change by month: 21,630 received purchase orders, 8 suppliers, Holm-adjusted p \= 0.19 to 1.00; a supplier's best and worst month differ by 0.23 to 0.58 days. SUP0008's raw p of 0.017 does not survive correction (Holm 0.87). Scenario only: if East China (62.4% of purchase spend) failed, each other region would carry 165.76% more spend. Package: `w9_2_lead_time_seasonality/`. |
| **W9-3 Forecast-linked reorder** (30 checks) | On the sales-scale assumption (Q10 unresolved), a reorder point re-computed daily from a demand forecast does not beat the fixed Week 8 point: all earlier days fill 99.29%, the same as the fixed point; 90- and 30-day windows fill 0.26 and 0.36 points less at the same stock. Demand has no trend or seasonality to follow (0 of 180 pairs after Holm). Both fill about 5.4 points more than the existing levels (93.8%) for about 25% more stock. No policy is called optimal. Package: `w93_forecast_reorder/`. |
| **W9-4 Reorder cost scenarios** (30 checks) | Under assumed costs (holding 20% of stock value a year, ₹10,000 per order, a lost sale costing its margin) every demand-based policy costs about ₹110M to 112M a year against ₹129M for the existing levels, in all 500 simulated paths; the saving survives unless holding costs more than about 25% to 48% of stock value. No single demand-based policy is supported. The costs are assumptions, not data. Package: `w9_4_reorder_cost_scenarios/`. |
 
</details>
 
## Week 10: BI Dashboards and KPI Framework
 
Phase 3's tested findings become a three-page Power BI report with an 11-KPI framework. Submission folder: `week-10/`.
 
| Page | Owner | Shows |
| :---- | :---- | :---- |
| 1 Executive | Salim | Net revenue, delivered orders, fill rate, stock value and the headline reorder comparison |
| 2 Supplier | Chandrashekhar | On-time rate, cancellation, lead time against contract, regional spend concentration |
| 3 Inventory | Ibrahim | Stock turnover, cover, at-risk product-branch pairs and reorder policies |
 
| Deliverable | Location |
| :---- | :---- |
| Dashboard export (PDF) and page images | `week-10/dashboards/` |
| KPI framework (11 KPIs: definition, source, value, page, refresh, label) | `week-10/KPI_framework.md` |
| Dashboard checks D01 to D12 (all pass) | `week-10/dashboard_checks.csv` |
| Power BI file | `week-10/Executive_Supplier_Inventory_Dashboard.pbix` |
 
Headline values shown: net revenue ₹22.96B, PO on-time 84.9%, cancellation 9.88%, lead time above contract 0.51 days, spend concentration (HHI) 0.125, stock turnover 6.93, median cover 52.6 days, stock ₹397 M. The dashboard has no ranking of suppliers, no policy called optimal, and stock and cost figures are labelled as above.
 
## Week 11: Anomaly Detection and Strategy

Pre-registered anomaly rules across sales, suppliers and stock (`anomaly_rules.md`), recomputed by independent code (`X01` to `X09`) and peer-reviewed across the team (`41/41` checks passing). Submission folder: `week-11/`.

| Area | Rules & Owner | Key Output |
| :---- | :---- | :---- |
| Sales and fill rate | R1–R4 (Salim Bello Muhammad) | 82 rows: July 2020 daily revenue flagged (`₹13.15M/day` vs `₹10.34M` median, `z = 3.85`), 3 product-month `Lead only` items, 0 abnormal cancellation months after Holm correction, 78 fill-rate pairs below 95% (`41` High `<90%`, `37` Medium `90–95%`) |
| Suppliers | P1–P5 (Chandrashekhar Deurghare) | 6 rows: 0 statistical flags across 144 supplier-year tests (`P1–P3`) and `P4–P5`; East China `62.4%` spend share and `15.1%` late rate kept as `Watch` context (`PROCUREMENT SCALE`) |
| Inventory | I1–I5 (Ibrahim Khalil Umar) | 96 rows: 69 pairs with reorder cover below mean lead time (`65` High, `4` Medium), 14 `Known` ledger mismatches (`Q12`), 11 `Watch` forecast-point exceptions, 0 overstock or slow movers (`I0: No flag`), `current_stock` excluded (`I6: Do not use`) |

| Deliverable | Location |
| :---- | :---- |
| Strategy note and 7 cautious recommendations | `week-11/strategy_note.md` |
| Pre-registered anomaly rules and thresholds | `week-11/anomaly_rules.md` |
| Combined flag table (184 rows, peer-reviewed) | `week-11/all_flags_combined.csv` |
| Validation report (41 checks: 14 sales/fill, 10 supplier, 8 inventory, 9 cross-checks) | `week-11/validation_report_week11.csv` |
| Sprint notes | `week-11/sprint_notes_week11.md` |
| Work folders (`w11_1_sales_fill/`, `w11_2_supplier/`, `w11_3_inventory/`) | `week-11/` |

| Flags by | Reviewed by | Status |
| :---- | :---- | :---- |
| Salim Bello Muhammad (sales and fill rate) | Chandrashekhar Deurghare | Reviewed and agreed |
| Chandrashekhar Deurghare (suppliers) | Ibrahim Khalil Umar | Reviewed and agreed |
| Ibrahim Khalil Umar (inventory) | Salim Bello Muhammad | Reviewed and agreed |
 
---
 
## Week 12: Final Delivery

The final package: the executive summary, the final presentation in three sections (sales and fill rate, suppliers, inventory), the limits page and the final validation sweep. Start with `week-12/executive_summary.md`.

| Owner | Deliverable | Location |
| :---- | :---- | :---- |
| Salim | One-page executive summary with the 7 recommendations | `week-12/executive_summary.md` |
| Salim | Presentation, sales, cancellations and fill-rate section (PDF) | `week-12/Salim_final_presentation.pdf` |
| Chandrashekhar | Week 12 overview and handover | `week-12/README_w12_chandrashekhar.md` |
| Chandrashekhar | Supplier summary (lead-time seasonality and East China what-if) | `week-12/supplier_summery.md` |
| Chandrashekhar | Presentation, suppliers section (PDF and PowerPoint) | `week-12/week-12_Chandrashekhar_Suppliers_Section.pdf`, `week-12/week-12_Chandrashekhar_Suppliers_Section.pptx` |
| Ibrahim | Week 12 overview (sweep result, inventory section, limits page) | `week-12/README_w12_ibrahim.md` |
| Ibrahim | Limits and assumptions page | `week-12/limits_and_assumptions.md` |
| Ibrahim | Presentation, inventory section and limits slide (PowerPoint) | `week-12/W12_Ibrahim_Inventory_Section.pptx` |
| Ibrahim | Final validation sweep: script and result | `week-12/final_validation_sweep.py`, `week-12/validation_sweep_week12.csv` |
| All | Week 12 folder guide and sprint notes | `week-12/README.md`, `week-12/sprint_notes_week12.md` |

---

## How to run
 
Clone the repository and open any notebook (for example `week-05/05_deep_dive_analysis.ipynb`), then run all cells. Each notebook finds the data it needs inside the repository: the corrected merged files in `week-02/reports/week_02/merged`, the raw `customers.csv` in `raw_data` (Q5) and the Week 3 baseline in `week-03/kpi_outputs` (Q1). Each writes its outputs, charts and a validation report next to itself, and every check passes. Week 6 to 9 notebooks also cope with other folder layouts with no setup.
 
**Dashboard:** open `week-10/Executive_Supplier_Inventory_Dashboard.pbix` in Power BI Desktop (Windows), set the `DataFolder` parameter to `week-02/reports/week_02/merged` (or update the data source path to that folder), then click **Home → Refresh**.

**Week 12 validation sweep:** run `python week-12/final_validation_sweep.py` from inside the repository (or pass the repository root). It exits with an error on any failing check; the last result is in `week-12/validation_sweep_week12.csv`.

**Week 11 scripts:** set `DATA_DIR` to the Week 10 data pack's `data` folder (about 26 MB, not stored in the repository) and run each `anomaly_analysis.py` from inside its own folder (`w11_1_sales_fill/`, `w11_2_supplier/`, `w11_3_inventory/`).

## Tools used

| Area | Tools |
| :---- | :---- |
| Analysis | Python 3, pandas, NumPy, SciPy |
| Workflow | Jupyter Notebook |
| Charts and BI | matplotlib, Power BI Desktop |
| Collaboration | GitHub |

---

## Repository structure
 
```
├── assets/                         # README banner and project-complete graphic
├── processed_data/                 # Cleaned tables
├── raw_data/                       # Original source tables
├── week-01/                        # Profiling notebook and report, data dictionary draft, KPI proposal
├── week-02/                        # Cleaning and integration notebook, validation reports, corrected merged datasets
│   └── reports/week_02/merged/     # Authoritative merged datasets
├── week-03/                        # KPI notebook, KPI report, locked analysis questions
│   ├── kpi_outputs/                # KPI result tables
│   └── README_how_to_run.md
├── week-04/                        # Deep dive
│   ├── 04_deep_dive_analysis.ipynb # All four questions, 37 checks
│   ├── analysis_charts/  analysis_outputs/  validation_report_week04.csv
│   ├── standalone_question_reports/  # q1_revenue_drift, q2_regional_concentration, q10_stock_scale
│   ├── Corrections_Log.md
│   ├── sprint_notes_week04.md
│   ├── README_how_to_run.md
│   └── week4_findings_summary.md
├── week-05/                        # Deep dive (Q3, Q5, Q6, Q7, Q11, Q12)
│   ├── 05_deep_dive_analysis.ipynb   # Master notebook: re-runs all six, 25 checks, combined validation
│   ├── standalone_question_reports/  # q3_cancellation_concentration, q5_customer_lifetime_value, q6_margin_concentration,
│   │                                 # q7_lead_time_seasonality, q11_stock_scale_gate, q12_ledger_mismatches
│   ├── validation_report_week05.csv  # 167 checks
│   ├── validation_report_week05_master.csv  # 25 checks of the master notebook
│   ├── Corrections_Log_week05.md
│   ├── sprint_notes_week05.md
│   ├── README_how_to_run.md
│   └── week5_findings_summary.md
├── week-06/                        # Phase 2 close
│   ├── standalone_question_reports/  # q4_payment_followup, phase2_coverage, q13_customer_master_dates, stock_kpis_and_q11_rerun (each: notebook, report, outputs, charts, validation)
│   ├── validation_report_week06.csv  # 134 checks
│   ├── stock_scale_note.md
│   ├── corrections_log_week06.md
│   ├── sprint_notes_week06.md
│   ├── readme_how_to_run.md
│   └── week6_findings_summary.md
├── week-07/                        # Phase 3 start
│   ├── 07_deep_dive_analysis.ipynb   # Master notebook: re-runs all four, combined validation and cross-checks
│   ├── standalone_question_reports/  # w71_forecast_baseline, w72_customer_behaviour, w73_priority_pack, w74_lead_time_variation (each: notebook, report, outputs, charts, validation)
│   ├── validation_report_week07.csv  # 113 rows: 105 notebook checks and 8 cross-checks
│   ├── data_dictionary_week07.md / .csv
│   ├── corrections_log_week07.md
│   ├── sprint_notes_week07.md
│   ├── week7_findings_summary.md
│   └── README.md
├── week-08/                        # Phase 3 middle
│   ├── 08_deep_dive_analysis.ipynb   # Master notebook: re-runs all four, combined validation
│   ├── standalone_question_reports/  # w81_supplier_reliability, w82_supplier_risk, w83_stockout_reorder, w84_customer_segments (each: notebook, report, outputs, charts, validation)
│   ├── validation_report_week08.csv  # 120 checks
│   ├── data_dictionary_week08.md / .csv
│   ├── corrections/  corrections_log_week08.md
│   ├── sprint_notes_week08.md
│   ├── analysis_questions_week08.md
│   ├── week8_findings_summary.md
│   └── README.md
├── week-09/                        # Phase 3 close
│   ├── 09_deep_dive_analysis.ipynb   # Master: re-runs all four, combined validation
│   ├── standalone_question_reports/  # w91_phase3_closeout, w9_2_lead_time_seasonality, w93_forecast_reorder, w9_4_reorder_cost_scenarios (each: notebook, report, outputs, charts, validation)
│   ├── section_notebook/             # W9-2, W9-3 and W9-4 sections
│   ├── validation_report_week09.csv  # combined checks
│   ├── data_dictionary_week09.md / .csv
│   ├── phase3_summary.md
│   ├── kpi_shortlist.md
│   ├── analysis_questions_week09.md
│   ├── sprint_notes_week09.md  corrections_log_week09.md
│   └── README.md
├── week-10/                                         # BI dashboards and KPI framework
│   ├── dashboards/                                  # Dashboard export (PDF) and page images
│   ├── Executive_Supplier_Inventory_Dashboard.pbix  # Power BI file
│   ├── KPI_framework.md
│   ├── README.md
│   └── dashboard_checks.csv                         # Checks D01 to D12
│ 
├── week-11/                                         # Anomaly detection and strategy recommendations
│   ├── w11_1_sales_fill/                            # Sales & fill-rate anomalies (R1–R4)
│   ├── w11_2_supplier/                              # Supplier anomalies (P1–P5)
│   ├── w11_3_inventory/                             # Inventory anomalies (I1–I5)
│   ├── README.md
│   ├── all_flags_combined.csv                       # 184 peer-reviewed rows
│   ├── anomaly_rules.md
│   ├── sprint_notes_week11.md
│   ├── strategy_note.md
│   └── validation_report_week11.csv                 # 41 checks (including X01–X09 cross-checks)
├── week-12/                                         # Final delivery
│   ├── README.md  sprint_notes_week12.md  executive_summary.md  Salim_final_presentation.pdf
│   ├── README_w12_chandrashekhar.md  supplier_summery.md
│   ├── week-12_Chandrashekhar_Suppliers_Section.pdf  .pptx
│   ├── README_w12_ibrahim.md  limits_and_assumptions.md  W12_Ibrahim_Inventory_Section.pptx
│   └── final_validation_sweep.py  validation_sweep_week12.csv
└── README.md
```

---
 
## Documented limits
 
The dataset is supplied with the programme and cannot be clarified, so these are stated as limits rather than questions.
 
1. **Pricing:** one price list, so a price effect cannot be measured.
2. **Cancellations:** no reason field, and cancelled orders carry a delivery date.
3. **Stock scale (Q10):** purchase receipts are about 18.1 times units sold and nothing explains why; PO lines are 20 to 300 units against sales lines of 1 to 20. The sales scale is the working reference and every stock result is labelled as resting on it (`week-06/stock_scale_note.md`).
4. **Ledger:** adjustment quantities are stored unsigned (5 to 50) and half reduce the balance; the sign is visible only in `running_balance`. The 14 ledger versus `inventory_master` mismatches are explained by the master being behind the ledger by its last one or two movements.
5. **Customer master:** dates and `total_purchase_value` do not agree with the order history (Q13), so tenure, recency and value come from the order lines (2019 to 2024 only).
6. **Costs:** the data holds no holding or ordering cost; cost scenarios use stated assumptions.
 
---
 
## Carried forward
 
- Ask the business for holding cost, ordering cost and a service target before choosing a reorder policy; quote the fill-rate gap as an upper bound with the stock-cost trade-off beside it.
- Price and quality data would let supplier risk mean more than timing.
- Q6 margin-concentration redo (W7-3 now carries the correct 30-product margin table).
- Week 4 notebook section 4.4: change "8%" to "about 6% (10 of 180)".
- W8-2 supplier risk still waits for review by another team member.
- Merge `week-09/analysis_questions_week09.md` into `week-03/analysis_questions_locked.md`.
- Re-test the Q5 industry-segment lead and the Q3 2024 cancellation uptick when more data is available.
 
---
 <br>

<div align="center">

<img src="assets/project_complete.png" alt="Project complete: 12 weeks, one complete analytics project" width="460">

### CadetX Virtual Work Experience · Heavy Supplier, Inventory & Warehouse Analytics

**Salim Bello Muhammad** · **Chandrashekhar Deurghare** · **Ibrahim Khalil Umar**

*Thank you* 🙏

</div>
