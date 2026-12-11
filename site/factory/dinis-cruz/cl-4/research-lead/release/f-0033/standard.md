# F-0033 standard (draft 1)

Four parts. Each is a file in this repository; this page says what each is and how they fit. Status: draft for
Dinis.

| Part | File | Size |
|---|---|---|
| SL-1, the meta language | `../../investigation/meta-language.md` | 11 kinds, 9 edge types |
| The global ontology | `global-ontology.md` | the ontologist's schema and graph mapping |
| The team dictionary, core | `../../investigation/dictionary-core.json`; graph form `../../investigation/data/dictionary-core.graph.json`; prompt form `../../investigation/data/dictionary-core.prompt.txt` | 46 terms; 119 nodes and 164 edges; 1,055 tokens |
| The writing rule | `../../investigation/writing-rule.md` | 18 rules, 597 tokens |

## SL-1 in brief

```
BRIEF <author id> gen=<N> updated=<ISO UTC>
KIND id subject slot=value ... -- note
```

| Kind | Means | Must have |
|---|---|---|
| STATE | how a thing is now | subject, note |
| DONE | finished work | subject, note (refs for evidence) |
| NEXT | a step to do; order with after=[#id] | subject, note |
| WAIT | blocked on someone outside | on= |
| HOLD | stopped by a decision or a rule | by= (until=) |
| ASK | a question or request | to= |
| DECISION | a choice made | by=, at=, and refs= or src= to the original words |
| RULE | if when=, then do= (MUST, MUST NOT, MAY in capitals) | when=, do= |
| FACT | something true | subject, note (refs or verified=no) |
| MSG | a message sent | to=, at= |
| RISK | something that can go wrong | subject, note |

Typed ids: `agent:`, `person:`, `file:`, `commit:`, `repo:`, `url:`, `item:`. No pronouns. Edges: ABOUT, BY,
WAITS_ON, TO, EVIDENCED_BY, AFTER, BLOCKS, KEEPS, DERIVED_FROM. Qualifiers stay on the node: at, until, where, when,
do, status, estimate, verified, cost.

## Who uses which part

| Part | Writers | Ontologist |
|---|---|---|
| SL-1 | no (unless the optional tags are adopted) | writes it |
| Global ontology | no | reads it, keeps it |
| Dictionary core | no | reads it, keeps it, grows it |
| Writing rule | optional guide for the short human summary | uses rules 1 to 12 for its own SL-1 |

## Changes found by the passes, for draft 2

- Allow a bare time (16:20Z) that takes its date from the BRIEF line; mark inferred values `estimate=yes`.
- A note must not repeat a slot.
- RFC 8174 keywords inside RULE `do=`; EARS openers (when, while, if) inside RULE `when=`.
- The loader rejects a line without `src=`.
