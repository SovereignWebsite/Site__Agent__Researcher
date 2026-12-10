"""Part C of the quiz: score each model's STE rewrites with ste_check.py. Writes ../data/rewrite-scores.json."""
import json, os, sys, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ste_check import check, consensus_not_approved
q = open("../data/quiz/quiz.md").read()
src = {p: re.search(p + r':\n"(.*?)"\n', q, re.S).group(1).replace('\\"', '"') for p in ("P1", "P2", "P3")}
na = consensus_not_approved("../data/quiz-scores.json")
out = {"source": {p: check(t, t, na) for p, t in src.items()}}
for m in ("haiku", "sonnet", "opus"):
    a = json.load(open(f"../data/quiz/answers_{m}.json"))["C"]
    out[m] = {p: check(a[p]["rewrite"], src[p], na) for p in src}
json.dump(out, open("../data/rewrite-scores.json", "w"), indent=1)
keys = ["sentences", "mean_len", "over_20", "ing_forms", "passive", "unapproved_words", "protected_kept"]
print("form    P  " + " ".join(k[:10].rjust(10) for k in keys))
for f, v in out.items():
    for p, r in v.items():
        print(f"{f:7s} {p} " + " ".join(str(r.get(k, "")).rjust(10) for k in keys), r.get("protected_lost", ""))
