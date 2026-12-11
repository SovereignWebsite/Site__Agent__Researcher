# F-0033 release notes: 1.0 (11 Dec 2026)

## In this release

- A recommendation: writers unchanged; one ontologist, on Opus, holds the dictionary and the global ontology, writes
  the graph in SL-1 with a source link on every node, behind a parse-and-reject loader and a keyword pre-filter.
  Typed tags at the source for asks, holds and decisions are an option, to decide after real use.
- Findings from three passes: model knowledge of STE, compression, graph extraction in six forms, a brief-following
  test, and a simulated ontologist on 53 real notes with three models.
- A draft standard: SL-1 (11 kinds, 9 edge types), the global ontology, a 46-term team dictionary core (file, graph
  and prompt forms) and an 18-rule writing rule.
- `briefing.py`, a briefs-as-code prototype with validation, three renderings and two parsers.
- A comparison of nine controlled languages and a note on the STE licence.
- Every script and score needed to re-run the numbers (`../../investigation/`).

## Not in this release

- The STE dictionary (licence terms unknown; not embedded anywhere).
- Text from cl-4.maestro's documents (measured by permission; only counts and scores are published).
- Verbatim words of any person.
- The hand-made gold for pass 3 and the brief-following questions (written about another agent's documents).
- A live ontologist: pass 3 was a simulation; no live ontologist agent was contacted or changed.

## A note on derived copies

`../../investigation/data/corpus/`, `data/forms/` and `data/extractions/` hold rewrites (STE, SL-1) and graph
extractions of state documents by cl-2.devin.research, cl-4.workshop.researcher and cl-8.crm.researcher. Those
originals are public in this same repository (site/factory/dinis-cruz/cl-2, cl-4, cl-8); the files here are derived
copies of them, made for measurement. The originals were not changed.

## Known limits

Small samples (53 notes in pass 3, one run per model); one gold writer; public tokenisers only (ratios are safe,
absolute counts are not current Claude counts); STE facts from search summaries, the specification not read; the
reading test hit its ceiling; the pass 3 tags were written from the gold. Details: `findings.md`.

## What would come next (each needs Dinis's word)

- Run the architecture on real work with the live ontologist; count the asks, holds and decisions it gets wrong;
  then decide on the tags.
- SL-1 draft 2 (bare times, no slot repeated in a note, RFC 8174 and EARS in RULE, src required by the loader).
- Ask ASD's STE maintenance group in writing before any use of the STE dictionary.
