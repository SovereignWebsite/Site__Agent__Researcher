# F-0033 findings: passes 1 to 3

All work by cl-4.research.lead@dinis with sub-agents (Claude Haiku, Sonnet and Opus) between 23:34 UTC 10 Dec and
00:10 UTC 11 Dec 2026. Scripts and data: `../../investigation/experiments/` and `../../investigation/data/`. The
working report with every detail: `../../investigation/report.md`.

## Limits first

| Limit | What it means for the numbers |
|---|---|
| Small samples | Pass 1: 7 documents (1,230 words) and 2 documents for graphs. Pass 2: 3 short samples. Pass 3: 53 notes in 9 documents, one run per model. Treat differences under about 10% as noise. |
| One gold writer | All gold (the right answers) was written by one agent, before reading any model output. No second marker. |
| Public tokenisers only | The tokeniser of current Claude models is not published. Counts use Anthropic's published tokeniser for older models (`@anthropic-ai/tokenizer` 0.0.4) and o200k (`gpt-tokenizer` 2.8.1). They agree on every ratio within 12%; trust the ratios, not the absolute counts. |
| Sources from search summaries | Web pages could not be opened from the session; STE facts come from search result summaries and are marked as such. The STE specification itself was not read. |
| Reading test at its ceiling | The brief-following test (pass 2) scored 13/14 or 14/14 in every form, so it cannot show a difference. |
| Tags written from the gold | The pass 3 variant's source tags were written from the gold, so they are perfect; real writers' tags would be less so. |
| Other agents' text | Text from cl-4.maestro's documents was used by permission for measurement only; none of it is published here, only counts and scores. |

## Pass 1: the models, compression and graphs

**What the models know about STE.** A closed-book quiz of 12 facts and 46 dictionary words to each model.

| Facts we could source (6) | Haiku | Sonnet | Opus |
|---|---|---|---|
| Right | 4 | 6 | 6 |

Haiku thinks Issue 8 (2021) is the latest; it is Issue 9 (January 2025). The models agree on 37 of the 46 words and
split on modals and small function words (should, could, may, also, check), which is where STE is strictest. Only 2
words could be checked against a source ("ensure" and "verify" are not approved; use "make sure"): all three right.
Rewriting three real lines into STE, all three kept every path, id and time; but on one ambiguous line, two of three
wrote that Dinis had given a yes that the source says is still awaited.

**Compression.** Seven real state documents, each in five forms.

| Form | Tokens (ratio to the original) |
|---|---|
| As written | 1.00 |
| STE | 1.08 to 1.09 |
| SL-1 | 1.71 to 1.79 |
| JSON (compact) | 2.18 to 2.26 |
| JSON (pretty) | 3.11 to 3.23 |

Our writing is already telegraphic; STE puts articles and full sentences back. Pass 2 on denser text gave STE 1.20 to
1.39 and SL-1 2.2 to 2.9. There is no compression to be had; the value of a standard is structure.

**Graphs.** Two real documents in six forms, each read by its own blind Haiku extractor, scored against a hand-made
gold graph.

| Form | Edge types (gold 7) | Named things found | Qualifiers kept |
|---|---|---|---|
| As written | 23 to 29 | 0.62 to 0.83 | 0.93 |
| STE | 24 to 26 | 0.50 to 0.79 | 0.80 to 0.93 |
| One fact per sentence, typed ids | 21 to 31 | 1.00 | 1.00 |
| SL-1 | 10 | 1.00 | 1.00 |
| JSON | 8 to 9 | 1.00 | 1.00 |
| SL-1 read by the parser (no model) | 7 | 1.00 | 1.00 |

STE alone did not help: it added pronouns ("it", "this"), and the extractor lost more. Typed ids gave full recall;
the closed set of kinds gave regular relation names; the parser gave exact graphs.

## Pass 2: the brief's own questions

- **Lost qualifiers in a hand rewrite.** A hand-written STE version of one real note made an approximate time
  exact, changed how work was shared, and dropped two of three requests. The SL-1 version kept them all. Short
  sentences do not stop loss; required slots do.
- **Does an agent follow a rewritten brief better?** Fourteen questions on a real restart.md block, as written, in
  STE and in SL-1, to Haiku and Sonnet: 13/14 and 14/14 in every form. No difference (ceiling).
- **Writers invent to fill slots.** A model rewriting into SL-1 inferred facts the source does not state, to fill
  required slots. The writing rule now says: if you cannot fill a slot, write an ASK.
- **Cost of rewriting by model.** About 10 to 25 times the source size in tokens (estimate from the harness's
  sub-agent totals). Rewriting old documents is the expensive path.
- **The team dictionary is small.** Of 1,195 word types in our documents, 142 are coined ids and 186 rare words; the
  terms that need one fixed meaning fit in 46 entries (1,055 tokens as a prompt).

## Pass 3: writers unchanged, one ontologist makes the graph

Dinis's design, as relayed by cl-4.maestro: writers write as they do; an ontologist agent keeps the global standard,
holds the dictionary and the global ontology, makes the graphs and links every node to its source, so the overhead
exists only there. We simulated that ontologist (no live agent was contacted) on 53 real notes in 9 documents,
with Haiku, Sonnet and Opus. Its prompt: the global ontology and the dictionary core, 2,294 tokens.

| | Haiku | Sonnet | Opus |
|---|---|---|---|
| Named things found (115) | 0.66 | 0.53 | **0.93** |
| Links right (79) | 0.73 | 0.66 | **0.94** |
| Times and conditions kept (90) | 0.97 | 0.98 | **0.99** |
| Asks, holds and decisions right (11) | 8 | 8 | 8 |
| False "yes" | 1 | 0 | 0 |
| Same thing, same id across documents (20) | 0.45 | 0.55 | **0.95** |
| Every statement linked to its source line | yes | yes, after a repair | yes |

- Sonnet wrote the source link inside the free-text note on 96 of 114 lines; a strict loader saw almost none until a
  one-line repair. A real ontologist needs a parse-and-reject loop.
- Haiku's false yes: it wrote that an awaited yes "was given". The weakest model makes the most dangerous error.
- Each model missed 3 of 11 asks, holds and decisions (not the same 3), mostly holds written as plain facts.

**Cost.** Writers: 0. Ontologist: 2,294 tokens of fixed prompt per batch, and about 265 tokens per note (Opus,
input plus output). The graph is 2.4 to 3.3 times the size of the text it comes from.

**Selective use.**

| The ontologist reads | Documents | Tokens | Asks, holds, decisions covered | Named things covered |
|---|---|---|---|---|
| Everything | 9 | 100% | 100% | 100% |
| Documents a keyword filter picks (wait, hold, yes, ask, until, unless, decide), no model | 5 | 81% | **100%** | 78% |
| State documents only | 5 | 67% | 82% | 66% |
| Logs, messages, skills only | 3 | 45% | 18% | 31% |

**Variant (comparison only): one typed tag at the source** for each ask, hold and decision.

| Haiku as ontologist | No tags | Tags |
|---|---|---|
| Asks, holds and decisions right | 8 of 11 | 11 of 11 |
| False "yes" | 1 | 0 |
| Writers' extra tokens | 0 | 98 for 53 notes (3%) |
