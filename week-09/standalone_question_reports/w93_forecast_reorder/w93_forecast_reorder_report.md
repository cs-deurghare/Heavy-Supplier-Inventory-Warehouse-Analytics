# W9-3 Does a forecast-linked reorder trigger beat the Week 8 reorder point?

**Question.** W8-3 fitted a lead-time-aware reorder point once, on 2019 to 2022, and kept it fixed through 2023 to 2025. If the point is instead re-computed every day from a forecast of demand over the lead time, does it do better than the fixed point and than the existing reorder levels?

> **Every stock figure rests on one assumption: that the sales scale is the right reference for stock.** "WORKING SCALE - sales scale assumed (Q10 unresolved); results rest on this assumption." There are no holding or ordering cost data, so no policy is called optimal.

## Answer

**No. A forecast-linked trigger does not beat the fixed Week 8 point, and it is far better than the existing levels only because the Week 8 formula is. Re-computing the point daily from all earlier days fills 99.29% of demand, the same as the fixed point (99.29%; difference +0.003 points, 95% range -0.07 to +0.08), for 0.3% less stock. Forecasts that use only the last 365, 90 or 30 days do no better and the shorter ones do worse: at the same average stock they fill 0.03, 0.26 and 0.36 points less than a fixed point. Against the existing levels (93.8% fill, 78 pairs below 95%) every version of the formula, fixed or forecast-linked, fills about 5.3 to 5.5 points more in all 500 paths, for 25% to 39% more stock.** The reason is in the data: demand has no trend or seasonality that a forecast could follow, so the best forecast is the long-run average the fixed point already uses.

| Policy (lead-time-aware 95%, tested 2023-2025) | Fill rate | 95% range over 500 paths | Pairs below 95% | Stockouts per pair a year | Avg stock value | Stock vs existing | Orders a year |
|---|---:|---|---:|---:|---:|---:|---:|
| **A** existing levels | 93.8% | 93.5 to 94.2 | 78 | 4.26 | ₹397.1M | | 724 |
| **S** fixed point (W8-3) | 99.29% | 99.14 to 99.41 | 0 | 0.54 | ₹498.8M | +25.6% | 785 |
| **F-all** forecast from all earlier days | 99.29% | 99.14 to 99.42 | 0 | 0.54 | ₹497.4M | +25.2% | 785 |
| F-365 (last 365 days) | 99.21% | 99.07 to 99.35 | 0 | 0.59 | ₹495.2M | +24.7% | 788 |
| F-90 (last 90 days) | 99.11% | 98.96 to 99.27 | 0 | 0.68 | ₹506.2M | +27.5% | 784 |
| F-30 (last 30 days) | 99.36% | 99.23 to 99.49 | 0 | 0.47 | ₹551.5M | +38.9% | 776 |

S reproduces the published W8-3 back-test exactly (fill, stock value and orders), and A reproduces 93.8% and the 78 pairs; both are checks in the notebook.

## What the tests say

| Claim | Test | Result |
|---|---|---|
| The forecast-linked trigger beats the fixed point | Same lead-time draws; paired fill difference per path; bootstrap over the 180 pairs (5,000 resamples, seed 42) | **No.** F-all: +0.003 points (-0.07 to +0.08), higher in 53% of paths; pair-level interval -0.02 to +0.02. F-365: -0.08; F-90: -0.18 (pair interval -0.29 to -0.09); F-30: +0.08 (-0.12 to +0.26) but for 10.6% more stock |
| It is better once stock is held equal | Each forecast-linked policy against a fixed point whose service factor gives the same average stock (within 0.03%) | **No.** F-all +0.02 points (pair interval -0.01 to +0.04); F-365 -0.03 (-0.13 to +0.03); **F-90 -0.26 (-0.37 to -0.18); F-30 -0.36 (-0.46 to -0.27)**. The short windows move stock around without filling more |
| The forecast itself is more accurate | Median pair error of demand over the lead time (`h` days), as % of demand, 2023-2025 origins; sign-flip test on 180 paired differences, Holm over four | Fixed mean 44.8%; **F-all 44.8% (p = 0.11)**; F-365 45.5%; F-90 47.4%; F-30 55.2% (all three Holm p = 0.001, worse than the fixed mean) |
| There is a trend or seasonality to follow | Spearman with time and Kruskal-Wallis over 12 months, per pair, 71 complete months; Holm over 180 pairs | Trend: 11 pairs with raw p below 0.05 against 9 expected by chance, **0 after Holm** (smallest 0.067). Seasonality: 5 against 9 expected, **0 after Holm** (smallest 0.69) |
| It beats the existing levels | Paired against A, same draws | Every policy built on the formula fills 5.3 to 5.5 points more in **500 of 500 paths** (pair-level interval about 4.2 to 6.2) |
| The result holds at other service levels | F-all against S at 90% and 99% | 90%: 98.75% against 98.76% (stock ₹465.2M against ₹466.7M); 99%: 99.77% against 99.77% (₹559.5M against ₹560.5M) |

