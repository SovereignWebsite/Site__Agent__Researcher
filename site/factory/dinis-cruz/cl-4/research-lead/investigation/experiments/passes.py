"""The optimisation passes for samples A and B, measured together: tokens, ambiguity markers, graph scores.

Pass 0 prose (as written) -> 1 STE (sonnet rewrite) -> 2 template English (rendered from the typed model) ->
3 SL-1 -> 3c SL-1 compact -> 4 JSON. Ambiguity markers are counted per 100 words: bare pronouns and demonstratives
(it, this, that, they, these, those, he, she, which), weak modals (may, might, could, should), vague amounts and
times (about, some, soon, later, recent), and conjunction chains ("and" joining two clauses is not separable from
"and" in a list, so "and" is counted raw). Writes ../data/passes.json.
Run: NODE_PATH=<node_modules dir> python3 -I passes.py
"""
import glob, json, os, re, subprocess
HERE = os.path.dirname(os.path.abspath(__file__))
F = os.path.join(HERE, "../data/forms")
PRON = r"\b(it|this|that|they|these|those|he|she|which)\b"
MODAL = r"\b(may|might|could|should)\b"
VAGUE = r"\b(about|some|soon|later|recent|recently)\b"
files = sorted(f for f in glob.glob(f"{F}/[AB].*") if "gold" not in f)
tok = json.loads(subprocess.check_output(["node", os.path.join(HERE, "tokcount.cjs"), *files]))
gs = json.load(open(os.path.join(HERE, "../data/graph-scores.json")))["forms"]
out = {}
for f in files:
    s, form = os.path.basename(f).split(".", 1)
    form = form.rsplit(".", 1)[0]
    t = open(f).read()
    words = max(1, len(re.findall(r"[A-Za-z]+", t)))
    m = {k: round(100 * len(re.findall(rx, t, re.I)) / words, 1) for k, rx in (("pronouns", PRON), ("modals", MODAL), ("vague", VAGUE), ("and", r"\band\b"))}
    g = gs.get(form, {}).get(s, {})
    out.setdefault(form, {})[s] = {"tokens_legacy": tok[f]["anthropic_legacy"], "tokens_o200k": tok[f]["o200k"], **m,
                                   **{k: g.get(k) for k in ("edge_types", "entity_recall", "duplicates", "qualifier_recall")}}
json.dump({"method": __doc__.strip(), "passes": out}, open(os.path.join(HERE, "../data/passes.json"), "w"), indent=1)
cols = ["tokens_legacy", "pronouns", "modals", "vague", "and", "edge_types", "entity_recall", "qualifier_recall"]
print(f"{'pass':20s} S " + " ".join(c[:10].rjust(10) for c in cols))
for form, r in out.items():
    for s, v in r.items():
        print(f"{form:20s} {s} " + " ".join(str(v[c]).rjust(10) for c in cols))
