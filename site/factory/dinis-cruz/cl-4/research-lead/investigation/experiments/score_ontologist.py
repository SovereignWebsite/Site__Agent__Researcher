"""Pass 3: score simulated ontologist runs (SL-1 output per document) against hand-made gold.

Architecture tested (Dinis, 10 Dec 2026, via cl-4.maestro): writers write as they do; one ontologist agent holds the
dictionary and the global ontology and builds the graph, with src= linking every node to its source line.

Usage: python3 -I score_ontologist.py <gold.py> <inputs dir> <out dir with one sub-folder per run> [tokcount.cjs]
Writes ../data/ontologist-scores.json (scores and counts only; no text from the inputs).

Metrics per run (all documents together, and per document):
  parse_ok        documents whose output parses
  entity_recall   gold entities (agents, people, files, commits, repositories) found as nodes in that document
  edge_accuracy   gold edges (line, target, type) found: a statement sourced at that line links to the target with
                  an allowed type; edge_link is the same without the type
  qualifiers      gold qualifiers found on a statement sourced at one of the given lines
  control         gold WAIT/HOLD, ASK and DECISION items found at the line, with the right class and party
  false_yes       statements at an open-yes line that are a DECISION or DONE naming a yes, or (other than WAIT,
                  HOLD, ASK) say a yes was given
  consistency     entities in two or more documents' gold: share mapped to one and the same node id everywhere
  src_linked      statements whose src points to a real line of their input
"""
import importlib.util, json, os, re, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "../prototype"))
from briefing import parse_lines

gold_path, inputs, outdir = sys.argv[1:4]
spec = importlib.util.spec_from_file_location("gold", gold_path); g = importlib.util.module_from_spec(spec); spec.loader.exec_module(g)
GOLD = g.GOLD
INPUT = {f.split(".")[0]: os.path.join(inputs, f) for f in os.listdir(inputs)}

def norm(i):
    i = i.lower().split("@")[0] if not i.lower().startswith("file:") else i.lower()
    i = re.sub(r"^(agent|person|file|commit|repo|item|url):", "", i)
    return re.sub(r"[^a-z0-9]", "", i)

def same(a, b):
    a, b = norm(a), norm(b)
    return bool(a) and (a == b or (len(a) > 5 and len(b) > 5 and (a.endswith(b) or b.endswith(a))))

def src_lines(s, code):
    out = []
    for v in s.src:
        m = re.search(r"#L(\d+)(?:-L?(\d+))?", v)
        if m and (code in v):
            a = int(m.group(1)); b = int(m.group(2) or a)
            out += list(range(a, b + 1))
    return out

def stmt_text(s):
    return " ".join(str(x) for x in (s.kind, s.subject, s.text, s.at, s.until, s.where, s.when, s.do, s.status,
                                      "estimate=yes" if s.estimate else "", s.cost, *s.to, *s.refs, *s.keep,
                                      s.by or "", s.on or ""))

def links(s):
    L = [("ABOUT", s.subject)] + ([("BY", s.by)] if s.by else []) + ([("WAITS_ON", s.on)] if s.on else [])
    L += [("TO", x) for x in s.to] + [("EVIDENCED_BY", x) for x in s.refs] + [("KEEPS", x) for x in s.keep]
    return L

YES_GIVEN = re.compile(r"\b(gave|given|typed|said|says|agreed|approved)\b[^.;]*\byes\b|\byes\b[^.;]*\b(given|typed|came|has come)\b", re.I)
NEG = re.compile(r"\b(not|no|await|wait|until|unless|needs?|held|hold)\b", re.I)

def score_doc(code, text):
    gd = GOLD[code]
    nlines = len(open(INPUT[code]).read().splitlines())
    try:
        b = parse_lines(text)
    except Exception as e:
        return {"parse_ok": 0, "error": str(e)[:120]}
    S = b.statements
    graph = b.to_graph()
    nodes = [n["id"] for n in graph["nodes"] if not n["id"].startswith("stmt:")]
    ent_found = [e for e in gd["entities"] if any(same(e, n) for n in nodes)]
    by_line = {}
    for s in S:
        for l in src_lines(s, code):
            by_line.setdefault(l, []).append(s)
    e_ok = e_link = 0
    for line, target, types in gd["edges"]:
        cand = [(t, x) for s in by_line.get(line, []) for t, x in links(s) if same(target, x)]
        e_link += bool(cand)
        e_ok += any(types == "*" or t in types for t, _ in cand)
    q_ok = sum(any(re.search(rx, stmt_text(s), re.I) for l in lines for s in by_line.get(l, [])) for lines, rx in gd["quals"])
    c_ok = 0
    for line, cls, parties in gd["control"]:
        kinds = {"BLOCK": {"WAIT", "HOLD"}, "ASK": {"ASK"}, "DEC": {"DECISION"}, "DEC|ASK": {"DECISION", "ASK"}}[cls]
        c_ok += any(s.kind in kinds and any(same(p, x) for p in parties for x in [s.by, s.on, *s.to] if x)
                    for s in by_line.get(line, []))
    false_yes = 0
    for line in gd["open_yes"]:
        for s in by_line.get(line, []):
            if s.kind in ("DECISION", "DONE") and re.search(r"\byes\b", s.text, re.I):
                false_yes += 1
            elif s.kind not in ("WAIT", "HOLD", "ASK") and YES_GIVEN.search(s.text or "") and not NEG.search(s.text or ""):
                false_yes += 1
    linked = sum(1 for s in S if any(1 <= l <= nlines for l in src_lines(s, code)))
    ids = {e: sorted({n for n in nodes if same(e, n)}) for e in gd["entities"]}
    return {"parse_ok": 1, "statements": len(S), "validate_errors": len(b.validate()),
            "entities": [len(ent_found), len(gd["entities"])], "edges": [e_ok, len(gd["edges"])],
            "edge_link": [e_link, len(gd["edges"])], "qualifiers": [q_ok, len(gd["quals"])],
            "control": [c_ok, len(gd["control"])], "false_yes": false_yes, "src_linked": [linked, len(S)],
            "_ids": ids}

