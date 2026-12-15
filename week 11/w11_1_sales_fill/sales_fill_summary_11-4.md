# Sales and fill-rate anomalies: summary (Salim, Week 11)

Covers the sales and fill-rate part of Week 11 only; supplier and stock anomalies are Chandrashekhar's and Ibrahim's.

## What we found

1. **Sales are steady; one month stands out.** Of 72 months, one is flagged: **July 2020** at ₹13.15M of delivered revenue a day against a median of ₹10.34M (robust z 3.85; 312 orders against a median of 248.5). The data has no price, promotion or reason field, so the cause cannot be found here. Treat it as a month to ask the business about, not as a trend.
2. **No month has unusual cancellation.** Overall cancellation is 9.84%. June 2023 (15.9%) and July 2023 (4.3%) look odd on raw tests (p = 0.002 and 0.001) but do not survive Holm correction across 72 months (adjusted p = 0.14 and 0.08). Not established.
3. **Product-months:** 3 of 2,160 are flagged (P003 Aug 2020, P005 May 2020, P013 Aug 2020), all just above the cut-off. Leads only.
4. **Fill rate is the real exception.** Under the existing reorder levels **78 of 180 product-branch pairs fill less than 95% of demand, and 41 of those fill less than 90%**. The worst: P027 Seals at CHN001 (70.9%), P020 Pins & Bushes at PUN001 (77.0%), P029 Sensors at CHN001 (78.8%). Sensors (5 of 6 pairs) and Seals (8 of 12) have the highest shares below 95%, but categories do not differ significantly (chi-square p = 0.70), so we do not single out a category as the cause.
5. **A demand-based reorder point removes every shortfall in the test:** no pair is below 95% under the lead-time-aware trigger, at about 25.6% more average stock value. This comes from the simulation (WORKING SCALE).

## Recommendations (for the team to confirm)

- Ask the business what happened in July 2020 before reading anything into it.
- Review the reorder levels of the 41 pairs below 90% first, then the other 37; compare each against the demand-based level in `flag_table_salim.csv`.
- Before changing any level, get holding cost, ordering cost and a service target from the business; the data has none, so no policy is called cost-optimal.
- Keep watching cancellation; no month is established as abnormal, so no action is recommended.

## Limits

- Stock and fill-rate results rest on the sales-scale assumption (Q10 unresolved) and come from a simulation tested out of sample (reorder points fitted on 2019 to 2022, tested on 2023 to 2025).
- Statistical flags can be chance: with 72 months and 2,160 product-months tested, a few flags would be expected from noise alone.
- Flags were recomputed by independent code (`../validation_report_week11.csv`) and reviewed and agreed by the team.
