"""Open every output a README names and report whether it opens.
Usage: python check_readme_outputs.py [README.md ...]   (default: every README*.md in this folder)
Writes readme_outputs_check.csv next to this script in the combined-validation schema."""
import json, re, sys, zipfile
from pathlib import Path
import pandas as pd
HERE = Path(__file__).resolve().parent
EXT = r"(?:csv|md|ipynb|png|py|json|zip|txt)"
TOKEN = re.compile(r"`([^`\s*][^`*]*?(?:\." + EXT + r"|/))`")
def find(token, base):
    p = (base / token)
    if p.exists(): return p
    hits = list(base.rglob(Path(token.rstrip("/")).name))
    if hits: return hits[0]
    for up in base.parents:
        if (up / token).exists(): return up / token
    return None
def opens(p):
    if p.is_dir(): return any(p.iterdir()), f"folder with {sum(1 for _ in p.iterdir())} entries"
    s = p.suffix.lower()
    if s == ".csv":
        d = pd.read_csv(p); return len(d) > 0, f"{len(d)} rows x {d.shape[1]} columns"
    if s in (".md", ".py", ".txt"):
        t = p.read_text(encoding="utf-8"); return len(t.strip()) > 0, f"{len(t.splitlines())} lines"
    if s == ".ipynb":
        nb = json.loads(p.read_text(encoding="utf-8")); code = [c for c in nb["cells"] if c["cell_type"] == "code"]
        ran = sum(1 for c in code if c.get("execution_count")); return len(nb["cells"]) > 0, f"{len(nb['cells'])} cells, {ran} of {len(code)} code cells executed"
    if s == ".png":
        from PIL import Image
        with Image.open(p) as im: im.verify()
        return True, "image opens"
    if s == ".zip":
        with zipfile.ZipFile(p) as z: return z.testzip() is None, f"{len(z.namelist())} files"
    if s == ".json":
        json.loads(p.read_text(encoding="utf-8")); return True, "json parses"
    return p.exists(), "exists"
def main(readmes):
    rows = []; seen = set()
    for r in readmes:
        r = Path(r).resolve(); text = r.read_text(encoding="utf-8")
        for tok in TOKEN.findall(text):
            if tok in seen or "*" in tok or tok.startswith("python "): continue
            seen.add(tok); p = find(tok, r.parent)
            if p is None:
                rows.append(("README outputs", len(rows) + 1, f"{r.name} names `{tok}`: it opens", "opens", "not found", "FAIL")); continue
            try: ok, note = opens(p)
            except Exception as e: ok, note = False, f"error: {e}"
            rows.append(("README outputs", len(rows) + 1, f"{r.name} names `{tok}`: it opens", "opens", note, "PASS" if ok else "FAIL"))
    V = pd.DataFrame(rows, columns=["Question", "Check_ID", "Check_Item", "Expected", "Actual", "Status"])
    V.to_csv(HERE / "readme_outputs_check.csv", index=False)
    print(len(V), "outputs named,", int((V.Status == "PASS").sum()), "open"); print(V[V.Status != "PASS"].to_string(index=False) if (V.Status != "PASS").any() else "all open")
    return (V.Status == "PASS").all()
if __name__ == "__main__":
    args = sys.argv[1:] or sorted(str(p) for p in HERE.glob("README*.md"))
    sys.exit(0 if main(args) else 1)