## Reading it

- **The forecast is the same number the fixed point already has.** On the last training day the all-earlier-days forecast equals the W8-3 training mean and SD exactly (a check), so it starts from the same number. Daily demand per pair is count noise around a flat level (a forecast misses demand over a lead time by about 45% whether it uses the fixed mean or all earlier days), so there is nothing for a forecast to track.
- **Short memory adds noise, not information.** A 30-day mean swings with every run of busy or quiet days, and the reorder point swings with it. The result is 10.6% more stock than the fixed point for a fill rate no higher than a fixed point holding the same stock.
- **This confirms W7-1 at pair level.** W7-1 found no trend or seasonality in 40 monthly series; the same holds for the 180 product-branch pairs the simulator uses (0 of 180 after Holm for either test).
- **The gain over the existing levels is the Week 8 result again.** Moving to any version of the lead-time-aware formula lifts fill by about 5.4 points for about 25% more stock; the forecast adds nothing to that. The practical answer to "should the reorder point follow a forecast" is **not on this data**: set the point once (the W8-3 pair table) and revisit it when demand changes.

## How the analysis was done

- **Same simulator as W8-3, with `s` and `S` allowed to change by day.** Daily review; order up to `S` when on hand plus on order is at or below `s`; lost sales; each policy starts full, 60-day warm-up on late-2022 demand, counted over the 744 test days. Order lead times are drawn from the pair's 2023-2025 received purchase-order lines; 500 paths, seed 42, common draws for every policy.
- **Forecast-linked trigger.** `s_t = mean_t x L + 1.645 x sqrt(L x SD_t^2 + mean_t^2 x SDL^2)` and `S_t = s_t + (max_stock - reorder_level)`; `mean_t` and `SD_t` come from the days before `t` only (all earlier days, or the last 365, 90 or 30). `L` and `SDL` are the 2019-2022 lead-time mean and SD, fixed for every policy, so only the demand forecast differs.
- **Stock-matched comparison.** For each forecast-linked policy, the fixed point's service factor is found by bisection so that its average stock equals the forecast-linked policy's (100 paths to search, 500 to report).
- **Forecast accuracy.** Origin `t` from 1 January 2023; forecast demand over days `t+1` to `t+h` (`h` = mean lead time rounded) against actual demand; mean absolute error as % of mean demand over `h` days.
- **Checks (30).** Includes: S and A reproduce the W8-3 summary exactly; the vectorised simulator matches a plain day-by-day loop on five pairs for three policies with time-varying triggers; rolling forecasts equal plain-loop means and SDs; changing every day from `t` onwards leaves the forecast at `t` unchanged (no look-ahead); the all-earlier-days forecast equals the W8-3 training parameters on the last training day; matched stock within 1%; labels on every table; no table calls a policy optimal. The notebook finds the merged data itself (or `CADETX_MERGED`) and the repository root (or `CADETX_REPO`) and asserts that every check passes.

## Data limits

- **The scale is an assumption.** If a corrected purchase scale were confirmed, every rupee figure would be rebuilt (`week-06/stock_scale_note.md`).
- **No holding or ordering cost.** Stock value at cost is a proxy; none of these policies is called cost-optimal. Orders a year are almost identical across policies (776 to 788).
- **Very regular data.** Demand has no trend or seasonality and is regular across years, so a forecast has little to find. On data with a drifting or seasonal level the answer could reverse; it is a statement about this history, not about forecasts in general.
- **One demand history and one split.** Six years; a two-year test; the forecast windows (all, 365, 90, 30) are a small set chosen in advance, not tuned.
- **Lead-time statistics are held fixed.** The lead-time mean and SD are not updated during the test, because lead times differ by supplier (W8-3) and show no month effect (W9-2); a forecast of lead time was not tested.
- **Lost sales, no backorders; lead times drawn independently per order.**

## Recommendation

1. **Keep the fixed W8-3 reorder points** (`w83_pair_reorder_backtest.csv`); a forecast-linked trigger adds complexity and no fill.
2. **If a daily-updated point is wanted for operations, use all earlier days, not a short window.** It matches the fixed point; the 90- and 30-day versions cost fill or stock.
3. **Re-test when demand changes.** Run the same comparison once a year of new data exists, or when a pair shows a trend, using the same bar: fill at equal stock, with the pair-level interval.
4. **Quote it under the sales-scale sentence** and as fill against stock, not as a best policy. The costs of holding and of a stockout (see W9-4) decide how much fill is worth buying.

## Files

| File | Contents |
|---|---|
| `w93_forecast_reorder.ipynb` | The analysis, with every check |
| `validation_report_week09_w93.csv` | 30 pass/fail checks |
| `w93_outputs/` | 8 tables: policy summary, paired against the fixed point, paired against the existing levels, stock-matched comparison, forecast accuracy, demand pattern tests, service-level check, pair results (180 rows) |
| `w93_charts/` | 2 charts: fill against stock with forecast error, same-stock comparison |
