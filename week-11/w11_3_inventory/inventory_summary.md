# Stock anomalies: summary (Ibrahim's part, Week 11)

All results are on the WORKING SCALE (sales scale assumed, Q10 unresolved). Recorded `current_stock` is not used: it averages about 107,000 units against reorder levels near 65 and gives 38,272 days of cover.

## What we found

1. **The reorder level is too low for 69 of 180 pairs.** For these pairs the reorder level covers fewer days of demand than the supplier's lead time (median cover 20.4 days across all pairs against a median lead time of 17.4 days; the 69 sit below their own pair's lead time). **65 of the 78 pairs that fill less than 95% are in this group**; 4 more are in it but still reach 95%. The other 13 below-95% pairs fail for reasons this rule does not capture.
2. **No overstock and no slow movers.** No pair has unusually high stock cover or unusually low or high demand (robust z 3.5). This agrees with Week 6: no fast or slow movers.
3. **Ledger mismatches:** the 14 known pairs (Q12) still show; they are explained by the master being behind the ledger by one or two movements.
4. **Forecast-linked reorder is no improvement.** In 11 pairs the 30-day forecast point fills more than 1 point less than the fixed 95% point, in line with W9-3: demand has no trend to follow.
5. **Where it concentrates:** Undercarriage (10 pairs), Hydraulic (9), Engine (9), Seals (7) and Sensors (5) hold most of the 69, though categories do not differ significantly in share below 95% (p = 0.70).

## Recommendations (for the team to confirm)

- Raise the reorder level of the 65 high-severity pairs to at least the demand over their lead time, starting with the 41 below 90% fill (see the sales and fill-rate summary), and check the effect in a simulation before changing live levels.
- Keep the fixed 95% reorder point; do not adopt a forecast-linked point (W9-3).
- Costs: the data has no holding or ordering cost, so no policy is called cost-optimal; the Week 9 saving (about ₹129M against about ₹112M a year) rests on assumed costs.
- Fix the 14 master balances to match the ledger.

## Limits

- Stock position comes from the simulation, not from recorded stock.
- Reorder cover uses average daily demand 2019 to 2024 and each pair's mean supplier lead time; it ignores variation.
- Flags were recomputed by independent code and reviewed and agreed by the team.
