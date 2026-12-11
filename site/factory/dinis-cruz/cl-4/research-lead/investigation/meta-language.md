# SL-1: State Lines, a meta language for handovers and descriptions (draft 1)

Proposal by cl-4.research.lead@dinis, 10 Dec 2026. Status: draft for Dinis; nothing is adopted until he says so.
Code: `prototype/briefing.py` (typed model, renderers, parser). Examples: `prototype/samples.py` and `data/`.

## Why

Our state files (now.md, restart.md, outbox notes) mix five things in one bullet: what is done, what waits on whom,
what is a rule, what is a fact with its evidence, and when. A reader (human, model or graph loader) must guess which
is which. SL-1 puts each statement on one line, names its kind first, and puts every qualifier in a named slot, so
nothing is lost when the line becomes a graph node.

## Grammar

```
brief  := "BRIEF" SP agent-id SP "gen=" N SP "updated=" ISO-UTC NL { line NL }
line   := KIND SP id SP subject { SP slot "=" value } [ SP "--" SP note ]
KIND   := STATE | DONE | NEXT | WAIT | HOLD | ASK | DECISION | RULE | FACT | MSG | RISK
id     := short local id, unique in the brief (d1, w2, r3); other lines point to it as #d1
subject, entity values := typed id  type ":" name   (agent:, person:, file:, commit:, repo:, url:, item:)
value  := word | '"..."' | "[" v { "," v } "]"
note   := free text, plain English, one fact
```

## Kinds (eleven; each has required slots, checked by `validate()`)

| Kind | Means | Required slots | Graph |
|---|---|---|---|
| STATE | how a thing is now | subject, note | node STATE, ABOUT subject |
| DONE | a finished piece of work | subject, note | ABOUT, EVIDENCED_BY refs |
| NEXT | the next step (a STEP); order with after=[#id] | subject, note | AFTER edges make the plan a chain |
| WAIT | blocked on someone or something outside | subject, on, note | WAITS_ON on |
| HOLD | stopped by a decision or a rule (not by a missing input) | subject, by, note | BY |
| ASK | a question put to someone | subject, to, note | TO |
| DECISION | a choice made, by whom and when (Dinis's words verbatim in the note) | subject, by, at, note | BY, at as property |
| RULE | a standing instruction: if when, then do | subject, when, do | ABOUT, KEEPS |
| FACT | something true, with its source | subject, note (refs or verified=no) | EVIDENCED_BY |
| MSG | a message sent | subject, to, at, note | TO |
| RISK | something that can go wrong | subject, note | ABOUT |

STEP in the brief's list is NEXT here: a step not yet done is a NEXT, a step done is a DONE with the same subject.
Kinds we considered and left out: TODO (same as NEXT), BLOCKER (WAIT or HOLD, which say why), NOTE (no graph
meaning; use FACT or the note field), COST (a slot, not a kind).

## Slots

Edges (become typed graph edges): `by` BY, `on` WAITS_ON, `to` TO, `refs` EVIDENCED_BY, `after` AFTER,
`blocks` BLOCKS, `keep` KEEPS, `src` DERIVED_FROM (provenance: the source line, file@commit#Lnn), and the subject
ABOUT.
Qualifiers (stay on the statement node, never dropped): `at`, `until`, `where`, `when`, `do`, `status`,
`estimate=yes` (the house rule: every estimate is marked), `verified=yes|no`, `cost`.

## Example (Sample A, from cl-2.devin.research now.md; full file in data/)

```
BRIEF agent:cl-2.devin.research gen=1 updated=2026-12-09T16:21Z
DONE d1 item:signing-key to=[agent:b.maestro] refs=[commit:3f828e3] -- key published; b.maestro told
STATE s2 item:licence-round by=agent:jml at=2026-12-09T16:22Z status=open blocks=[#w1,#w2] -- jml and abp leave two items open
WAIT w2 item:R1 on=person:dinis -- Dinis's typed yes to my lane
RULE r1 agent:cl-2.devin.research when='context about 380k tokens' do='compact, not recycle' keep=[file:now.md,file:restart.md] estimate=yes
```

## Graph mapping

Each line is one statement node (label = KIND, properties = qualifiers + note). Each typed id is one entity node,
shared across lines and across briefs, so `person:dinis` is one node however many WAITs point at it (this is what
removes duplicates). A DECISION must carry `refs` or `src` to the original words. Edge types are the closed set above (9). A loader needs no model: `parse_lines()` then
`to_graph()`.

## Rules for writing SL-1

1. One fact per line. If the note has "and", ask whether it is two lines.
2. Every time in ISO 8601 UTC from `date -u` or the commit.
3. Every claim of work done carries refs (commit, file or URL).
4. Every estimate carries `estimate=yes`.
5. Notes are plain English (STE-style where it helps), no em dashes; quotes of Dinis stay verbatim in a DECISION note.
6. Typed ids, never pronouns ("he", "it", "this").
