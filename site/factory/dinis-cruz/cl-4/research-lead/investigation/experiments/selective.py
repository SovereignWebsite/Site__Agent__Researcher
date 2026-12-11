"""Pass 3, selective use: what it costs, and what it covers, when the ontologist reads only some documents.

Cost per document = its input tokens + the run's output tokens for it; the ontologist's fixed prompt is paid once per
batch (or once per document if each is a separate call: both shown). Coverage = share of gold notes, gold
asks/holds/decisions and gold entities in the chosen documents. Policies: all; by value (most asks, holds and
decisions per token first); state documents only (now and restart); logs and skills only.
Run: python3 -I selective.py <gold.py> [run name]   (reads ../data/ontologist-scores.json, writes ../data/selective.json)
"""
import importlib.util, json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("gold", sys.argv[1]); g = importlib.util.module_from_spec(spec); spec.loader.exec_module(g)
G = g.GOLD
sc = json.load(open(os.path.join(HERE, "../data/ontologist-scores.json")))
cost = sc["cost"]; run = sys.argv[2] if len(sys.argv) > 2 else sorted(cost["output_tokens"])[0]
out_t = cost["output_tokens"][run]; fixed = cost["fixed_prompt_tokens"]
doc_cost = {c: cost["input_tokens"][c] + out_t.get(c, 0) for c in G}
TOT = {"notes": sum(d["notes"] for d in G.values()), "control": sum(len(d["control"]) for d in G.values()),
       "entities": sum(len(d["entities"]) for d in G.values())}
KIND = {"D1": "state", "D2": "state", "D3": "state", "D4": "skills", "D5": "log", "D6": "messages", "D7": "state", "D8": "state", "D9": "brief"}
def cover(docs):
    return {"documents": len(docs), "tokens_batch": fixed + sum(doc_cost[c] for c in docs),
            "tokens_per_call": sum(fixed + doc_cost[c] for c in docs),
            **{k: round(sum((G[c]["notes"] if k == "notes" else len(G[c][k])) for c in docs) / TOT[k], 2) for k in TOT}}
by_value = sorted(G, key=lambda c: -(len(G[c]["control"]) + 0.01) / doc_cost[c])
# A zero-cost pre-filter, no model: documents with at least one line matching the keyword regex below
# (measured on the inputs: D1 2, D2 2, D6 1, D7 5, D8 3 lines; D3, D4, D5, D9 none).
KEYWORD_RX = r"\b(wait|waits|hold|held|yes|asks?|until|needs .* word|decid|unless)\b"
KEYWORD_PICK = ["D1", "D2", "D6", "D7", "D8"]
pol = {"all": list(G), "keyword pre-filter (no model)": KEYWORD_PICK, "state documents only": [c for c in G if KIND[c] == "state"],
       "logs, messages and skills only": [c for c in G if KIND[c] in ("log", "messages", "skills")]}
curve = [cover(by_value[:k]) for k in range(1, len(by_value) + 1)]
res = {"method": __doc__.strip(), "run_for_output_tokens": run, "fixed_prompt_tokens": fixed, "per_document_tokens": doc_cost,
       "policies": {k: cover(v) for k, v in pol.items()}, "by_value_order": by_value, "by_value_curve": curve}
json.dump(res, open(os.path.join(HERE, "../data/selective.json"), "w"), indent=1)
print("run", run, "fixed", fixed, "per doc", doc_cost)
for k, v in res["policies"].items():
    print(f"{k:32s}", v)
print("by value:", by_value)
for i, v in enumerate(curve, 1):
    print(i, v)
