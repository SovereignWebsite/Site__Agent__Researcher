# F-0033 recommendation

Status: a recommendation for Dinis. Nothing is adopted until he says so.

## In one line

Keep the writers as they are; give one ontologist agent the dictionary, the global ontology and the job of making the
graph, on the strongest model, with a loader that rejects bad lines, fed by a free keyword pre-filter.

## The architecture

1. **Writers write as now.** No new format, no dictionary in their prompts, no extra tokens. Existing documents are
   not rewritten (rewriting by model costs 10 to 25 times the source and invents facts to fill slots).
2. **One ontologist.** It alone reads the team dictionary (`../../investigation/dictionary-core.json`) and the global
   ontology (`global-ontology.md`). It reads documents as written and writes SL-1 lines, one fact per line, each with
   `src=` pointing to the source line. The original text stays the record; the graph points back to it.
3. **On Opus.** In pass 3 the model mattered more than the format: Opus gave the same thing the same id 95% of the
   time against 45 to 55% for the others, and only the weakest model turned an awaited yes into a given one.
4. **Parse and reject.** The loader parses every line (`parse_lines()`), runs `validate()`, and rejects lines with no
   `src` slot or with an error; the ontologist rewrites only those. This catches format slips at once (in pass 3 one
   model put the source link inside the note on 96 of 114 lines).
5. **Keyword pre-filter.** A plain text search (wait, hold, yes, ask, until, unless, decide) picks the documents
   that carry asks, holds and decisions; the ontologist reads those first and often. In pass 3 it picked 5 of 9
   documents, which held every ask, hold and decision, for 81% of the tokens. Logs and skills can go at a slower
   rhythm.
6. **The graph loads by parser, never by model.** SL-1 to graph is exact and free.

## The option to decide after real use

**Typed tags at the source** for asks, holds and decisions only (for example `[WAIT on=person:dinis]` at the end of the
line). In pass 3 they took Haiku from 8 to 11 of 11 control facts and from one false yes to none, for 3% of the
writers' tokens. Dinis prefers no writer overhead, so this stays an option: run the architecture above, count the
asks, holds and decisions the ontologist gets wrong, and decide then. A middle way that keeps writers at zero: when a
line has the keywords but the ontologist cannot name the person or agent it waits on, it asks the writer.

## What not to do

- Do not rewrite state documents into STE: it costs 8 to 39% more tokens and did not improve graphs.
- Do not put the STE dictionary in any prompt, repository or graph until ASD's terms are known
  (`controlled-languages.md`).
- Do not put JSON in prompts: it costs 1.7 to 1.9 times SL-1 for no gain in extraction.

## Costs to plan for

| Item | Tokens |
|---|---|
| Ontologist fixed prompt (ontology, registry, dictionary core) | about 2,300 per batch |
| Per note (Opus, input plus output) | about 265 |
| Dictionary core if it grows to 200 terms | about 4,600 (estimate) |
| Writers | 0 (3% with the optional tags) |
