# Limits and assumptions (task 12-4, limits page)

Every stock and cost figure in this project carries one of these limits. Quote a figure only with its label.

| # | Limit | What it means for the findings |
| :---- | :---- | :---- |
| 1 | **Stock scale (Q10 unresolved).** Purchase receipts are 18.1 times units sold and nothing in the data explains it (PO lines 20 to 300 units, sales lines 1 to 20). The sales scale is the working reference. | Every stock result is labelled WORKING SCALE. Recorded `current_stock` is unusable and is not used. Purchase spend is labelled PROCUREMENT SCALE. |
| 2 | **Costs are assumed.** The data holds no holding, ordering or stockout cost. The scenarios use holding 20% of stock value a year, Rs 10,000 an order and a lost sale costing its margin. | ₹129M against about ₹112M a year is a scenario, not an audited saving. It holds unless holding costs more than about 25% to 48% of stock value. Ordering cost has almost no effect. |
| 3 | **One back-test.** Parameters were fitted on 2019 to 2022 and tested on 2023 to 2025, on a very regular history (no trend, no seasonality). | The 93.8% to 99.3% fill gain is a simulation, not proof of a live change. Lost sales are assumed, with no backorders. |
| 4 | **Ledger.** Adjustment quantities are stored unsigned (5 to 50); half reduce the balance and the sign is visible only in `running_balance`. The 14 mismatches with `inventory_master` are the master lagging the ledger by its last one or two movements. | Balances are taken from the ledger. The 14 master balances should be corrected. |
| 5 | **No ranking, no "optimal".** Suppliers cannot be separated on timing, cancellation or share, and the risk ranking is not stable. No reorder policy is the lowest cost in every cost scenario. | Anomalies are flags to review. Policies are compared, never called optimal. |
| 6 | **Missing data.** No capacity, staffing, price or supplier-quality data. Customer master dates and total purchase value do not agree with the orders (Q13). | No throughput, price-effect, churn or lifetime claims. |

## Open items carried forward

- Ask the business for holding cost, ordering cost and a service target before choosing a reorder policy.
- Correct the 14 master balances to match the ledger.
- Price and quality data would let supplier risk mean more than timing.
- Re-test the Q5 industry-segment lead and the Q3 2024 cancellation uptick when more data is available.
