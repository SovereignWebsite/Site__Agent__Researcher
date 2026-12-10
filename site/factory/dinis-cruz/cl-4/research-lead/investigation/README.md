# Investigation: controlled language, meta language and team dictionary

Start with `report.md`. Then `meta-language.md` (SL-1), `writing-rule.md`, `dictionary-core.json` and `prototype/`.

Re-run (from `experiments/`; the tokenisers are npm packages @anthropic-ai/tokenizer@0.0.4 and gpt-tokenizer@2.8.1,
installed anywhere and pointed at with NODE_PATH; dictionary.py needs pip wordfreq==3.1.1):

```
python3 -I ../prototype/briefing.py                # validate and round-trip the samples
python3 -I score_quiz.py ../data/quiz             # area 1, facts and words
python3 -I score_rewrites.py                      # area 1, rewrites
NODE_PATH=... python3 -I compression.py           # area 2
python3 -I score_graphs.py ../data/extractions    # area 3, graph extraction
NODE_PATH=... python3 -I passes.py                # area 3, the passes table
NODE_PATH=... python3 -I dictionary.py            # area 7
```

`data/`: quiz (prompt, three answers, ground truth from search summaries), corpus rewrites (STE, SL-1), forms of the
two graph samples, the six blind extractions, and every score file.
