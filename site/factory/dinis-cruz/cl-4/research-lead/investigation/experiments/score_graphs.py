"""Score blind graph extractions (one haiku sub-agent per form) against the gold graphs from prototype/samples.py.

Metrics per sample and form:
  nodes, edges, edge_types   sizes; fewer distinct edge types means a more regular graph (gold has 8)
  entity_recall              share of gold entities (agents, people, files, commits, repos, items) found as a node
  duplicates                 gold entities that two or more extracted nodes stand for (same thing, two nodes)
  qualifier_recall           share of hand-listed qualifiers (times, statuses, conditions, places, estimates)
                             found anywhere in the extraction; a lost qualifier is a fact the graph no longer holds
The matching is by normalised text, so it is approximate; the probes are listed below so anyone can check them.
Run: python3 -I score_graphs.py <extract dir>   (writes ../data/graph-scores.json)
"""
import json, os, re, sys, glob
HERE = os.path.dirname(os.path.abspath(__file__))
FORMS = os.path.join(HERE, "../data/forms")

QUALIFIERS = {
    "A": ["16:20", "16:21", "16:22", "380k", "about 380k|approx|estimate", "pass", "open", "draft", "this session",
          "via b.maestro|through b.maestro|via=b.maestro|b.maestro", "no ids or keys|no ids", "index only",
          "checks pass|pass", "typed yes", "not recycl"],
    "B": ["380k", "each turn", "before every push", "dev only|dev", "active|actively", "recycle", "vault",
          "alone|own commit", "first open item", "people data", "never", "compact", "successor", "top of"],
}

def norm(s):
    s = s.lower()
    s = re.sub(r"^(agent|person|file|commit|repo|item|url|stmt)[:_]", "", s)
    return re.sub(r"[^a-z0-9]", "", s)

def gold_entities(g):
    return {n["id"]: norm(n["id"]) for n in g["nodes"] if not n["id"].startswith("stmt:")}

def score(sample, ext):
    g = json.load(open(f"{FORMS}/{sample}.gold-graph.json"))
    ents = gold_entities(g)
    nodes = ext.get("nodes", [])
    edges = ext.get("edges", [])
    nids = [norm(str(n.get("id", ""))) for n in nodes]
    text = json.dumps(ext).lower()
    found, hits = 0, {}
    for gid, gn in ents.items():
        if not gn:
            continue
        m = [i for i, n in enumerate(nids) if gn and (gn == n or (len(gn) > 3 and gn in n) or (len(n) > 3 and n in gn))]
        if m:
            found += 1
        hits[gid] = len(m)
    q = QUALIFIERS[sample]
    qfound = [p for p in q if any(alt in text for alt in p.split("|"))]
    return {"nodes": len(nodes), "edges": len(edges), "edge_types": len({e.get("type") for e in edges}),
            "entity_recall": round(found / len(ents), 2), "gold_entities": len(ents),
            "duplicates": sum(1 for v in hits.values() if v > 1),
            "qualifier_recall": round(len(qfound) / len(q), 2),
            "qualifiers_lost": [p for p in q if p not in qfound]}

out = {"method": __doc__.strip(), "gold": {}, "forms": {}}
for s in ("A", "B"):
    g = json.load(open(f"{FORMS}/{s}.gold-graph.json"))
    out["gold"][s] = {"nodes": len(g["nodes"]), "edges": len(g["edges"]), "edge_types": len({e["type"] for e in g["edges"]}),
                      "entities": len(gold_entities(g))}
for f in sorted(glob.glob(os.path.join(sys.argv[1], "*.json"))):
    form = os.path.basename(f)[:-5]
    try:
        ext = json.load(open(f))
    except Exception as e:
        out["forms"][form] = {"error": str(e)}; continue
    out["forms"][form] = {s: score(s, ext.get(s, {})) for s in ("A", "B")}
json.dump(out, open(os.path.join(HERE, "../data/graph-scores.json"), "w"), indent=1)
print("gold", out["gold"])
k = ["nodes", "edges", "edge_types", "entity_recall", "duplicates", "qualifier_recall"]
print(f"{'form':20s} S " + " ".join(x[:9].rjust(9) for x in k))
for form, r in out["forms"].items():
    for s in ("A", "B"):
        if s in r:
            print(f"{form:20s} {s} " + " ".join(str(r[s][x]).rjust(9) for x in k), r[s]["qualifiers_lost"])
