# Week 12 (Ibrahim): 12-3 validation sweep, inventory section, limits page

| Item | File |
|---|---|
| 12-3 sweep script | `final_validation_sweep.py` (run from inside the repository, or pass the repo root; exits 1 on any failure) |
| 12-3 sweep result | `validation_sweep_week12.csv` (69 rows: 45 validation files, 8 README-count checks, 5 combined-against-standalone checks, 11 README file-name checks) |
| 12-4 limits page | `limits_and_assumptions.md` |
| Presentation, inventory section (3 min) and limits slide | `W12_Ibrahim_Inventory_Section.pptx` (4 slides in the team deck's style, speaker notes included) |
| Week 9 per-owner file list | `../week-09/README_w9_4_ibrahim.md` (named by `week-09/README.md`, missing from the repository) |

## Sweep result on `Main` (commit 522741b)

All 45 validation files pass, with 0 failing rows. Each combined count matches the README, and each combined file equals the sum of its standalone files. The sweep checks recorded results; it does not re-run the notebooks.

**Two file-name failures remain (12-2 owner to fix):**
1. `week-09/README.md` names `README_w9_2_chandrashekhar.md`, `README_w9_3_abdibasid.md` and `README_w9_4_ibrahim.md`; none is in `week-09/`. Add them, or remove the row. Mine is included here.
2. `week-10/README.md` (twice) and the root `README.md` (twice) name `Week10_Dashboard.pbix`; the file is `week-10/Executive_Supplier_Inventory_Dashboard.pbix`. Rename the file or change the four mentions.

After those two fixes, run `python final_validation_sweep.py` again; it should report 0 failing.
