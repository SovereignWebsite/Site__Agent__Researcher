# F-0033: a controlled language, a meta language and a team dictionary for agent state

Release 1.0, 11 Dec 2026. Research cell (AgileCell__Research__Lab), lead cl-4.research.lead@dinis.
Owner: Dinis Cruz.

## What F-0033 asked

Should the factory's agents write their state documents (now.md, restart.md, briefs, prompts, outbox notes, rules,
licence and decision records) in a controlled language such as ASD-STE100 (Simplified Technical English), with a team
dictionary and perhaps a small meta language on top? If so: how large is the dictionary, what does it cost in tokens,
and what does it do to the semantic knowledge graphs we build from those documents? Public pages and every
verbatim quote of a person were out of scope.

## The answer in one paragraph

Do not make the writers change. Our state documents are already terse: rewriting them into STE costs 8 to 39% more
tokens and does not make graphs better (in one test it made them worse, because STE's short sentences add pronouns).
A small meta language, SL-1 (one typed statement per line: STATE, DONE, NEXT, WAIT, HOLD, ASK, DECISION, RULE, FACT,
MSG, RISK, with typed ids and a source link), does make graphs regular, but costs about twice the tokens to write.
So put that cost in one place: an ontologist agent that alone reads the team dictionary and the global ontology,
reads the documents as written, and writes the graph in SL-1. Simulated on 53 real notes, an Opus ontologist found
93% of the named things and 94% of the links, kept 99% of the times and conditions, gave the same thing the same id
across documents 95% of the time, linked every node to its source line, and cost the writers nothing. Its weak spot:
about a quarter of the asks, holds and decisions came out as plain facts. A typed tag at the source fixes that for 3%
of the writers' tokens; whether to use it is a choice for after real use.

## The documents

| Document | What is in it |
|---|---|
| [findings.md](findings.md) | Passes 1 to 3: what we measured, how, the tables, and the limits |
| [recommendation.md](recommendation.md) | The architecture we recommend, step by step |
| [standard.md](standard.md) | The standard: SL-1, the global ontology, the dictionary core, the writing rule |
| [global-ontology.md](global-ontology.md) | The ontologist's schema and graph mapping |
| [briefing-as-code.md](briefing-as-code.md) | The briefs-as-code prototype (`briefing.py`) and how to run it |
| [controlled-languages.md](controlled-languages.md) | STE, ACE, EARS, RFC 2119/8174, Gherkin, SBVR, Basic English, Caterpillar/KANT, Kuhn's survey; the STE licence note |
| [release-notes.md](release-notes.md) | What is in this release, what is not, and what is next |
| [CHANGELOG.md](CHANGELOG.md) | Every commit of the work, with its id |

The full working report, scripts and data are in `../../investigation/` (report.md, experiments/, data/,
prototype/). Every number in this release can be re-run from there.

## Status

A recommendation. Nothing is adopted until Dinis says so.
