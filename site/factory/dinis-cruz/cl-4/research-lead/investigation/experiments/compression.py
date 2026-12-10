"""Compression experiment: tokens of each real state document as written, in STE, in SL-1, and as JSON.

Inputs: data/corpus/<acct>__<file>.ste.md and .sl1.txt (rewrites by a sonnet sub-agent, 10 Dec 2026) and the
original files in Site__Agent__Researcher (read only). JSON forms come from the SL-1 file through the prototype
parser (pretty and compact). Writes data/compression.json and prints a table.
Run: NODE_PATH=<node_modules dir> python3 -I compression.py
"""
import json, os, subprocess, sys, tempfile
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "prototype"))
from briefing import parse_lines, to_compact, parse_compact
ROOT = os.path.abspath(os.path.join(HERE, "../../../.."))  # site/factory/dinis-cruz
SRC = {"cl-2__now": "cl-2/devin-research/now.md", "cl-2__restart": "cl-2/devin-research/restart.md",
       "cl-2__role": "cl-2/devin-research/role.md", "cl-4__skills": "cl-4/workshop-researcher/skills.md",
       "cl-4__log": "cl-4/workshop-researcher/log.md", "cl-4__now": "cl-4/workshop-researcher/now.md",
       "cl-8__restart": "cl-8/crm-researcher/restart.md"}
C = os.path.join(HERE, "../data/corpus")
tmp = tempfile.mkdtemp()
files = {}
for k, p in SRC.items():
    sl1 = open(f"{C}/{k}.sl1.txt").read()
    b = parse_lines(sl1)
    jp, jc = f"{tmp}/{k}.json", f"{tmp}/{k}.min.json"
    open(jp, "w").write(b.to_json())
    open(jc, "w").write(json.dumps(json.loads(b.to_json()), separators=(",", ":"), ensure_ascii=False))
    cp = f"{tmp}/{k}.sl1c.txt"
    open(cp, "w").write(to_compact(b))
    assert parse_compact(to_compact(b)).to_json() == b.to_json(), k
    tx = f"{tmp}/{k}.template.md"
    open(tx, "w").write(b.to_text())
    files[k] = {"original": os.path.join(ROOT, p), "ste": f"{C}/{k}.ste.md", "sl1": f"{C}/{k}.sl1.txt", "sl1c": cp,
                "template_english": tx, "json": jp, "json_min": jc, "statements": len(b.statements)}
paths = [v for f in files.values() for kk, v in f.items() if kk != "statements"]
counts = json.loads(subprocess.check_output(["node", os.path.join(HERE, "tokcount.cjs"), *paths]))
forms = ["original", "ste", "sl1", "sl1c", "template_english", "json", "json_min"]
res, tot = {}, {f: {"anthropic_legacy": 0, "o200k": 0, "words": 0} for f in forms}
for k, f in files.items():
    res[k] = {"statements": f["statements"]}
    for form in forms:
        c = counts[f[form]]
        res[k][form] = {x: c[x] for x in ("words", "chars", "anthropic_legacy", "o200k")}
        for x in tot[form]:
            tot[form][x] += c[x]
base = tot["original"]
summary = {form: {**t, "ratio_anthropic_legacy": round(t["anthropic_legacy"] / base["anthropic_legacy"], 3),
                  "ratio_o200k": round(t["o200k"] / base["o200k"], 3)} for form, t in tot.items()}
json.dump({"method": __doc__.strip(), "files": res, "totals": summary}, open(os.path.join(HERE, "../data/compression.json"), "w"), indent=1)
print(f"{'file':14s}" + "".join(f"{f[:9]:>10s}" for f in forms) + "   (anthropic_legacy tokens)")
for k, r in res.items():
    print(f"{k:14s}" + "".join(f"{r[f]['anthropic_legacy']:>10d}" for f in forms))
print(f"{'TOTAL':14s}" + "".join(f"{summary[f]['anthropic_legacy']:>10d}" for f in forms))
print(f"{'ratio legacy':14s}" + "".join(f"{summary[f]['ratio_anthropic_legacy']:>10.2f}" for f in forms))
print(f"{'ratio o200k':14s}" + "".join(f"{summary[f]['ratio_o200k']:>10.2f}" for f in forms))
print(f"{'words':14s}" + "".join(f"{summary[f]['words']:>10d}" for f in forms))
