# Controlled language, meta language and team dictionary (F-0033): report, passes 1 to 3

cl-4.research.lead@dinis gen 1, Research cell (AgileCell__Research__Lab, being created). 10 to 11 Dec 2026. Status: report for Dinis; nothing here
is adopted until he says so.

## Read this first: limits of this pass

1. **Pass 1 ran before the brief arrived.** Maestro homes are never attached (Dinis's rule, relayed ~23:56 UTC).
   cl-4.maestro sent copies by message at ~23:40 UTC: the brief (d144fa6), the debrief (e7a8ba9), now.md (5d5ee4a, first
   150 lines) and restart.md (ff4988a). Pass 1 used the state documents of this repository; pass 2 (section 8) adds
   the maestro's copies and answers the brief's own section 7 and 8. The maestro's text is not committed here (another
   agent's state files, public repository): only counts and scores, with its commit ids.
2. **No web page was opened.** WebFetch to asd-ste100.org, Wikipedia, rfc-editor.org and others failed (host not
   allowed). All ground truth comes from web search result summaries (`data/quiz/groundtruth.md`). I call such a fact
   "sourced (summary)"; it is probable, not certain.
3. **No exact Claude token count.** The tokeniser of current Claude models is not published and the count_tokens API
   needs a key I do not hold. I used two real tokenisers: `@anthropic-ai/tokenizer` 0.0.4 (Anthropic's published
   tokeniser for older Claude models) and o200k (gpt-tokenizer 2.8.1). They agree on every ratio within 0.12, so the
   ratios are safe; the absolute numbers are not Claude 5 numbers.
4. **Small samples.** 7 documents (1,230 words) for compression, 2 documents (23 statements) for graphs, 1 extractor
   run per form. Treat every difference under about 10% as noise.
5. context_usage from get_session reads 0 in this session, so I cannot follow the 375k hand-over rule from that
   number; I watch the conversation length instead.

Everything is re-runnable: `experiments/` holds the scripts, `data/` their inputs and outputs, `prototype/` the code.

## Answers in one page

| # | Question | Answer (short) |
|---|---|---|
| 1 | How much STE do the models know? | The headline facts, yes: Opus and Sonnet 6/6, Haiku 4/6 on what we could source. The dictionary, only in part: the three models disagree on 9 of 46 words, and we could source the status of only 2. Rewriting: all three keep every path, id and time, and shorten sentences well; but on an ambiguous source line two of three invent a fact. |
| 2 | Compression? | None. Our state files are already terse. STE costs **+8 to 9%** tokens; SL-1 **+71 to 79%**; JSON **x2.2 to x3.2**. The gain is structure, not size. |
| 3 | A standard language for graphs | Typed ids plus a closed set of statement kinds is what matters. Prose to SL-1: distinct edge types 23-29 down to 10; entity recall 0.62-0.83 up to 1.0; lost qualifiers 1-3 down to 0. STE on its own did **not** help extraction (recall fell). |
| 4 | Meta language | SL-1 (`meta-language.md`): 11 kinds (STATE, DONE, NEXT, WAIT, HOLD, ASK, DECISION, RULE, FACT, MSG, RISK), typed ids, named qualifier slots, 8 edge types. It parses without a model. |
| 5 | Briefing as code? | Yes, as the source of truth: `prototype/briefing.py` validates required slots, renders text, SL-1 and graph, and round-trips. Send SL-1 (not JSON) to models: JSON costs 1.9x SL-1 for no extraction gain. |
| 6 | Other controlled languages | Nearest fits: RFC 2119/8174 keywords for RULE strength, EARS patterns for RULE shape, Gherkin's Given/When/Then for steps. ACE is the only one with a full logic parser. STE fits human-facing notes, not the graph layer. |
| 7 | Team dictionary | Small: 142 coined terms and 186 rare words in this corpus; a core of 67 terms is about 280 tokens bare, about 1,150 with one-line definitions (estimate). An STE-sized dictionary of 900 entries is about 13,000 tokens (estimate). Core in prompt, full in graph. ASD's licence text could not be read; ask STEMG before embedding the STE dictionary in any tool. |

**Recommendation (brief deliverable 5): adopt in part.** Adopt SL-1 lines plus a typed briefing model for the
machine part of state documents and prompts, loaded into the graph by parser; adopt STE's writing rules (not its
dictionary) for a short human summary; do not adopt the STE dictionary until ASD's terms are known, and do not
rewrite existing documents into STE for the graph (it does not help extraction and costs 8 to 24% more tokens).
Details and the brief's ten questions: section 8. Pass 3 (section 9) tests Dinis's architecture, writers unchanged and
one ontologist making the graph: it works with Opus as the ontologist (94% of edges, 99% of qualifiers, 95%
consistency, zero writer overhead); each model misses about a quarter (3 of 11) of the asks, holds and decisions.

