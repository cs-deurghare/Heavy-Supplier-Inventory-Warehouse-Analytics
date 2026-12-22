# Executive Summary: Heavy Supplier, Inventory and Warehouse Analytics

**Team:** Salim Bello Muhammad, Chandrashekhar Deurghare, Ibrahim Khalil Umar. **Programme:** CadetX Virtual Work Experience, 12 weeks.

## The question

Where does the business lose service, tie up stock, or carry supply risk, and what should it do about it?

## The data

Twelve transactional tables (branches, customers, products, suppliers, sales and purchase orders, invoices, payments, stock ledger, inventory master) merged, cleaned and validated in Weeks 1 to 3. Sales run from 2019 to 2025: 20,000 orders, 18,033 delivered, net revenue ₹22.96B, cancellations 9.84% of orders.

## What we found

1. **Sales and suppliers are steady.** After correction for testing many series at once, only July 2020 revenue stands out (₹13.15M a day against a ₹10.34M median). No supplier, supplier-year or region differs.
2. **Stock protection is the weak spot.** Fill rate is 93.8% under the existing reorder levels. 78 of 180 product-branch pairs fill less than 95% of demand and 41 fill less than 90%. In 69 pairs the reorder level covers fewer days of demand than the supplier's lead time.
3. **A lead-time-aware reorder point closes the gap in simulation.** Fill rate rises to 99.3% at about 25.6% more average stock value. Annual cost falls from about ₹129M to about ₹112M, on assumed cost inputs.
4. **Supply is concentrated.** East China holds 62.4% of purchase spend (HHI 0.125). This is a planning risk, not a verdict on any supplier. On-time delivery is 84.9% and purchase-order cancellation 9.88%.
5. **Stock turns at 6.93 times a year**, median cover is 52.6 days and stock is worth ₹397.1M. We found no overstock and no slow movers.

## What we recommend

| # | Action | Confidence |
|---|---|---|
| 1 | Review reorder levels for the 78 pairs below 95%, the 41 below 90% first, so they cover demand over lead time | Medium |
| 2 | Keep a fixed 95% reorder point; do not adopt a forecast-linked one | Medium |
| 3 | Treat East China concentration as a planning risk and ask about substitutes | Medium |
| 4 | Open no supplier-specific follow-ups and rank no suppliers | High |
| 5 | Ask the business what happened in July 2020 | Low |
| 6 | Obtain holding cost, ordering cost and a service target before choosing a policy | High |
| 7 | Correct the 14 master stock balances that disagree with the ledger | High |

## What we do not claim

- No policy is optimal and no supplier is ranked or called worse than another.
- Policy results are simulations on 2023 to 2025 and use the WORKING SCALE (Q10 unresolved). Purchase results use the PROCUREMENT SCALE.
- Costs are assumed, not audited. Recorded `current_stock` cannot be used.
- An anomaly is a flag to review, not a finding.

## Where to look

Start with `week-11/strategy_note.md`, then the dashboard in `week-10/`. The scale and cost limits are stated in `week-11/strategy_note.md` and apply to every figure here.