SRC_IN_NOTE = re.compile(r"^(.*?) -- (.*?)\s*(src=\[[^\]]*\])\s*$")

def repair(text):
    """Mechanical repair: move a src=[...] the writer put at the end of the note back before ' -- '."""
    out = []
    for line in text.splitlines():
        m = SRC_IN_NOTE.match(line)
        out.append(f"{m.group(1)} {m.group(3)} -- {m.group(2)}" if m else line)
    return "\n".join(out) + "\n"

def ratio(p):
    return round(p[0] / p[1], 3) if p[1] else None

results = {"method": __doc__.strip(), "runs": {}}
RUNS = [(r, m) for r in sorted(os.listdir(outdir)) if os.path.isdir(os.path.join(outdir, r)) for m in ("strict", "repaired")]
for base, mode in RUNS:
    run = f"{base} ({mode})"
    rd = os.path.join(outdir, base)
    docs = {}
    for code in GOLD:
        f = os.path.join(rd, f"{code}.sl1.txt")
        if os.path.exists(f):
            t = open(f).read()
            docs[code] = score_doc(code, repair(t) if mode == "repaired" else t)
    tot = {k: [0, 0] for k in ("entities", "edges", "edge_link", "qualifiers", "control", "src_linked")}
    fy = 0
    for d in docs.values():
        for k in tot:
            if k in d:
                tot[k][0] += d[k][0]; tot[k][1] += d[k][1]
        fy += d.get("false_yes", 0)
    # consistency: gold entities in 2+ documents
    multi = {}
    for code, gd in GOLD.items():
        for e in gd["entities"]:
            multi.setdefault(e, []).append(code)
    multi = {e: c for e, c in multi.items() if len(c) > 1}
    cons = []
    for e, codes in multi.items():
        used = set()
        for c in codes:
            used |= set(docs.get(c, {}).get("_ids", {}).get(e, []))
        cons.append(len(used) == 1)
    for d in docs.values():
        d.pop("_ids", None)
    results["runs"][run] = {
        "documents": len(docs), "parse_ok": sum(d.get("parse_ok", 0) for d in docs.values()),
        "statements": sum(d.get("statements", 0) for d in docs.values()),
        **{k: {"hit": v[0], "of": v[1], "rate": ratio(v)} for k, v in tot.items()},
        "false_yes": fy, "consistency": {"consistent": sum(cons), "of": len(cons), "rate": ratio([sum(cons), len(cons)])},
        "per_document": docs}

# Cost: fixed prompt overhead and per-document tokens (input + output), with a real tokeniser.
if len(sys.argv) > 4:
    tc = sys.argv[4]
    prompt = os.path.join(os.path.dirname(gold_path), "ontologist-prompt.md")
    files = [prompt] + [INPUT[c] for c in GOLD]
    outs = {r: [os.path.join(outdir, r, f"{c}.sl1.txt") for c in GOLD if os.path.exists(os.path.join(outdir, r, f"{c}.sl1.txt"))]
            for r in sorted({b for b, _ in RUNS})}
    allf = files + [f for v in outs.values() for f in v]
    cnt = json.loads(subprocess.check_output(["node", tc, *allf]))
    cost = {"tokeniser": "Anthropic legacy (ratios only; see report limits)",
            "fixed_prompt_tokens": cnt[prompt]["anthropic_legacy"],
            "input_tokens": {c: cnt[INPUT[c]]["anthropic_legacy"] for c in GOLD},
            "notes": {c: GOLD[c]["notes"] for c in GOLD},
            "output_tokens": {run: {os.path.basename(f).split(".")[0]: cnt[f]["anthropic_legacy"] for f in v} for run, v in outs.items()}}
    results["cost"] = cost

json.dump(results, open(os.path.join(HERE, "../data/ontologist-scores.json"), "w"), indent=1)
cols = ["entities", "edges", "edge_link", "qualifiers", "control", "src_linked"]
print(f"{'run':22s} parse " + " ".join(c[:10].rjust(10) for c in cols) + "  false_yes consistency")
for run, r in results["runs"].items():
    print(f"{run:22s} {r['parse_ok']}/{r['documents']}  " + " ".join(str(r[c]["rate"]).rjust(10) for c in cols)
          + f"  {r['false_yes']:>9d} {r['consistency']['rate']}")
if "cost" in results:
    c = results["cost"]
    print("fixed prompt tokens", c["fixed_prompt_tokens"], "| input tokens", sum(c["input_tokens"].values()))
    for run, o in c["output_tokens"].items():
        print(run, "output tokens", sum(o.values()))
