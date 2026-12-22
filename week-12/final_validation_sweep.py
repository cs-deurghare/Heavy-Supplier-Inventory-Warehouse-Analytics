"""Week 12, task 12-3: final validation sweep across all weeks.

Run from anywhere inside the repository checkout (it searches parent folders for the
repository root), or pass the root as the first argument:

    python final_validation_sweep.py [repo_root]

What it does
1. Finds every validation / checks CSV in week-01 to week-12.
2. Counts the rows that pass and the rows that do not (PASS, TRUE, VALID count as pass).
3. Compares each week's combined file with the count the repository README states.
4. Compares each combined file with the sum of its standalone question files.
5. Checks that every file a week README names in backticks exists.
6. Writes validation_sweep_week12.csv next to this script and exits 1 on any failure.

It reads recorded results. It does not re-run the notebooks.
"""
import csv, re, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent


def find_root():
    if len(sys.argv) > 1:
        return Path(sys.argv[1]).resolve()
    for p in [HERE, *HERE.parents]:
        if (p / "README.md").exists() and (p / "week-02").exists():
            return p
    sys.exit("Repository root not found: pass it as the first argument.")


ROOT = find_root()
RESULT_COLS = {"result", "status", "pass", "passed"}
GOOD = ("PASS", "TRUE", "VALID")


def read_checks(path):
    rows = list(csv.DictReader(open(path, encoding="utf-8-sig")))
    if not rows:
        return None
    col = next((c for c in rows[0] if c and c.lower() in RESULT_COLS), None)
    if col is None:
        return None
    ok = sum(1 for r in rows if any(g in str(r[col]).upper() for g in GOOD) and "FAIL" not in str(r[col]).upper())
    return len(rows), ok


out = []  # (week, kind, item, expected, actual, status, note)


def add(week, kind, item, expected, actual, status, note=""):
    out.append((week, kind, item, expected, actual, status, note))


# 1 and 2: every validation file
files = sorted(p for p in ROOT.glob("week-*/**/*.csv")
               if re.search(r"validation|checks", p.name.lower()))
per_week = {}
for p in files:
    got = read_checks(p)
    if got is None:
        continue
    rows, ok = got
    week = p.relative_to(ROOT).parts[0]
    rel = str(p.relative_to(ROOT))
    add(week, "file", rel, rows, ok, "PASS" if ok == rows else "FAIL", f"{rows - ok} not passing")
    per_week.setdefault(week, {})[rel] = (rows, ok)

# 3: README-stated counts for the combined files
claims = {
    "week-03/validation_report_week03.csv": 22,
    "week-04/validation_report_week04.csv": 37,
    "week-05/validation_report_week05.csv": 167,
    "week-06/validation_report_week06.csv": 134,
    "week-07/validation_report_week07.csv": 113,
    "week-08/validation_report_week08.csv": 120,
    "week-10/dashboard_checks.csv": 12,
    "week-11/validation_report_week11.csv": 41,
}
for rel, n in claims.items():
    week = rel.split("/")[0]
    rows = per_week.get(week, {}).get(rel, (None, None))[0]
    add(week, "count", rel, n, rows, "PASS" if rows == n else "FAIL", "rows against count stated in README")

# 4: combined file against the sum of its standalone files
sums = {
    "week-05": ("week-05/validation_report_week05.csv", "week-05/standalone_question_reports/"),
    "week-06": ("week-06/validation_report_week06.csv", "week-06/standalone_question_reports/"),
    "week-07": ("week-07/validation_report_week07.csv", "week-07/standalone_question_reports/"),
    "week-08": ("week-08/validation_report_week08.csv", "week-08/standalone_question_reports/"),
}
for week, (comb, prefix) in sums.items():
    parts = sum(v[0] for k, v in per_week[week].items() if k.startswith(prefix))
    total = per_week[week][comb][0]
    if week == "week-07":  # the combined file also holds 8 cross-checks between items
        parts += 8
        note = "standalone files plus 8 cross-checks"
    else:
        note = "standalone files"
    add(week, "sum", comb, parts, total, "PASS" if parts == total else "FAIL", note)
w9 = per_week["week-09"]
parts = sum(v[0] for k, v in w9.items() if k.startswith("week-09/standalone_question_reports/"))
comb = w9["week-09/validation_report_week09.csv"][0]
readme_rows = sum(1 for r in csv.DictReader(open(ROOT / "week-09/validation_report_week09.csv", encoding="utf-8-sig"))
                  if r.get("Question") == "README outputs")
add("week-09", "sum", "week-09/validation_report_week09.csv", parts + readme_rows, comb,
    "PASS" if parts + readme_rows == comb else "FAIL", "standalone files plus README output checks")

# 5: files named in the week READMEs exist
PATH = re.compile(r"`([^`\s]+\.(?:csv|md|ipynb|py|png|pdf|pbix|pptx|json))`")
for readme in sorted(ROOT.glob("week-*/*README*.md")):
    week = readme.relative_to(ROOT).parts[0]
    names = sorted(set(PATH.findall(readme.read_text(encoding="utf-8", errors="ignore"))))
    missing = []
    for n in names:
        if any(ch in n for ch in "*<>{}"):
            continue
        cands = [readme.parent / n, ROOT / n, ROOT / week / n]
        if not any(c.exists() for c in cands) and not list(ROOT.glob(f"**/{Path(n).name}")):
            missing.append(n)
    add(week, "readme", str(readme.relative_to(ROOT)), len(names) - len(missing), len(names),
        "PASS" if not missing else "FAIL", "; ".join(missing) if missing else "every named file exists")

dest = HERE / "validation_sweep_week12.csv"
with open(dest, "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(["week", "kind", "item", "expected", "actual", "status", "note"])
    w.writerows(out)

bad = [o for o in out if o[5] != "PASS"]
print(f"{len(out)} sweep rows, {sum(len(v) for v in per_week.values())} validation files, {len(bad)} failing")
for o in bad:
    print("FAIL", o[0], o[2], o[3], o[4], o[6])
sys.exit(1 if bad else 0)