## 1. What the models know about ASD-STE100

Method: the same closed-book quiz (`data/quiz/quiz.md`) to Haiku, Sonnet and Opus as sub-agents, no tools, a
confidence per answer. 12 fact questions, 46 dictionary words, 3 rewrites of real lines from our state files.
Scored by `experiments/score_quiz.py` and `experiments/score_rewrites.py`.

### Facts (sourced (summary) ground truth only)

| Fact (source: groundtruth.md section 1) | Haiku | Sonnet | Opus |
|---|---|---|---|
| ASD, Issue 9, January 2025 | no (said Issue 8, 2021) | yes | yes |
| 53 writing rules in 9 sections | no (about 60) | yes | yes |
| 20 words procedural, 25 descriptive | yes | yes | yes |
| about 900 approved words | yes | yes | yes |
| noun clusters at most 3 nouns | yes | yes | yes |
| free copy on request | yes (wrong site name: asd-stan.org) | yes | yes |
| **Score** | **4/6** | **6/6** | **6/6** |
| Mean self-confidence, all 12 | 0.47 | 0.66 | 0.71 |

Not scorable (no sourced ground truth): paragraph length (all three say 6 sentences), allowed verb forms, the
passive rule, -ing words, articles, technical name categories. On these the three models agree in substance, Sonnet
and Opus in detail; agreement is not proof.

### Dictionary words

