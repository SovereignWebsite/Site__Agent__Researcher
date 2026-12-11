# F-0033: other controlled languages, and the STE licence note

Sources: web search result summaries (pages could not be opened from the session), listed in
`../../investigation/data/quiz/groundtruth.md`. "Sourced" below means two or more summaries agree or one names the
official site; it is probable, not certain. Nothing was filled from memory.

| Language | What it is | Size | Machine-readable | Fit for us |
|---|---|---|---|---|
| ASD-STE100 | Simplified Technical English for aerospace maintenance, kept by ASD (Issue 9, January 2025) | 53 writing rules in 9 sections; about 900 approved words | no official parser; ASD endorses no tool | its writing rules suit a short human summary; not the graph layer |
| Attempto Controlled English (ACE) | an English subset that maps to first-order logic (University of Zurich); APE parser | not sourced | yes | the only one that yields logic; heavy to write; last APE release seen 2018 |
| EARS | requirement sentence patterns (Rolls-Royce, 2009) | 5 patterns | by pattern | its openers (when, while, if) for RULE conditions |
| RFC 2119 / RFC 8174 | requirement keywords; RFC 8174: only capitals carry the meaning | about 10 keywords | by keyword | MUST, MUST NOT, MAY in RULE |
| Gherkin | Given / When / Then, Cucumber | about 12 keywords | yes | steps with a condition and a check |
| SBVR | OMG business vocabulary and rules, version 1.5 (2019) | a metamodel | the metamodel | the idea of one shared vocabulary of facts |
| Basic English | Ogden, 1926 to 1930 | 850 words | no | none: too small |
| Caterpillar (CFE; KANT controlled English at CMU) | a manufacturer's English for translation | KANT: about 65,000 terms (1997) | yes (KANT) | shows a firm's own dictionary can scale; "Caterpillar Technical English" as a product name was not found |
| Kuhn 2014 survey | 100 English-based controlled languages; PENS (Precision, Expressiveness, Naturalness, Simplicity, 1 to 5) | | | the lens below |

**PENS lens (our estimate, not Kuhn's scoring).** Our prose: about P1 E5 N5 S1. STE: P2 E4 N4 S2. SL-1: P3 E3 N3 S4.
JSON from the prototype: P4 E2 N1 S4. A graph needs precision and simplicity, which is where SL-1 sits.

**What we borrow.** RFC 8174 keywords and EARS openers inside SL-1 RULE lines. Nothing else is adopted.

**Research seen (titles from search, not read):** the STE maintenance group's white paper on STE and AI (ASD endorses
no AI tool); SPECIALEX (Findings of EMNLP 2024), which uses the STE lexicon to test models on word constraints;
CNL-P (arXiv 2508.06942), a controlled language for prompts; a university thesis on models tuned on STE.

## The STE licence note

From search summaries only:
- A free copy of the current issue can be asked for at asd-ste100.org.
- ASD holds the copyright and the trade mark.
- ASD does not endorse, certify or authorise any software tool, AI tools included, and tool makers may not claim its
  approval.
- The licence text, and any clause on putting the dictionary in a tool, a prompt, a repository or a graph, could not
  be read.

So: this release does not embed the STE dictionary, and no part of it should go into a prompt, a repository or a
graph until ASD's maintenance group has said in writing that it may. We follow only STE's published principles
(sentence length, one word with one meaning), which public pages describe. Our own `dictionary-core.json` is ours: it
defines our terms from our own documents and copies nothing from STE.
