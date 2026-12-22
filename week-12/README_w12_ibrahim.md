# Week 12 (Ibrahim): 12-3 validation sweep, inventory section, limits page

| Item | File |
|---|---|
| 12-3 sweep script | `final_validation_sweep.py` (run from inside the repository, or pass the repo root; exits 1 on any failure) |
| 12-3 sweep result | `validation_sweep_week12.csv` (69 rows: 45 validation files, 8 README-count checks, 5 combined-against-standalone checks, 11 README file-name checks) |
| 12-4 limits page | `limits_and_assumptions.md` |
| Presentation, inventory section (3 min) and limits slide | `W12_Ibrahim_Inventory_Section.pptx` (4 slides in the team deck's style, speaker notes included) |
| Week 9 per-owner file list | `../week-09/README_w9_4_ibrahim.md` (named by `week-09/README.md`, missing from the repository) |

## Sweep result

All 45 validation files pass, with 0 failing rows. Each combined count matches the README, and each combined file equals the sum of its standalone files. The sweep checks recorded results; it does not re-run the notebooks.

The three Week 9 per-owner READMEs named by `week-09/README.md` are in `week-09/`, and the dashboard file name is `Executive_Supplier_Inventory_Dashboard.pbix` everywhere it is mentioned. Run `python final_validation_sweep.py` on the final repository; the result is recorded in `validation_sweep_week12.csv`.
