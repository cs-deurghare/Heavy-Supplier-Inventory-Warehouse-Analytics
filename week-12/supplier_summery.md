# Supplier Summary — Week 12 Handover (W9-2)

**Team:** Salim Bello Muhammad, Chandrashekhar Deurghare, Ibrahim Khalil Umar. **Programme:** CadetX Virtual Work Experience, 12 weeks.
**Owner:** Chandrashekhar Deurghare (BI Analyst)  
**Scope:** Heavy Supplier, Inventory & Warehouse Analytics — Phase 3 close-out (`W9-2`) & Week 12 repository handover (`12-2` → `12-5`)

## Executive Takeaway

- **No Monthly Seasonality in Lead Time or Delay:** Across **21,630** received purchase orders and **8** suppliers (`SUP0001`–`SUP0008`), order month does not significantly affect actual lead time or delivery delay. Month-to-month mean lead-time spread is **0.23–0.58 days** (mean **0.40 days**), and no supplier survives Holm-Bonferroni correction (Holm-adjusted Kruskal-Wallis $p$: **0.1932–1.0000**; 5,000-resample permutation $p$: **0.0190–0.9530**, `SEED = 42`).
- **Concentration Risk Is a Scenario, Not a Forecast:** Total PO spend is **₹397.60B** incl. GST (**PROCUREMENT SCALE**; before-GST reference benchmark **₹312.03B**). Under an `East China` outage what-if (**₹248.00B**, **62.4%** baseline share), proportional reallocation shifts **+165.76%** spend load to `South China` (**₹98.31B → ₹261.28B**, **65.7%**) and `North China` (**₹51.29B → ₹136.32B**, **34.3%**) while conserving total spend.
- **Handover Readiness:** All 5 `W9-2` validation checks pass, Week 9 owner READMEs are aligned, and `Executive_Supplier_Inventory_Dashboard.pbix` references are standardized ahead of the final `python final_validation_sweep.py` (`0` failing) and `12-5` push to `Main`.

## Key Metrics Snapshot

| Metric | Value | Notes / Scale |
| --- | --- | --- |
| Received POs evaluated | 21,630 | Order-level (`po_id`) aggregation; `W92_01` PASS |
| Suppliers covered | 8 (`SUP0001`–`SUP0008`) | No supplier rankings; `W92_02` PASS |
| Total PO spend (baseline & scenario) | ₹397.60B | PROCUREMENT SCALE (incl. GST); before-GST benchmark ₹312.03B |
| Month-to-month lead spread | 0.23–0.58 days (mean 0.40) | Highest minus lowest monthly mean lead time |
| Holm-adjusted Kruskal-Wallis $p$ | 0.1932–1.0000 | `SUP0008` raw perm $p$ 0.0190 does not survive correction |
| East China baseline share | 62.4% (₹248.00B) | Reallocated proportionally in what-if (`W92_04` PASS) |
| Active region load change | +165.76% | `South China` and `North China` (scenario only) |

## Supplier-by-Month Seasonality Summary

| Supplier ID | Supplier Name | Received POs | Month Spread (Days) | Perm $p$ (5,000) | Holm $p$ |
| --- | --- | ---: | ---: | ---: | ---: |
| SUP0001 | Shenzhen OEM Supplies | 2,653 | 0.34 | 0.650 | 1.00 |
| SUP0002 | Guangzhou Local Vendor Supplies | 2,635 | 0.40 | 0.400 | 1.00 |
| SUP0003 | Shanghai Distributor Supplies | 2,723 | 0.43 | 0.300 | 1.00 |
| SUP0004 | Ningbo Distributor Supplies | 2,664 | 0.23 | 0.953 | 1.00 |
| SUP0005 | Tianjin OEM Supplies | 2,754 | 0.43 | 0.199 | 0.19 |
| SUP0006 | Qingdao Distributor Supplies | 2,752 | 0.27 | 0.894 | 1.00 |
| SUP0007 | Suzhou Local Vendor Supplies | 2,727 | 0.52 | 0.067 | 0.87 |
| SUP0008 | Hangzhou OEM Supplies | 2,722 | 0.58 | 0.019 | 0.87 |

## Region Failure What-If (Scenario Only — Not a Forecast)

| Supplier Region | Baseline Spend (incl. GST, B) | Baseline Share | Scenario Spend (incl. GST, B) | New Share | Change (%) |
| --- | ---: | ---: | ---: | ---: | ---: |
| East China | 248.00 | 62.4% | 0.00 | 0.0% | -100.00% |
| South China | 98.31 | 24.7% | 261.28 | 65.7% | +165.76% |
| North China | 51.29 | 12.9% | 136.32 | 34.3% | +165.76% |

## Guardrails & Limitations

- **Scale separation:** Procurement and spend figures use **PROCUREMENT SCALE**; inventory/stock figures across the wider project remain on **WORKING SCALE** (Q10 unresolved, receipts 18.1× sales).
- **Non-forecast framing:** All suppliers are in one country; the `East China` outage models proportional spend conservation only, without capacity, transit, or pricing assumptions.
- **No rankings or optimality claims:** Suppliers are not ranked, and no reorder or sourcing policy is called optimal.
- **Source note:** In `w9_2_lead_time_seasonality_report.md`, the executive note mentions a raw $p$ of `0.017` for `SUP0008`, whereas the CSV/notebook outputs record `kw_lead_p = 0.1335` and `perm_month_p_5000 = 0.0190`; this summary follows the CSV/notebook outputs.

## Linked Artifacts

- Section deck: `W12_Chandrashekhar_Suppliers_Section.pptx` / `W12_Chandrashekhar_Suppliers_Section.pdf`
- Owner READMEs: `README_w12_chandrashekhar.md` and `../week-09/README_w9_2_chandrashekhar.md`
- Underlying W9-2 package: `../week-09/standalone_question_reports/w9_2_lead_time_seasonality/` (`w9_2_lead_time_seasonality.ipynb`, `w9_2_lead_time_seasonality_report.md`, `validation_report_week09_w9_2.csv`, `w92_outputs/`, `w92_charts/`)
