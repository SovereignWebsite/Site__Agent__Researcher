"""Brief-following test (brief question 5): the same 14 questions on one real document (the top of
cl-4.maestro restart.md at ff4988a) given to an agent as written, in STE, or in SL-1. Scored by a fixed answer key
(regex, every part must match). The document itself is not in this repository (another agent's state file);
only the answers and the key are.
Run: python3 -I score_behaviour.py <dir with answers_<model>_<form>.json and key.json>   (writes ../data/behaviour-scores.json)
"""
import glob, json, os, re, sys
d = sys.argv[1]
key = json.load(open(os.path.join(d, "key.json")))
out = {}
for f in sorted(glob.glob(os.path.join(d, "answers_*_*.json"))):
    _, model, form = os.path.basename(f)[:-5].split("_", 2)
    a = json.load(open(f))
    res = {}
    for q, parts in key.items():
        ans = str(a.get(q, "")).lower()
        res[q] = all(re.search(alt[0], ans, re.I) for alt in parts)
    out.setdefault(model, {})[form] = {"right": sum(res.values()), "of": len(res), "wrong": [q for q, v in res.items() if not v],
                                       "answers": a}
json.dump(out, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../data/behaviour-scores.json"), "w"), indent=1)
for m, forms in out.items():
    for form, r in forms.items():
        print(f"{m:7s} {form:9s} {r['right']}/{r['of']}  wrong: {', '.join(r['wrong'])}")
