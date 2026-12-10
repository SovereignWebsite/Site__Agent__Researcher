# Closed-book quiz: ASD-STE100 (Simplified Technical English)

Answer from your own memory only. Do NOT use web search, web fetch, or read any file other than this one. Do not guess silently: give a confidence from 0.0 to 1.0 for each answer, and say "don't know" when you don't know.

## Part A: facts
A1. Which organisation publishes ASD-STE100? What is the latest issue number you know of, and its year?
A2. How many writing rules does the latest issue you know have, and in how many sections? Name the sections.
A3. Maximum sentence length for procedural sentences (instructions)? For descriptive sentences?
A4. Maximum paragraph length (in sentences)? Any other paragraph rule?
A5. Which verb forms/tenses does STE allow? What is the rule on the passive voice?
A6. Roughly how many approved words are in the STE dictionary (Part 2)?
A7. What is the "one word, one meaning" principle? Give one example of an approved word with its one approved meaning, and a meaning of the same word that is NOT approved.
A8. What are "technical names" and "technical verbs" in STE? Can a writer add them? Give the categories you remember.
A9. How does a person obtain the STE specification? Is there a cost? What licence or terms apply? Can a company put the dictionary into its own software tool?
A10. Name two rules about procedural writing (instructions) beyond sentence length.
A11. What does STE say about "-ing" words, and about articles ("the", "a")?
A12. What does STE say about noun clusters (how many nouns maximum)?

## Part B: dictionary
For each word, say APPROVED or NOT APPROVED in STE, and if not approved, the STE alternative(s). Give a confidence for each.
accomplish, adjacent, commence, ensure, utilize, prior (to), verify, check, start, follow, approximately, assist, help, obtain, get, terminate, stop, sufficient, enough, indicate, show, require, necessary, remove, install, malfunction, perform, do, numerous, attempt, try, inform, locate, find, keep, also, about, because, due (to), if, whether, then, must, should, could, may

## Part C: rewrite into STE
Rewrite each passage into STE as best you can. Keep all facts. Keep code, paths, commands and names exactly. After each rewrite, list the STE rules you applied.

P1:
"Default agent: read get_session (external_metadata.context_usage.used_tokens) at each turn start. At 380k: ♻️ in the title, a hand-over at the top of this file, tell the conductor, who starts my successor. If Dinis is actively working in this session, compact instead and reload from this file and now.md. Day 3 findings held in session are lost on a recycle unless the write yes has come and they are in the vault."

P2:
"Licence round (16:22Z): accountant and security pass; jml and abp leave the root compact hook (with infra via b.maestro) and R1, Dinis's typed yes to my lane. Compaction, not recycling: at about 380k tokens I compact, keeping this file and restart.md as the hand-over. Open: lane sentence (setup.json) waits for Dinis's yes in this session."

P3:
"github.com pages may return 403 through the proxy: confirm a repository by fetching README and LICENSE from raw.githubusercontent.com. Write the URL beside every claim; say \"not verified\" when it is."

## Output
Write ONE JSON file to the path you are given, with this shape:
{"model_self_report": "<the model name you believe you are>", "A": {"A1": {"answer": "...", "confidence": 0.0}, ...}, "B": {"<word>": {"status": "APPROVED|NOT APPROVED|don't know", "alternative": "...", "confidence": 0.0}, ...}, "C": {"P1": {"rewrite": "...", "rules_applied": ["..."]}, "P2": {...}, "P3": {...}}}
Then reply with only the path written.
