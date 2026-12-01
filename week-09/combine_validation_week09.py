"""Combine every per-question Week 9 validation file (and the README output check) into validation_report_week09.csv.
Run from anywhere: python combine_validation_week09.py
Accepts a per-question file with or without a Question column; column names are matched ignoring case, and the
older W9-2 names (check_name / description, observed_value, expected_or_threshold) are mapped to the team schema."""
from pathlib import Path
import pandas as pd
HERE = Path(__file__).resolve().parent
COLS = ["Question", "Check_ID", "Check_Item", "Expected", "Actual", "Status"]
NAMES = {"w91_phase3_closeout": "W9-1 Phase 3 close-out", "w9_2_lead_time_seasonality": "W9-2 Lead-time seasonality",
         "w93_forecast_reorder": "W9-3 Forecast-linked reorder", "w9_4_reorder_cost_scenarios": "W9-4 Reorder cost scenarios"}
ALIAS = {"check_id": "Check_ID", "check_item": "Check_Item", "check_name": "Check_Item", "description": "Check_Item",
         "expected": "Expected", "expected_or_threshold": "Expected", "actual": "Actual", "observed_value": "Actual",
         "status": "Status", "question": "Question"}
def tidy(d, label):
    d = d.rename(columns={c: ALIAS.get(c.strip().lower(), c) for c in d.columns})
    d["Question"] = label
    if "Check_ID" not in d.columns: d["Check_ID"] = range(1, len(d) + 1)
    miss = [c for c in COLS if c not in d.columns]
    assert not miss, f"validation file is missing columns {miss}"
    return d[COLS]
frames = []
for f in sorted((HERE / "standalone_question_reports").glob("*/validation_report_week09*.csv")):
    frames.append(tidy(pd.read_csv(f), NAMES.get(f.parent.name, f.parent.name)))
extra = HERE / "readme_outputs_check.csv"
if extra.exists(): frames.append(tidy(pd.read_csv(extra), "README outputs"))
V = pd.concat(frames, ignore_index=True)
V.to_csv(HERE / "validation_report_week09.csv", index=False)
print(len(frames), "files,", len(V), "checks,", int((V.Status == "PASS").sum()), "pass")
print(V.groupby("Question", sort=False).Status.value_counts().unstack(fill_value=0).to_string())
assert (V.Status == "PASS").all()
