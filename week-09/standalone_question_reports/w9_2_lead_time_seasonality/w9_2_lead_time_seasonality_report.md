# W9-2: Supplier Lead-Time Seasonality & Region Failure What-If

## 1. Executive Summary
- **Procurement Scale:** This analysis covers **21,630** received purchase orders across **8** suppliers (`SUP0001`–`SUP0008`), representing **397.60B** total PO spend (incl. GST; reference benchmarks: 397.60B incl. GST and 312.03B before-GST).
- **No Monthly Seasonality in Supplier Lead Time or Delay:** Order month has no statistically significant effect on actual lead time or delivery delay across received POs (Holm-adjusted Kruskal-Wallis $p$ values between **0.19** and **1.00**; 5,000-resample permutation $p$ between **0.019** and **0.953** with `SEED = 42`).
- **SUP0008 Multiple-Testing Note:** `SUP0008`'s raw $p$ of **0.017** does not survive multiple-testing correction (**Holm 0.87**).
- **Minimal Month-to-Month Spread:** Observed spread between highest and lowest monthly mean lead times within any supplier is **0.23 to 0.58 days** (mean **0.40 days**).
- **Region Failure What-If (Scenario Only — Not a Forecast):** If `East China` (baseline spend **248.00B** incl. GST, 62.4% of spend) experiences an outage and its spend is reallocated proportionally across active regions, spend on each remaining region increases by **165.76%** while total spend remains conserved (**397.60B** incl. GST).

## 2. Supplier-by-Month Seasonality Results
| Supplier ID | Supplier Name | Received POs | Month Spread (Days) | Perm p (5,000) | Holm p |
| :--- | :--- | :---: | :---: | :---: | :---: |
| SUP0001 | Shenzhen OEM Supplies | 2,653 | 0.34 | 0.650 | 1.00 |
| SUP0002 | Guangzhou Local Vendor Supplies | 2,635 | 0.40 | 0.400 | 1.00 |
| SUP0003 | Shanghai Distributor Supplies | 2,723 | 0.43 | 0.300 | 1.00 |
| SUP0004 | Ningbo Distributor Supplies | 2,664 | 0.23 | 0.953 | 1.00 |
| SUP0005 | Tianjin OEM Supplies | 2,754 | 0.43 | 0.199 | 0.19 |
| SUP0006 | Qingdao Distributor Supplies | 2,752 | 0.27 | 0.894 | 1.00 |
| SUP0007 | Suzhou Local Vendor Supplies | 2,727 | 0.52 | 0.067 | 0.87 |
| SUP0008 | Hangzhou OEM Supplies | 2,722 | 0.58 | 0.019 | 0.87 |

## 3. Region Failure What-If Scenario (Scenario Only — Not a Forecast)
| Supplier Region | Baseline Spend (incl. GST, B) | Baseline Share | Scenario Spend (incl. GST, B) | New Share | Change (%) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| East China | 248.00 | 62.4% | 0.00 | 0.0% | -100.00% |
| South China | 98.31 | 24.7% | 261.28 | 65.7% | +165.76% |
| North China | 51.29 | 12.9% | 136.32 | 34.3% | +165.76% |
