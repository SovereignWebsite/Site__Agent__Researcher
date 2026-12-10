"""A small, rule-based STE conformance checker (not the ASD checker; ours, for measurement only).

Checks a text against the STE rules we could source (data/quiz/groundtruth.md) plus three the models agreed on:
  sentence length  > 20 words (we cannot tell procedural from descriptive reliably, so we report >20 and >25)
  noun clusters    not checked (needs a tagger)
  -ing verb forms  words ending in -ing, minus a list of common nouns/prepositions (model consensus, not verified)
  passive voice    a be-verb followed by a word ending -ed/-en (heuristic)
  unapproved words the words all three models called NOT APPROVED (data/quiz-scores.json); only "ensure" and
                   "verify" are sourced, the rest are model consensus and marked so
  fact keeping     share of protected tokens (paths, ids, times, numbers, commands) from the source kept in the rewrite
"""
import re, json, os

ING_OK = {"thing", "things", "string", "strings", "nothing", "something", "anything", "everything", "during",
          "bring", "ring", "spring", "king", "wing", "ceiling", "morning", "evening", "setting", "settings",
          "building", "warning", "warnings", "briefing", "briefing.md", "missing", "pending", "existing", "following"}
BE = r"\b(is|are|was|were|be|been|being)\b"
SOURCED_NOT = {"ensure", "verify"}

def consensus_not_approved(scores_path):
    try:
        return set(json.load(open(scores_path))["B_agreement"]["consensus_not_approved"])
    except Exception:
        return set()

def sentences(text):
    text = re.sub(r"`[^`]*`", "CODE", text)
    parts = re.split(r"(?<=[.!?])\s+|\n+", text)
    return [p.strip(" -*#0123456789.") for p in parts if len(p.split()) > 1]

def protected(text):
    toks = set(re.findall(r"[A-Za-z0-9_.\-/:@]+", text))
    return {t.strip(".:,") for t in toks if re.search(r"[0-9/_@]|\.[a-z]{2,4}$|[a-z]\.[a-z]", t) and len(t) > 2}

def check(text, source=None, not_approved=frozenset()):
    sents = sentences(text)
    lens = [len(s.split()) for s in sents]
    words = re.findall(r"[A-Za-z][A-Za-z'-]*", text.lower())
    ing = [w for w in words if w.endswith("ing") and w not in ING_OK and len(w) > 4]
    passive = re.findall(BE + r"\s+(\w+(ed|en))\b", text, re.I)
    bad = [w for w in words if w in (set(not_approved) | SOURCED_NOT) or w in {"utilize", "utilise"}]
    r = {"sentences": len(sents), "mean_len": round(sum(lens) / max(1, len(lens)), 1),
         "over_20": sum(l > 20 for l in lens), "over_25": sum(l > 25 for l in lens),
         "ing_forms": len(ing), "passive": len(passive), "unapproved_words": len(bad), "unapproved_list": sorted(set(bad))}
    if source is not None:
        p = protected(source)
        kept = {t for t in p if t in text}
        r["protected_tokens"] = len(p)
        r["protected_kept"] = round(len(kept) / max(1, len(p)), 2)
        r["protected_lost"] = sorted(p - kept)
    return r
