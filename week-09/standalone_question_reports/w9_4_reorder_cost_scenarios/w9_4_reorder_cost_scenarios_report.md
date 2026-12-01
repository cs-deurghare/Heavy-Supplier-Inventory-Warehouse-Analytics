# W9-4 Reorder cost scenarios: existing, mean-lead and lead-time-aware policies under assumed costs

**Question.** The Week 8 back-test showed that lead-time-aware reorder points fill more demand than the existing levels, for more stock. The data holds no holding or ordering cost. How do the policies compare under a grid of assumed costs, and at what cost would each break even against the existing levels?
**Owner:** Ibrahim Khalil Umar · **Week 9, W9-4** · **Notebook:** `w9_4_reorder_cost_scenarios.ipynb` (30 of 30 checks pass)

> **The costs are assumptions, not estimates, and every stock figure rests on one more: that the sales scale is the right reference for stock.** "Sales scale assumed (Q10 unresolved); results rest on this assumption." No policy is called optimal: a policy is only "lowest under the assumed costs".

## Answer

**Under the illustrative base case (holding 20% of stock value a year, Rs 10,000 per order, a lost sale costing its list-price margin) every demand-based policy costs less than the existing levels: about Rs 110M to 112M a year against Rs 129M, in all 500 simulated paths. The saving survives unless holding is assumed to cost more than 25% to 48% of stock value a year, or a lost sale is valued at less than 42% to 81% of its margin. Ordering cost hardly matters. Which demand-based policy is lowest changes with the assumed costs and the margins between them are small, so no single policy is supported.**

| Policy (2023-2025 back-test, fitted on 2019-2022) | Avg stock value | Orders a year | Lost margin a year | Annual cost at base case | Fill rate |
|---|---:|---:|---:|---:|---:|
| A existing | ₹397.1M | 724 | ₹42.6M | **₹129.3M** | 93.8% |
| B 95% (mean-lead) | ₹474.4M | 781 | ₹7.3M | **₹110.0M** | 98.9% |
| B-LT 90% (lead-time-aware) | ₹466.7M | 779 | ₹8.4M | **₹109.5M** | 98.8% |
| B-LT 95% | ₹498.8M | 785 | ₹4.7M | **₹112.3M** | 99.3% |
| B-LT 99% | ₹560.5M | 790 | ₹1.5M | **₹121.5M** | 99.8% |

Annual cost = holding rate x average stock value + order cost x orders + multiplier x lost margin. At the base case the three demand-based policies B 95%, B-LT 90% and B-LT 95% are within 3% of each other (109.5 to 112.3); the cheapest of them is 0.4% below the next.

## Break-even against the existing levels (other assumptions at the base case)

| Policy | Breaks even at a holding rate of | 95% interval (pairs) | Ordering cost per order of | Lost-sale value of | 95% interval (pairs) |
|---|---:|---|---:|---:|---|
| B 95% (mean-lead) | 45.0% a year | 37.3 to 52.6 | ₹347,000 | 0.45 x margin | 0.39 to 0.55 |
| B-LT 90% | 48.4% | 40.3 to 56.7 | ₹366,000 | 0.42 x margin | 0.36 to 0.51 |
| B-LT 95% | 36.7% | 30.1 to 43.2 | ₹288,000 | 0.55 x margin | 0.47 to 0.67 |
| B-LT 99% | 24.8% | 20.0 to 29.6 | ₹128,000 | 0.81 x margin | 0.68 to 1.00 |

How to read a row: B-LT 95% costs less than the existing levels as long as holding costs less than 36.7% of stock value a year (and ordering less than ₹288,000 an order, and a lost sale is worth more than 0.55 of its margin). Intervals are a bootstrap over the 180 pairs (5,000 resamples, seed 42); the spread over the 500 lead-time paths is narrower (for B-LT 95%, 33.0% to 40.6%). **The higher service levels have the nearest break-evens:** B-LT 99% stops being cheaper than the existing levels at a holding rate of about 25%, close to the 20% base.

## What the grid says