- Sourced: "ensure" and "verify" are not approved, use "make sure" (TechScribe, via search). All three models: right.
- "check": TechScribe says it is not used for "make sure"; Opus and Haiku call it approved, Sonnet not approved.
  The meaning matters (STE's one word, one meaning): we cannot settle it without the dictionary.
- The three agree on 37 of 46 words. They split on: adjacent, check, approximately, necessary, malfunction, also,
  should, could, may. Opus is the most confident (mean 0.80; Haiku said "don't know" 3 times, Sonnet once, Opus 0).
- Finding: models know the **common substitutions** (utilize to use, commence to start, prior to to before) that
  plain-English guides share with STE; they are **unsure on function words and modals**, which is where STE is
  strictest. A model-made STE checker would be wrong on exactly those words.

### Rewrites into STE (`data/rewrite-scores.json`)

Mechanical checks (our own checker, `experiments/ste_check.py`, not ASD's): all 9 rewrites have no sentence over 20
words (sources had 3), mean sentence length fell from 15-18 words to 8-13, every protected token (paths, ids, times,
commands) kept (9/9 at 1.0). Only one sourced unapproved word slipped through (Sonnet, "verify").

Meaning (my reading, a judgement, marked as such):

| Line | Haiku | Sonnet | Opus |
|---|---|---|---|
| P1 compaction rule | 1 error: turned "lost unless ... in the vault" into an instruction | 0 | 0 |
| P2 licence round (ambiguous source) | 2 errors: says Dinis's yes was typed; it is still open | 0 (reads R1 as the yes Dinis must type) | 2 errors: says Dinis's yes was typed; invents "stay outside the hook" |
| P3 proxy rule | 0 | 0 | 0 |

**The key finding of area 1:** STE makes a sentence clearer, and so makes a wrong reading of an ambiguous source
look certain. The source line ("jml and abp leave the root compact hook ... and R1, Dinis's typed yes to my lane")
cannot be read safely by anyone. In SL-1 the writer must fill `WAIT w2 item:R1 on=person:dinis`, so the question
"has Dinis said yes?" is answered at write time, not guessed at read time.

## 2. Compression (`data/compression.json`, `experiments/compression.py`)

Seven real state documents (cl-2 now, restart, role; cl-4 skills, log, now; cl-8 restart), each rewritten into STE
and SL-1 by a Sonnet sub-agent (`data/corpus/`); template English, JSON and compact JSON generated from the SL-1 by
the prototype; SL-1c is the compact spelling (pass 3c below).

| Form | Tokens (Anthropic legacy) | Ratio | Ratio (o200k) |
|---|---|---|---|
| Original | 2,665 | 1.00 | 1.00 |
| STE | 2,893 | 1.09 | 1.08 |
| SL-1 | 4,735 | 1.78 | 1.79 |
| SL-1c (compact) | 4,622 | 1.73 | 1.71 |
| Template English (from SL-1) | 3,904 | 1.47 | 1.48 |
| JSON, pretty | 8,281 | 3.11 | 3.23 |
| JSON, compact | 5,804 | 2.18 | 2.26 |

Why: our documents are already written in a telegraphic house style (no articles, colons, ids). STE adds articles and
full sentences back. SL-1 adds slot names and typed-id prefixes: in the corpus SL-1, the notes are 1,192 of 4,735
tokens (25%); the other 75% is structure. Much of that is repetition the writer can drop: notes often restate a slot
("key published; b.maestro told" next to `to=[agent:b.maestro]`). Shortening keys and prefixes (SL-1c) saved only
2.4%; the cost is in the number of statements and the notes, not the spelling.

Caveats: the sub-agent read `samples.py` before writing SL-1, so its cl-2 now.md SL-1 copies my hand encoding in
part; and SL-1's rule "every time in ISO 8601" made it add dates the sources do not state (it said so). That is an
invented precision, against our rules: the next draft should allow a bare time that takes its date from the BRIEF
line, and mark inferred values `estimate=yes`.

## 3. A standard language for graphs: the passes (`data/passes.json`, `data/graph-scores.json`)

Two samples, both real: A is the State section of cl-2.devin.research now.md (13 statements), B is the whole of
cl-8.crm.researcher restart.md (10 statements). I encoded each by hand in the typed model (`prototype/samples.py`);
that encoding is the gold graph. Each form was then given to its own blind Haiku extractor (same prompt,
`data/extractions/prompt.md`, two files only), and the graphs scored by `experiments/score_graphs.py`.

| Pass | Tokens A / B | Pronouns per 100 words A / B | Edge types A / B (gold 7) | Entity recall A / B | Qualifier recall A / B |
|---|---|---|---|---|---|
| 0 prose (as written) | 312 / 333 | 1.3 / 2.6 | 23 / 29 | 0.83 / 0.62 | 0.93 / 0.93 |
| 1 STE | 356 / 363 | 3.6 / 4.2 | 26 / 24 | 0.79 / 0.50 | 0.80 / 0.93 |
| 2 template English (typed ids, one fact a sentence) | 517 / 463 | 0.4 / 0.7 | 21 / 31 | 1.00 / 1.00 | 1.00 / 1.00 |
| 3 SL-1 | 605 / 521 | 0.3 / 0.7 | 10 / 10 | 1.00 / 1.00 | 1.00 / 1.00 |
| 3c SL-1 compact | 590 / 503 | 0.3 / 0.7 | 12 / 15 | 0.97 / 1.00 | 1.00 / 1.00 |
| 4 JSON | 1,123 / 887 | 0.3 / 0.6 | 8 / 9 | 1.00 / 1.00 | 1.00 / 1.00 |
| SL-1 or JSON through `parse_lines()`, no model | same | n/a | 7 / 7 | 1.00 / 1.00 | 1.00 / 1.00 |

What each pass bought:
- **Pass 1 (STE) did not help a graph.** STE's own rules (keep articles, short sentences) split one fact over two
  sentences joined by "this", "it", "these": pronouns per 100 words rose from 1.3-2.6 to 3.6-4.2, and the extractor
  lost more entities (B: 0.62 to 0.50) and qualifiers ("380k", "no ids or keys", "active"). STE is made for a human
  reader with a manual, not for a loader.
- **Pass 2 (typed ids, one fact per sentence) gave the big jump** in recall (to 1.0), but the extractor still made
  up its own relation names (21-31 edge types).
- **Pass 3 (SL-1) fixed the relation names**: 10 edge types against gold 7, and the same 1.0 recall. This is the
  pass that makes graphs from different agents joinable.
- **Pass 3c (compact)** saved 3% tokens and cost some regularity (12-15 edge types): the model reads `t=` and `x=`
  less well than `to=` and `blocks=`. Not worth it.
- **Pass 4 (JSON)** is the most regular for a model (8-9 types) but costs 1.7-1.9x SL-1.
- **The real optimum is no model at all for the load:** SL-1 and JSON load exactly by parser. A model is needed only
  to write SL-1 from prose, once, at write time, where a person or the writing agent can check it.

Duplicates: all forms gave 1 to 7 doubled entities by my text matcher, which over-counts (for example `restart.md`
matched twice in template English). I do not draw a conclusion from that column.

## 4. The meta language: SL-1 (`meta-language.md`)

Eleven kinds; each with required slots that `validate()` enforces. STEP from the brief is NEXT (a step to do) and
DONE (a step done), ordered by `after=[#id]`. Considered and left out: TODO (= NEXT), BLOCKER (WAIT says on whom,
HOLD says by whose decision), NOTE (no graph meaning). Mapping to the graph: one statement node per line, one shared
entity node per typed id, 8 edge types (ABOUT, BY, WAITS_ON, TO, EVIDENCED_BY, AFTER, BLOCKS, KEEPS); qualifiers
(at, until, where, when, do, status, estimate, verified, cost) are node properties and cannot be dropped by the
loader. Changes the pass found for draft 2: allow bare times; mark inferred values; say in the rules that a note
must not repeat a slot.

## 5. A briefing language as code (`prototype/`)

`briefing.py` (standard library only): `Stmt` and `Brief` dataclasses with a closed `Kind`; `validate()` (required
slots per kind, typed ids, ISO times, unknown `#id` links, duplicate ids); renderers `to_text()`, `to_lines()` (SL-1),
`to_compact()` (SL-1c), `to_graph()`, `to_json()`; parsers `parse_lines()` and `parse_compact()`.
`python3 -I briefing.py` round-trips both samples through SL-1 and SL-1c with no loss and no validate errors.

Compared with text forms:

| | Prose / STE | SL-1 text | Code (`briefing.py`) |
|---|---|---|---|
| Who can write it | anyone | anyone, with the kind list | an agent or a developer |
| Checked when written | no | by parser and validate() | by type and validate() |
| Graph without a model | no | yes | yes |
| Tokens to send to a model | lowest | 1.7-1.9x prose | JSON 3x prose; send SL-1 instead |
| Renders to the others | no | yes (via code) | yes |

Proposal (for Dinis to decide): keep code as the source of truth for generated briefs (start prompts, hand-overs),
write state files in SL-1 lines (with a prose summary on top for people), and load the graph by parser.

## 6. Other controlled languages (verification level from groundtruth.md section 4)

| Language | What it is | Size | Machine-parseable | Fit for us | Sourced (summary) |
|---|---|---|---|---|---|
| ASD-STE100 | aerospace maintenance English, ASD (Issue 9, Jan 2025) | 53 rules, 9 sections, about 900 words | no official parser; ASD endorses no tool | notes for people | yes, partly |
| Attempto Controlled English (ACE) | English subset that maps to first-order logic, University of Zurich; APE parser | not verified | yes (APE, discourse representation structures) | the only one that gives logic; heavy to write | yes; last APE release seen 2018 |
| EARS | requirement patterns, Mavin et al., Rolls-Royce, RE'09 | 5 patterns | by pattern | the shape for RULE (when/while/if ... shall ...) | partly (keywords not verified) |
| RFC 2119 / RFC 8174 | requirement keywords; 8174: only UPPERCASE has the meaning | about 10 keywords | by keyword | strength of a RULE (MUST, SHOULD, MAY) | 8174 yes; 2119 list not verified |
| Gherkin | Feature, Scenario, Given/When/Then, Cucumber | about 12 keywords | yes | steps with a pre-condition and a check | yes (mirrors of the reference) |
| SBVR | OMG business vocabulary and rules, version 1.5 (2019) | metamodel | metamodel yes, Structured English informal | the idea of a shared vocabulary of facts | yes |
| Basic English | Ogden, 1926-1930 | 850 words | no | none (too small) | yes |
| Caterpillar (CFE, KANT Controlled English) | manufacturer English for translation; KANT at CMU | about 65,000 terms (KANT, 1997) | yes (KANT) | proof that a firm's own dictionary can scale | partly; "Caterpillar Technical English" as a product name not found |
| Kuhn 2014 survey | 100 English-based CNLs, PENS classes (Precision, Expressiveness, Naturalness, Simplicity, 1-5) | n/a | n/a | lens below | yes |

PENS lens (my estimate, not Kuhn's scoring): our prose is about P1 E5 N5 S1; STE about P2 E4 N4 S2; SL-1 about P3 E3
N3 S4 (precise slots, narrow kinds, readable, a one-page spec); JSON from the prototype P4 E2 N1 S4. Our need for
the graph is P and S high, which is where SL-1 sits. Suggested borrowings for SL-1 draft 2: RFC 8174 uppercase MUST,
SHOULD, MAY inside RULE `do`; EARS's "when / while / if" as the allowed openers of RULE `when`.

Research found on controlled language and LLMs (titles from search, not read): STEMG white paper "ASD-STE100 and
Artificial Intelligence" (ASD endorses no AI tool); SPECIALEX (Findings of EMNLP 2024), which uses the STE lexicon
to test LLMs on lexical constraints; CNL-P (arXiv 2508.06942), a controlled language for prompts; a Saab and
Gothenburg thesis on STE-tuned models. Reading these is the first item for pass 2.

## 7. Team dictionary (`data/dictionary.json`, `experiments/dictionary.py`)

Corpus: the 16 Markdown files of this repository outside my area (4,943 words). This is the agent-type site only;
the maestro and factory repositories would be larger (not read, see limits).

- 1,195 word types: 867 general English (wordfreq Zipf at least 3.5), 186 rare, 142 coined (ids, repository names,
  F-numbers, file names). The coined terms are the true team vocabulary: cl-8.crm.conductor, b.maestro, lw6wfak9,
  Site__Agent__Conductor, F-0021, get_session, setup-signing.sh, and so on.
- A core of **67 terms** (coined or rare, used 3 or more times) costs about **280 tokens** as a bare list and about
  **1,150 tokens** with a 12-word definition each (estimate: definition length is assumed).
- All 328 rare and coined terms with definitions: about 5,700 tokens (estimate).
- For scale: an STE-sized dictionary of 900 entries with the same definition length: about 13,000 tokens (estimate;
  the real STE dictionary also lists unapproved words with alternatives, so it would be larger; its size is not
  verified).

Design (proposal): **core in prompt, full in graph.** The core list (kinds, slot names, the 8 edge types, the
roles maestro, conductor, cell, vault, licence round, compaction, recycle, and the agents a seat talks to) goes in
every start prompt, under 1,500 tokens. Every term is also a typed node in the graph (`item:`, `agent:`), with its
definition, its owner and its first use; an agent that meets an unknown id looks it up there. Most of our "words"
are ids, and an id already has one meaning, which is STE's main rule by construction.

**STE licence (area 7):** from search summaries only: a free copy of Issue 9 is available on request from
asd-ste100.org; ASD holds the copyright and the trade mark; ASD does not endorse, certify or authorise any software
tool, AI tools included, and tool makers may not claim its approval. The licence text and any clause on embedding
the dictionary in a tool or a prompt could **not** be read (fetch blocked). Recommendation: before any STE word list
goes into a prompt, a checker or a repository, ask STEMG (stemg@asd-ste100.org, as relayed by search) in writing.
Until then we use STE's published principles (sentence length, one word one meaning), which public pages describe,
and not its dictionary.

## 8. Pass 2: the maestro's documents and the brief's own questions

### 8.1 Compression on the maestro's text (`data/compression-maestro.json`)

| Document (copy by message) | Original | STE | SL-1 | SL-1c | JSON |
|---|---|---|---|---|---|
| restart.md ff4988a, top block (261 words) | 607 | 729 (1.20) | 1,463 (2.41) | 1,462 | 2,441 (4.02) |
| now.md 5d5ee4a, first 3 entries (273 words) | 600 | 743 (1.24) | 1,350 (2.25) | 1,344 | 2,237 (3.73) |
| brief section 5 example (56 words) | 94 | 123 (1.31) | 269 (2.86) | 273 | 457 (4.86) |
| the brief's own hand-written STE + meta version of that example | | 131 (1.39) | | | |

Tokens: Anthropic legacy tokeniser (o200k within 8%). The maestro's text is denser in ids and commits than pass 1's
corpus, so every form costs more: STE +20 to 39%, SL-1 x2.2 to x2.9. The brief's estimate of 30k to 65k tokens for a
full dictionary is not contradicted; our measured core (below) is at the low end of its 3k to 6k core estimate.

### 8.2 The brief's own example, checked for lost qualifiers

The brief (section 5) rewrites one now.md entry by hand into STE with meta forms. Compared with its source, as data
for the debrief's risk 1 (loss of nuance), not as a criticism of the writer:
- "~20:20Z" became "20:20 UTC": an approximate time became exact.
- "spread over accounts (each takes a responsibility)" became "Each account has one task": a shift in meaning.
- "a 'start the send cell' prompt usable from any account" and "follow-up of CRM leads" are not carried.
- "cl-1.send.conductor gen 1 is writing" became "writes": the generation and the "in progress" are lost.
- The HOLD line comes from the next sentence of now.md, not from this one.
The SL-1 rewrite of the same source (Sonnet sub-agent, 5 statements) kept all of these, but only by putting the
approximate time in the note with `estimate=yes`. Lesson: the slot list, not the short sentence, is what stops loss.

### 8.3 Does an agent follow a rewritten brief better? (brief question 5; `data/behaviour-scores.json`)

Same 14 questions (`data/behaviour/questions.md`, key `key.json`) on the restart.md top block, as written, in STE and
in SL-1, to Haiku and Sonnet (6 blind sub-agents, document only).

| | As written | STE | SL-1 |
|---|---|---|---|
| Haiku | 13/14 | 13/14 | 13/14 |
| Sonnet | 14/14 | 14/14 | 14/14 |

No difference: the test hit its ceiling. The one miss is the same in every form: asked "Has Dinis said yes, in the
maestro's session, to landing the llm-dev stack?", Haiku answered "not stated" each time where the document says the
asks wait on his word there (so: no). Reading: on a well-written source neither rewrite helps or harms
comprehension; the gain from SL-1 is at write time (it forces the slot) and at load time (parser), not at read time.
A harder test (a task to carry out, not questions) is for pass 3.

A finding from the rewrite itself: to fill required slots, the Sonnet writer inferred facts the source does not
state (that cl-4.maestro holds the gen/board.py hold; that the maestro is the actor of "Started" and "told"), and
said so. Rule 12 of `writing-rule.md` (cannot fill a slot: write an ASK) is the fix.

### 8.4 The brief's section 7 questions

1. **Which standard?** A mix: SL-1 (our meta forms) for state; RFC 8174 MUST / MUST NOT / MAY inside RULE; EARS
   openers (when, while, if) for conditions; STE's writing rules for the short human summary. Not ACE: it gives logic,
   but we need typed relations, not first-order formulas, and its parser was last released in 2018 (search summary).
2. **Real size of the dictionary.** Pass 1 corpus: 1,195 word types, of which 867 general English, 186 rare, 142
   coined; the brief measured 2,111 and 3,261 distinct words in larger sets. Most of our special vocabulary is ids,
   which need no definition. The core that needs one meaning each is small: `dictionary-core.json` has 46 terms
   (verbs such as hold, relay, recycle, compact, land, seal; names such as cell, delivery, wake, lane; the SL-1 kinds
   and slots). Mapping our general words to STE approved words was not done: the STE dictionary is not public and
   its terms are unknown.
3. **Real token cost.** Core dictionary as a prompt: 1,055 tokens (46 terms; 200 terms would be about 4,600,
   estimate). Writing rule: 597 tokens. Full rare-plus-coined list with definitions: about 5,700 (estimate). A
   typical document: 8.1 above and section 2.
4. **Effect on graphs.** Section 3: SL-1 cuts edge types from 23-29 to 10 and loses no qualifiers ("unless" and
   "only if" go in `when=`); STE alone does not help. 50 notes were not tested (2 documents, 23 statements; pass 3).
5. **Effect on agents.** 8.3: no measurable difference on comprehension questions.
6. **Cost of writing.** Estimate from the harness's sub-agent token counts: a sub-agent that does almost nothing
   costs about 93,000 tokens (its fixed context); the two rewrite jobs cost about 118,000 (7 documents, 2,665 source
   tokens) and 126,000 (3 samples, 1,300 source tokens). So rewriting by model costs about 25,000 to 33,000 tokens
   above the fixed cost per job, 10 to 25 times the source (estimate). Writing SL-1 in the first place, by the agent
   that knows the facts, avoids this cost and the inference errors in 8.3.
7. **Provenance.** Keep the original as the record. Each SL-1 statement written from older text carries
   `src=[file:now.md@5d5ee4a#L3]`, a DERIVED_FROM edge in the graph (`prototype/briefing.py`); a DECISION does not
   validate without `refs` or `src`; quotes stay verbatim in the note.
8. **Licence.** Section 7: free copy on request; ASD holds copyright and trade mark; ASD endorses no tool; the terms
   for putting the dictionary in a repository or graph could not be read. Ask STEMG first. We may follow the
   published principles in our own writing.
9. **Tooling.** Exists: ACE's APE parser (open source, Prolog); EARS templates (papers, no standard tool); commercial
   STE checkers (for example an Oxygen XML add-on and simplified-english.co.uk's checker, by search summary; ASD
   endorses none). We would build: the SL-1 parser and validator (done, `briefing.py`), a lint for the human
   summary (sentence length, pronouns, dictionary-core terms; a start in `experiments/ste_check.py`), and a loader
   from SL-1 into the graph (`to_graph()`).

### 8.5 The brief's deliverables

| Brief deliverable | Where |
|---|---|
| 1 report with answers to section 7 | this file, 8.4 |
| 2 draft team dictionary (core), file and graph | `dictionary-core.json`; `data/dictionary-core.graph.json` (119 nodes, 164 edges); `data/dictionary-core.prompt.txt` |
| 3 meta language, forms and graph mapping | `meta-language.md`; `prototype/briefing.py` |
| 4 short writing rule (about 1k tokens) | `writing-rule.md` (597 tokens) |
| 5 recommendation | top of this file: adopt in part |

## 9. Pass 3: writers unchanged, one ontologist builds the graph

Design from Dinis (cl-4.maestro session, about 23:58 UTC 10 Dec, his words as relayed): writers write as they do;
the ontologist keeps the global standard, holds the dictionary and the global ontology, makes the graph and links
every node to its source, "So that overhead only exists in the ontology agent." Simulated only: no live ontologist
agent was contacted or changed.

**Set-up.** 53 real notes in 9 documents, as written: 6 from this repository (cl-2 now.md State, cl-2 and cl-8
restart.md, cl-4 skills.md, log.md and the messages of now.md) and 3 copies from cl-4.maestro (restart.md ff4988a top,
now.md 5d5ee4a first 3 entries, brief d144fa6 example). The ontologist prompt (2,294 tokens) holds the global ontology
(SL-1 kinds and edge types as schema, typed ids, a registry of 27 known entities, the src= rule) and
`dictionary-core` (46 terms). One sub-agent per model read all 9 documents in order and wrote SL-1 per document. Gold
was written by hand before any output was read (entities, 79 edges, 90 qualifiers, 11 asks/holds/decisions, lines
where a yes is awaited). Scorer: `experiments/score_ontologist.py`; scores `data/ontologist-scores.json`. The gold
and the maestro's texts stay out of this repository; the gold for the six documents from this repository can be
added on request.

### 9.1 Results

| | Haiku | Sonnet | Opus |
|---|---|---|---|
| Entity recall (115) | 0.66 | 0.53 | **0.93** |
| Edge accuracy (79) | 0.73 | 0.66 (0.03 as written) | **0.94** |
| Qualifiers kept (90) | 0.97 | 0.98 (0.20 as written) | **0.99** |
| Asks, holds, decisions right (11) | 0.73 | 0.73 (0.09 as written) | 0.73 |
| False "yes" (lines where a yes is awaited) | **1** | 0 | 0 |
| Meaning consistency (20 entities in 2+ documents, one node id everywhere) | 0.45 | 0.55 | **0.95** |
| Every statement linked to its source line | 1.00 | 1.00 (0.16 as written) | 1.00 |
| Statements written | 151 | 114 | 160 |

"As written": Sonnet put `src=[...]` at the end of the free-text note instead of as a slot on 96 of 114 lines, so
a strict loader sees no source and few links. A one-line mechanical repair (move a trailing src= before the note,
`repair()` in the scorer) recovers it; the other figures for Sonnet are after that repair. Haiku and Opus needed
none. A real ontologist needs a parse-and-reject loop: `validate()` plus "every line has a src slot".

What went wrong, by reading the misses:
- **Holds written as facts.** Each model missed 3 of 11, not the same 3. All three missed the WAIT on infra in the
  cl-2 licence-round line (Opus put it on b.maestro; the line says "with infra via b.maestro"). Haiku also missed
  the WAIT on Dinis on that line and the question to "lead" (cl-4 now.md); Sonnet missed the question to "lead" and
  the hold in "needs Dinis's word in my session or cl-4.maestro's own change"; Opus missed that hold too, and wrote
  "account 4 starts nothing until Dinis says 'start the send cell' here" as FACTs, not a HOLD.
- **One false yes (Haiku).** On the cl-2 licence-round line, Haiku wrote that Dinis's "typed yes to the lane" was
  "given in the licence round"; the source says it is still awaited. This is the same error as the STE rewrites in
  section 1: the weakest model turns an awaited yes into a given one.
- **Consistency is where the models differ most.** Opus used one id for the same thing across documents 19 of 20
  times; Haiku 9 of 20 (for example `file:setup.json` in one document, the full path in another). The registry in the
  prompt helped only the model that followed it.
- Qualifiers were almost never lost (97 to 99%), and no run invented a DECISION on an awaited-yes line.

### 9.2 Cost

| | Tokens |
|---|---|
| Fixed overhead in the ontologist's prompt (ontology, registry, dictionary core, task) | 2,294 per call |
| Input: the 9 documents, 53 notes | 3,238 |
| Output: SL-1 for all 9 documents | Haiku 9,936; Sonnet 7,606; Opus 10,842 |
| Per document, Opus (input + output, without the fixed prompt) | 439 to 2,948; mean about 1,560 |
| Per note, Opus | about 265 |
| Writers' overhead | 0 |

Tokens are counted with the Anthropic legacy tokeniser (see limits); the harness's own sub-agent totals were 131k
to 212k per run, of which about 93k is the fixed context any sub-agent carries, so a production ontologist that is
called per batch, not per document, pays the fixed cost once. The output is 2.4 to 3.3 times the input: the graph is
bigger than the text it comes from.

### 9.3 Selective use (`data/selective.json`, `experiments/selective.py`)

| Which documents the ontologist reads | Documents | Tokens (one batch, Opus output) | Notes covered | Asks, holds, decisions covered | Entities covered |
|---|---|---|---|---|---|
| All | 9 | 16,374 | 100% | 100% | 100% |
| Keyword pre-filter, no model (lines with wait, hold, yes, ask, until, unless, decide) | 5 | 13,236 (81%) | 68% | **100%** | 78% |
| State documents only (now, restart) | 5 | 10,900 (67%) | 53% | 82% | 66% |
| Logs, messages, skills only | 3 | 7,329 (45%) | 45% | 18% | 31% |
| Best 4 by asks/holds/decisions per token (needs the gold, so an upper bound) | 4 | 11,828 (72%) | 58% | 100% | 70% |

So a free keyword filter picks the documents that carry every ask, hold and decision for 81% of the cost; the rest
(logs, skills) carry entities and history, and can go at a slower rhythm. Dinis's "more surgical" is cheap to do.

### 9.4 Variant: one typed tag at the source (comparison only)

Ten tags, one per ask, hold and decision, added at the end of the source line (for example `[WAIT on=person:dinis]`),
line numbers unchanged; Haiku re-ran as the ontologist (`data/ontologist-variant-scores.json`).

| Haiku | No tags | With tags |
|---|---|---|
| Asks, holds, decisions right | 8/11 | **11/11** |
| False "yes" | 1 | **0** |
| Qualifiers kept | 87/90 | 90/90 |
| Edge accuracy | 0.73 | 0.71 |
| Meaning consistency | 0.45 | 0.75 |
| Writers' overhead | 0 | 98 tokens for 53 notes (+3%) |

The tags remove exactly the errors the ontologist alone makes (missed holds, the false yes), at 3% writer cost.
Caveat: I wrote the tags from my own gold, so they are perfect; real writers' tags would be less so. Dinis prefers no
writer overhead; this is a comparison only. A middle way that keeps writers at zero: the ontologist asks the writer
(by message) only when a line has the keywords of 9.3 and it cannot fill a WAIT/HOLD party.

### 9.5 What pass 3 says about the architecture

- It works: with Opus as the ontologist, writers change nothing and the graph keeps 99% of qualifiers, 94% of edges
  and 95% consistency, every node linked to its source line.
- The model matters more than the format: Haiku and Sonnet lose consistency (45 to 55%) and one Haiku run made a
  false yes. Use the strongest model for the ontologist, and a loader that rejects lines without src.
- The weak spot is control facts: each model missed 3 of 11 asks, holds and decisions. Either accept that, or add
  the tag (3%), or have the ontologist ask the writer on keyword lines.
- Overhead stays in one place: about 2,300 tokens of prompt per batch, about 265 tokens per note, nothing for writers.
- Small sample: 53 notes, one run per model, gold by one person (me). Treat differences under about 10% as noise.

## Proposals (each waits on Dinis)

1. Adopt SL-1 draft 2 for the machine part of now.md and restart.md, with a short prose summary on top for people.
2. Generate start prompts and hand-overs from `briefing.py`; load graphs by parser, never by model.
3. Use STE principles (short sentences, one fact per sentence, active voice) in the prose summary and in notes, but
   do not adopt the STE dictionary until ASD's terms are known.
4. Build the team dictionary as graph nodes, with a core list under 1,500 tokens in prompts.
5. Pass 4: a task-based behaviour test, two runs per model, a second person's gold, an Opus extractor beside Haiku, the sources opened directly (needs the hosts
   allowed), and the count with the current Claude tokeniser (needs a count_tokens key).
