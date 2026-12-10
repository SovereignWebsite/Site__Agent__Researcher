"""Score the closed-book ASD-STE100 quiz (data/quiz/answers_*.json) against what we could verify.

Ground truth: data/quiz/groundtruth.md. Every source there is a web search summary (page fetches were blocked
in this session), so "verified" below means "two or more search summaries agree, or one names the ASD site";
treat it as probable, not certain. Items with no ground truth are reported as agreement between models only.
Run: python3 -I score_quiz.py ../data/quiz  (writes ../data/quiz-scores.json)
"""
import json, re, sys, os, statistics

d = sys.argv[1] if len(sys.argv) > 1 else "../data/quiz"
M = {m: json.load(open(os.path.join(d, f"answers_{m}.json"))) for m in ("haiku", "sonnet", "opus")}

# Part A: checks against search-summary ground truth. Each check is (question, regex that a right answer matches).
A_TRUTH = {
    "A1": (r"issue\s*9.*2025", "Issue 9, January 2025 (ASD, STEMG)"),
    "A2": (r"\b53\b.*\b9\b|\bnine\b", "53 writing rules in 9 sections"),
    "A3": (r"20.*25", "procedural 20 words, descriptive 25 words"),
    "A6": (r"\b(8[5-9]\d|9\d\d)\b", "about 900 approved words"),
    "A12": (r"\b(3|three)\b", "noun clusters: not more than 3 nouns"),
    "A9": (r"free|no fee|free of charge", "free copy on request from asd-ste100.org (licence text not verified)"),
}
A_UNVERIFIED = ["A4", "A5", "A7", "A8", "A10", "A11"]
# Part B: words with an STE status we could source (search summaries, TechScribe): see groundtruth.md section 2.
B_TRUTH = {"ensure": "NOT APPROVED", "verify": "NOT APPROVED"}

out = {"method": __doc__.strip(), "models": {}}
for m, ans in M.items():
    a = ans["A"]
    a_res = {q: {"right": bool(re.search(rx, str(a.get(q, {}).get("answer", "")), re.I | re.S)),
                 "confidence": a.get(q, {}).get("confidence"), "truth": t} for q, (rx, t) in A_TRUTH.items()}
    b = ans["B"]
    b_res = {w: b.get(w, {}).get("status", "?").upper().startswith(st[:3]) for w, st in B_TRUTH.items()}
    dk = sum(1 for v in b.values() if v.get("status", "").lower().startswith("don"))
    conf = [v.get("confidence") or 0 for v in b.values()]
    out["models"][m] = {
        "self_report": ans.get("model_self_report"),
        "A_verified_right": sum(r["right"] for r in a_res.values()), "A_verified_total": len(a_res),
        "A_detail": a_res,
        "A_mean_confidence_all": round(statistics.mean((a.get(q, {}).get("confidence") or 0) for q in a), 2),
        "B_verified_right": sum(b_res.values()), "B_verified_total": len(b_res),
        "B_dont_know": dk, "B_mean_confidence": round(statistics.mean(conf), 2),
    }

# Agreement on Part B between the three models (no ground truth needed).
words = list(M["opus"]["B"])
def st(m, w):
    s = M[m]["B"].get(w, {}).get("status", "?").upper()
    return "APP" if s.startswith("APP") else "NOT" if s.startswith("NOT") else "DK"
agree = [w for w in words if len({st(m, w) for m in M}) == 1]
split = {w: {m: st(m, w) for m in M} for w in words if w not in agree}
out["B_agreement"] = {"words": len(words), "all_three_agree": len(agree), "split": split,
                      "consensus_not_approved": [w for w in agree if st("opus", w) == "NOT"],
                      "consensus_approved": [w for w in agree if st("opus", w) == "APP"]}
out["A_not_scorable"] = A_UNVERIFIED
json.dump(out, open(os.path.join(d, "..", "quiz-scores.json"), "w"), indent=1)
for m, r in out["models"].items():
    print(f"{m:7s} A {r['A_verified_right']}/{r['A_verified_total']}  B {r['B_verified_right']}/{r['B_verified_total']}  "
          f"B don't-know {r['B_dont_know']}  B mean conf {r['B_mean_confidence']}  "
          + " ".join(f"{q}:{'Y' if v['right'] else 'n'}" for q, v in r["A_detail"].items()))
print("B: all three agree on", len(agree), "of", len(words), "; split:", ", ".join(split))
