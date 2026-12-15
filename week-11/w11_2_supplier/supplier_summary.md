# Supplier anomalies: summary (Chandrashekhar's part, Week 11)

Data: 24,000 purchase orders (21,630 received, 2,370 cancelled), 8 suppliers, 2019 to 2024. Suppliers appear by ID; none is ranked.

## What we found

1. **No supplier anomaly survives correction.** We tested on-time rate, cancellation and delay for each of 48 supplier-years (8 suppliers by 6 years), and region share of spend for 18 region-years. None is flagged: the smallest adjusted p-value in every test is 1.00, and the largest regional deviation is 1.6 points (cut-off 3). No unit price is an outlier (0 of 155,495 lines). This confirms W8-1 and W9-2: the suppliers behave alike.
2. **Lateness is steady, not a spike.** 84.9% of received POs arrive on time; 15.1% arrive 1 to 7 days late and none later than 7. Cancellation is 9.88%. Mean delay above contract is 0.51 days.
3. **The real exposure is concentration, not a bad supplier.** East China holds 62.4% of purchase spend (PROCUREMENT SCALE). As a scenario only, if it failed, South and North China would each carry 165.8% more spend.

## Recommendations (for the team to confirm)

- Do not open supplier-specific follow-ups on the data: no supplier is established as different.
- Treat East China concentration as a planning risk: ask the business whether South and North China suppliers can take more volume and at what lead time.
- Keep monitoring on-time rate and cancellation by supplier ID each quarter using the same rules; a Holm-adjusted p below 0.05 is the trigger.
- Do not rank suppliers by reliability or risk (Week 8: the ranking is not firm).

## Limits

- Delivery dates in this dataset look planned or generated (W7); lateness reflects that field.
- No price or quality data, so supplier risk means timing only.
- Spend figures are descriptive (PROCUREMENT SCALE, Q10 unresolved).
