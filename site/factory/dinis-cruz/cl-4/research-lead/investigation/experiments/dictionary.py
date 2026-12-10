"""Team dictionary: how big is our real working vocabulary, and what does it cost in tokens?

Corpus: every Markdown file in Site__Agent__Researcher outside this area (other agents' state documents), read only.
Splits word types by English frequency (wordfreq 3.1.1, Zipf scale): general words (Zipf >= 3.5, everyday English),
rare words (below 3.5) and coined terms (ids with dots, underscores, digits or capitals inside, e.g. cl-4.maestro,
R14, Site__Factory). Coined and rare terms are the candidates for the team dictionary.
Token costs use tokcount.cjs (Anthropic legacy tokeniser and o200k). Writes ../data/dictionary.json.
Run: NODE_PATH=<node_modules dir> python3 -I dictionary.py
"""
import collections, glob, json, os, re, subprocess, tempfile
from wordfreq import zipf_frequency
HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, "../../../../../../.."))
files = [f for f in glob.glob(f"{REPO}/**/*.md", recursive=True)
         if "/research-lead/" not in f and "/node_modules/" not in f and "/_site/" not in f]
text = "\n".join(open(f).read() for f in files)
tokens = re.findall(r"[A-Za-z][A-Za-z0-9_.\-@]*[A-Za-z0-9]|[A-Za-z]", text)
tokens = [t.rstrip(".") for t in tokens]
coined = collections.Counter(t for t in tokens if re.search(r"[._@\d]|[a-z][A-Z]|__", t) and not re.fullmatch(r"[a-z]+\.(md|json|py|sh|txt|html)", t))
words = collections.Counter(t.lower() for t in tokens if t not in coined)
general = {w: c for w, c in words.items() if zipf_frequency(w, "en") >= 3.5}
rare = {w: c for w, c in words.items() if zipf_frequency(w, "en") < 3.5}
# A core dictionary: the coined and rare terms used 3 or more times (the ones a new agent meets at once).
core = sorted([t for t, c in coined.items() if c >= 3] + [w for w, c in rare.items() if c >= 3])
tmp = tempfile.mkdtemp()
def write(name, lines):
    p = os.path.join(tmp, name); open(p, "w").write("\n".join(lines)); return p
# Cost model: one line per term, "term: definition" with a 12-word definition (estimate of a typical entry).
DEF = " ".join(["word"] * 12)
p_core_bare = write("core_bare.txt", core)
p_core_def = write("core_def.txt", [f"{t}: {DEF}" for t in core])
p_all_def = write("all_def.txt", [f"{t}: {DEF}" for t in sorted(set(coined) | set(rare))])
# STE-sized dictionary for comparison: about 900 approved words (ASD, search summary) plus about 2,000 unapproved
# entries with alternatives (ESTIMATE, not verified). Simulated with 2,900 general words and the same entry length.
ste_like = sorted(general, key=lambda w: -zipf_frequency(w, "en"))[:900]
p_ste_like = write("ste_like.txt", [f"{w}: {DEF}" for w in ste_like])
c = json.loads(subprocess.check_output(["node", os.path.join(HERE, "tokcount.cjs"), p_core_bare, p_core_def, p_all_def, p_ste_like]))
res = {"method": __doc__.strip(), "corpus_files": len(files), "corpus_words": len(tokens),
       "types_total": len(coined) + len(words), "general_types": len(general), "rare_types": len(rare),
       "coined_types": len(coined), "core_terms": len(core), "core_terms_list": core,
       "top_coined": coined.most_common(40),
       "tokens": {"core_bare_list": c[p_core_bare], "core_with_12_word_definitions_ESTIMATE": c[p_core_def],
                  "all_rare_and_coined_with_definitions_ESTIMATE": c[p_all_def],
                  "ste_sized_900_entries_ESTIMATE": c[p_ste_like]}}
json.dump(res, open(os.path.join(HERE, "../data/dictionary.json"), "w"), indent=1)
for k in ("corpus_files", "corpus_words", "types_total", "general_types", "rare_types", "coined_types", "core_terms"):
    print(k, res[k])
for k, v in res["tokens"].items():
    print(k, v["anthropic_legacy"], v["o200k"])
print("top coined:", ", ".join(f"{t}({n})" for t, n in coined.most_common(25)))
