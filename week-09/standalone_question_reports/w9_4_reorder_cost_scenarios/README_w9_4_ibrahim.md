# Week 9, W9-4 (Ibrahim): reorder cost scenarios package

| Item | File |
|---|---|
| Cost scenarios and break-even costs | `standalone_question_reports/w9_4_reorder_cost_scenarios/w9_4_reorder_cost_scenarios.ipynb` |
| Report | `standalone_question_reports/w9_4_reorder_cost_scenarios/w9_4_reorder_cost_scenarios_report.md` |
| Validation (30 checks) | `standalone_question_reports/w9_4_reorder_cost_scenarios/validation_report_week09_w9_4.csv` |
| Policy components | `standalone_question_reports/w9_4_reorder_cost_scenarios/w94_outputs/w94_policy_components.csv` |
| Cost grid (1,600 rows) | `standalone_question_reports/w9_4_reorder_cost_scenarios/w94_outputs/w94_cost_grid.csv` |
| Lowest-cost map | `standalone_question_reports/w9_4_reorder_cost_scenarios/w94_outputs/w94_lowest_cost_map.csv` |
| Break-even against the existing levels | `standalone_question_reports/w9_4_reorder_cost_scenarios/w94_outputs/w94_break_even_vs_A.csv` |
| Pairwise break-even | `standalone_question_reports/w9_4_reorder_cost_scenarios/w94_outputs/w94_break_even_pairwise.csv` |
| Pair costs at the base case | `standalone_question_reports/w9_4_reorder_cost_scenarios/w94_outputs/w94_pair_costs_base.csv` |
| Chart: base case and break-even | `standalone_question_reports/w9_4_reorder_cost_scenarios/w94_charts/w94_01_base_case_and_break_even.png` |
| Chart: lowest-cost map | `standalone_question_reports/w9_4_reorder_cost_scenarios/w94_charts/w94_02_lowest_cost_map.png` |
| Chart: stock against lost margin | `standalone_question_reports/w9_4_reorder_cost_scenarios/w94_charts/w94_03_stock_vs_lost_margin.png` |
| Section for the shared notebook | `section_notebook/09_deep_dive_section_w9_4_ibrahim.ipynb` (paste its cells into the team's shared Week 9 notebook; names prefixed `w94_`) |
| Data dictionary | `data_dictionary_week09.md` and `data_dictionary_week09.csv` |
| Combined validation | `validation_report_week09.csv`, built by `combine_validation_week09.py` |
| README output check | `check_readme_outputs.py` (writes `readme_outputs_check.csv`) |

Open the notebook anywhere inside the repository checkout and run all cells (under a minute); it finds `week-02/reports/week_02/merged` itself (or set `CADETX_MERGED`) and asserts every check passes. Seed 42, 5,000 resamples, 500 lead-time paths. After the other work items add their validation files, rerun `combine_validation_week09.py`; run `check_readme_outputs.py` with the team README as its argument before upload.

Costs in this package are **assumed**, not data, and every stock figure carries the sales-scale label.
