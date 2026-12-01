# Data dictionary update, Week 9: cost fields and assumed cost parameters

**Owner:** Ibrahim Khalil Umar · **Task:** W9-4 · **Full column list:** `data_dictionary_week09.csv` (199 columns: the Week 8 dictionary plus the assumed cost parameters; 10 rows updated or added, marked `updated_in = week-09`)

Usability labels: **Usable**, **Usable with caution** (read the note), **Unusable**, **Not tested**, **Not available**, **Not flagged**. Earlier updates (customer fields, stock-scale label, capacity data in `week-07/`; supplier fields in `week-08/`) carry over unchanged.

## Cost and price fields

| Field | Verdict | What the data shows |
|---|---|---|
| `unit_cost`, `unit_price` (inventory, sales lines) | **Usable** | One standard value per product, identical on every delivered sales line: no discounts or price changes are recorded, so the realised price is the list price. Margin on price 17% to 46% across the 180 pairs (markup on cost 21% to 85%). W9-4 values lost sales at this list-price margin |
| `unit_cost` (purchase-order lines) | Usable with caution | The price paid: 5,306 distinct values for the same product, on average 1.06 times the list cost (0.73 to 1.66), never equal to the list cost. Not used as the stock cost basis |
| `stock_value_cost` | **Unusable** | Recorded stock is on the unresolved scale (about 350 times `max_stock`). W9-4 uses simulated average on-hand at list cost, on the sales scale assumed |
| `gst_rate` | Not tested | Values 18 and 28; cost scenarios are before GST |

## Assumed cost parameters (not in the data)

The data holds no holding cost, ordering cost or stockout penalty. W9-4 therefore uses a grid of **assumed** values, recorded in the dictionary under the file "ASSUMED parameters (not in the data)" so they cannot be mistaken for data:

| Parameter | Meaning | Grid | Illustrative base |
|---|---|---|---|
| `holding_rate` | Holding cost as a share of stock value per year | 5, 10, 15, 20, 25, 30, 40, 50% | 20% |
| `order_cost` | Cost of one replenishment order, rupees | 0, 1,000, 5,000, 10,000, 25,000, 50,000, 100,000, 250,000 | 10,000 |
| `lost_margin_multiplier` | Times the lost margin a lost sale costs (0 = free, 1 = margin only, above 1 adds goodwill) | 0, 0.5, 1, 1.5, 2 | 1 |

The base case is a reference point on the grid, not an estimate.

## Still missing for a cost-based policy

| Missing | Effect |
|---|---|
| Holding cost (capital, storage, handling, obsolescence) | No holding rate can be measured; the grid is assumed |
| Cost of placing an order (staff time, freight, minimum order quantities) | No ordering cost can be measured; the grid is assumed |
| Goodwill or penalty cost of a lost sale; whether lost sales are backordered | Lost sales are assumed to be lost for good, at list-price margin times a multiplier |
| Purchase scale (receipts are 18.1 times sales) | Every stock figure carries the sales-scale label; ₹ results would change with the scale |

Until these exist, no policy can be called cost-optimal. The scenarios show where each policy would break even, not which is best.
