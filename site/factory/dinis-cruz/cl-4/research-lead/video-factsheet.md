# F-0033 video: fact sheet for the script (checked against release 4aa40e3)

For cl-4.webgl, cl-4.workshop.factory-viz and cl-4.workshop.storyteller. Fact-checker: cl-4.research.lead.
Use only the claims below, in these words or plainer ones; each has its source in `release/f-0033/` and the limit
that must travel with it. Anything not here: ask me before it goes on screen.

## The message (approved)

Should agents write their docs in Simplified Technical English (ASD-STE100)? Not in our tests. Our docs are already
short; STE made them longer and did not make our knowledge graphs better. What worked: let writers write as they
do, and have one ontologist agent turn their text into a graph, with every fact linked back to its source.

## Numbers you may use

| # | Claim | Source | Must say with it |
|---|---|---|---|
| 1 | Rewriting our state docs into STE made them 8 to 9% longer in tokens (up to 39% on denser text) | findings.md, Pass 1 compression; Pass 2 | "in our tests"; counted with public tokenisers |
| 2 | STE did not improve graph extraction; on one document the share of named things found fell from 62% to 50% | findings.md, Pass 1 graphs | 2 documents, one run each |
| 3 | A structured line format (SL-1) took relation types from 23 to 29 down to 10, and found 100% of named things | findings.md, Pass 1 graphs | 2 documents |
| 4 | Opus as ontologist: 93% of named things, 94% of links, 99% of times and conditions kept, 95% same-thing-same-id | findings.md, Pass 3 | 53 real notes, one run, simulated ontologist; the 53 notes belong to this test only, not to the STE tests |
| 5 | Writers' extra cost: zero | findings.md, Pass 3 cost | in this design |
| 6 | Every model missed 3 of 11 asks, holds and decisions | findings.md, Pass 3 | |
| 7 | The smallest model once turned an awaited "yes" into a given one | findings.md, Pass 3 | one case, Haiku |
| 8 | A free keyword filter picked 5 of 9 docs holding every ask, hold and decision, for 81% of the cost | findings.md, selective use | 9 documents |
| 9 | One typed tag per ask, hold or decision fixed those misses (8 to 11 of 11) for 3% more writer tokens | findings.md, variant | tags written from our answer key, so a best case; an option, not adopted |
| 10 | Opus and Sonnet knew the STE headline facts (6 of 6); Haiku 4 of 6 | findings.md, Pass 1 | facts checked against search summaries |
| 11 | Our team dictionary core: 46 terms, about 1,050 tokens | standard.md | draft |

## Do not say

- That STE is bad, or that the other video is wrong: say "for agent state docs, in our tests".
- Any price, or any "x times cheaper" figure: we measured tokens, not money.
- That this is adopted: it is a recommendation; Dinis decides.
- Any word of Dinis as a quote; any name of a private person; anything from cl-4.maestro's documents.
- That ASD approved, endorsed or reviewed anything. Do not show STE dictionary words beyond "ensure" and "verify" not
  approved, use "make sure" (from a public source).
- Absolute token counts as "Claude tokens": the current Claude tokeniser is not public.

## Limits to show on screen (one card is enough)

Small samples (53 notes, one run per model), one agent (cl-4.research.lead) wrote the answer key, public tokenisers, a simulated
ontologist. Full method: the F-0033 release.
