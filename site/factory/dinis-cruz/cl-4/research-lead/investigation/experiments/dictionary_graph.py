"""Turn dictionary-core.json into graph form (nodes and edges) and count its token cost.
Edges: TERM -[IS_A]-> kind, TERM -[USE_INSTEAD_OF]-> avoided word, TERM -[DEFINED_FROM]-> source.
Run: NODE_PATH=<node_modules dir> python3 -I dictionary_graph.py   (writes ../data/dictionary-core.graph.json)
"""
import json, os, subprocess
HERE = os.path.dirname(os.path.abspath(__file__))
src = os.path.join(HERE, "../dictionary-core.json")
d = json.load(open(src))
nodes, edges = {}, []
for e in d["entries"]:
    t = "term:" + e["term"]
    nodes[t] = {"id": t, "type": "term", "kind": e["kind"], "meaning": e["meaning"]}
    nodes.setdefault("kind:" + e["kind"], {"id": "kind:" + e["kind"], "type": "kind"})
    edges.append({"from": t, "type": "IS_A", "to": "kind:" + e["kind"]})
    for w in e["not"]:
        nodes.setdefault("word:" + w, {"id": "word:" + w, "type": "avoided_word"})
        edges.append({"from": t, "type": "USE_INSTEAD_OF", "to": "word:" + w})
    edges.append({"from": t, "type": "DEFINED_FROM", "to": "source:" + e["source"].split(" (")[0]})
out = os.path.join(HERE, "../data/dictionary-core.graph.json")
json.dump({"nodes": list(nodes.values()), "edges": edges}, open(out, "w"), indent=1)
compact = os.path.join(HERE, "../data/dictionary-core.prompt.txt")
open(compact, "w").write("\n".join(f"{e['term']} ({e['kind']}): {e['meaning']}" + (f"; not: {', '.join(e['not'])}" if e["not"] else "") for e in d["entries"]))
rule = os.path.join(HERE, "../writing-rule.md")
c = json.loads(subprocess.check_output(["node", os.path.join(HERE, "tokcount.cjs"), src, compact, rule]))
print("entries", len(d["entries"]), "nodes", len(nodes), "edges", len(edges))
for k, v in c.items():
    print(os.path.basename(k), "legacy", v["anthropic_legacy"], "o200k", v["o200k"])
