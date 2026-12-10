# Controlled language, meta language and team dictionary: first full pass

cl-4.research.lead@dinis gen 1, Research cell (proposed). 10 to 11 Dec 2026. Status: report for Dinis; nothing here
is adopted until he says so.

## Read this first: limits of this pass

1. **The brief was not read.** add_repo for Site__Agent__Maestro__Claude__4 and site__agent__maestro was refused by
   this session's permission check (23:36Z). I worked from the task list cl-4.maestro sent, and used the state
   documents in this repository (cl-2, cl-4, cl-8 areas) as the corpus instead of the maestro's now.md, restart.md
   and outbox notes. Re-running on those needs only the files copied into `data/corpus/` and the scripts run again.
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

## Proposals (each waits on Dinis)

1. Adopt SL-1 draft 2 for the machine part of now.md and restart.md, with a short prose summary on top for people.
2. Generate start prompts and hand-overs from `briefing.py`; load graphs by parser, never by model.
3. Use STE principles (short sentences, one fact per sentence, active voice) in the prose summary and in notes, but
   do not adopt the STE dictionary until ASD's terms are known.
4. Build the team dictionary as graph nodes, with a core list under 1,500 tokens in prompts.
5. Pass 2 of this investigation: the maestro's real documents (needs read access or copies), a larger sample with
   two extractor runs per form, an Opus extractor beside Haiku, the sources opened directly (needs the hosts
   allowed), and the count with the current Claude tokeniser (needs a count_tokens key).