- **The existing levels win only when stockouts are cheap or holding is dear.** Across the 320 grid cells (8 holding rates x 8 ordering costs x 5 multipliers) the existing levels are lowest in 111: every cell where a lost sale costs nothing, most cells where it costs half its margin and holding is 25% or more, and the 50% holding row at a multiplier of 1.
- **The lowest demand-based policy moves.** B-LT 90% is lowest in 118 cells, B-LT 95% in 41, B-LT 99% in 27 and B 95% in 23. Higher holding costs favour lower service levels; higher lost-sale values favour higher ones. In half of all cells the lowest policy is less than 0.7% below the second lowest, so these are near ties, not wins.
- **Ordering cost has almost no effect.** The demand-based policies place 55 to 66 more orders a year than the existing levels; at Rs 10,000 an order that is under Rs 1M, against a lost-margin saving of Rs 34M to 41M. The cheapest policy changes for only a few cells between Rs 0 and Rs 250,000 per order.
- **Not every pair gains.** At the base case B-LT 95% costs less than the existing levels for 111 of 180 pairs, B-LT 90% for 133, B 95% for 125 and B-LT 99% for 87. The existing levels are the cheapest of the five for 43 pairs (`w94_pair_costs_base.csv`).

## How the analysis was done

- **Same simulation as Week 8**, reproduced exactly (checks against the Week 8 fill, stock value and order counts): parameters fitted on 2019 to 2022, judged on 2023 to 2025 (744 days); daily review, lost sales, 60-day warm-up, order lead times drawn from the pair's received purchase-order lines; 500 paths, seed 42, common draws for every policy.
- **Three simulated quantities per policy and path:** average stock value at list cost (average on-hand per pair x unit cost), replenishment orders a year, and lost list-price margin a year (units not sold x (unit price - unit cost)). The list price is the price on every delivered sales line.
- **Cost model:** the three are priced by an assumed holding rate, an assumed cost per order and an assumed lost-sale multiplier, on the grid described in `data_dictionary_week09.md`. Costs are before GST.
- **Break-even:** the value of one assumption that equates a policy's annual cost with the existing levels' (checked: cost difference is zero at each break-even). Pair bootstrap: 5,000 resamples of the 180 pairs' mean components, seed 42.
- **Checks:** 30, including the vectorised simulator matched to a plain day-by-day loop on five pairs for two policies, every grid cost re-added from its components, monotonicity of cost in each assumption, and no results table calling a policy optimal.

## Data limits

- **No cost data.** Holding, ordering and lost-sale costs are assumed values. The break-evens say how wrong the assumptions would have to be to change the conclusion, not what the costs are.
- **The scale is an assumption.** Stock value and lost margin are on the sales scale; if a corrected purchase scale were confirmed, every rupee figure would change (`week-06/stock_scale_note.md`).
- **Lost sales at list-price margin.** The data records no backorders and no discounts; realised prices equal list prices, so the margin is the list margin. Goodwill is represented only by the multiplier.
- **One demand history and one split.** A short, very regular history; results are not forecasts.
- **Costs applied to averages.** Holding cost is charged on average on-hand stock at list cost, not on purchase price paid (which averages 1.06 times list cost).

## Recommendation

1. Present the policies as a **cost-sensitivity table**, not a ranking: quote the base-case costs with the break-even holding rate beside each, under the assumed-cost and sales-scale sentences.
2. Take the demand-based family forward (all four are cheaper than the existing levels across most of the grid), and choose the service level only once holding cost and the value of a lost sale are estimated; B-LT 99% is the most sensitive to a high holding cost.
3. Ask for an estimate of the holding rate, the cost of placing an order and the value of a lost sale: these three numbers would turn the grid into a single comparison.

## Files

| File | Contents |
|---|---|
| `w9_4_reorder_cost_scenarios.ipynb` | The analysis, with every check |
| `validation_report_week09_w9_4.csv` | 30 pass/fail checks |
| `w94_outputs/` | 6 tables: policy components, the 1,600-row cost grid, lowest-cost map, break-even against the existing levels, pairwise break-even, pair costs at the base case |
| `w94_charts/` | 3 charts: base-case cost and break-even holding rates, lowest-cost map, stock against lost margin |
