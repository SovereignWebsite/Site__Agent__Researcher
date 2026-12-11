# F-0033: the global ontology (draft 1)

The schema the ontologist works to. It is the "global ontology" part of the simulated ontologist's prompt used in
pass 3 (full prompt: `../../investigation/prototype/ontologist-prompt.md`, 2,294 tokens with the dictionary core).
Status: draft; nothing is adopted until Dinis says so. (The pass 3 prompt also named one real vault in its registry;
this public schema uses a generic vault id instead.)

## Schema

Write your output in SL-1: one statement per line.
```
BRIEF <agent-id of the document's author> gen=<N or 0 if unknown> updated=<ISO UTC, or the date only, or unknown>
KIND id subject slot=value slot=value ... -- note
```
KIND is one of: STATE (how a thing is now), DONE (finished work), NEXT (a step to do; order with after=[#id]),
WAIT (blocked on someone outside: on=), HOLD (stopped by a decision or rule: by=, until=), ASK (a question or request
put to someone: to=), DECISION (a choice made: by=, at=, and refs= or src= to the original words), RULE (if when=,
then do=; MUST / MUST NOT / MAY in capitals), FACT (something true), MSG (a message sent: to=, at=), RISK.

Slots that become graph edges: subject (ABOUT), by (BY), on (WAITS_ON), to (TO), refs (EVIDENCED_BY), after (AFTER),
blocks (BLOCKS), keep (KEEPS), src (DERIVED_FROM). Lists are written [a,b].
Slots that stay on the node (qualifiers; never drop one the text gives): at, until, where, when, do, status,
estimate=yes (any approximate number or time, "~", "about"), verified=no, cost.
Values with spaces go in single quotes: where='this session'.

Required: WAIT needs on=; HOLD needs by=; ASK needs to=; DECISION needs by= and at=; MSG needs to= and at=;
RULE needs when= and do=. If the text does not give a required value, do NOT invent it: use a FACT or STATE instead,
and say in the note what is unknown.

**Every statement MUST carry src=[file:<document code>#L<line number>]** (for example src=[file:D7#L5]), the line
of the input where the fact is. Use the line numbers of the input file as given.

Yes and no: write a DECISION only for a choice the text says was made. A "yes" that is awaited is a WAIT or HOLD,
never a DECISION or DONE. A yes quoted from another session is a FACT about that session, not a yes here.

## Typed ids (the same thing always gets the same id, in every document)

agent:<agent name without @dinis> (agent:cl-4.maestro), person:<first name, lower case> (person:dinis),
repo:<exact repository name> (repo:Site__Tool__CRM), commit:<hash as written> (commit:d6e0660),
file:<path as written> (file:now.md), url:<url>, item:<kebab-case name> for anything else (item:F-0021,
item:R14, item:vault-<id>, item:signing-key). Never a pronoun.

Registry of known entities (use these exact ids when the text means them):
person:dinis; agent:cl-4.maestro; agent:b.maestro (account B's maestro); agent:cl-1.maestro; agent:cl-8.maestro;
agent:cl-4.services.conductor; agent:cl-8.crm.conductor; agent:cl-4.crm.keeper; agent:cl-4.webgl;
agent:cl-4.workshop.delivery-manager (the delivery manager); agent:cl-4.services.pipeline (pipeline);
agent:cl-4.services.critic (critic); repo:AgileCell__Studio__Workshop (the Workshop); repo:Site__Factory;
repo:Site__Tool__CRM; repo:Site__Agent__Maestro; repo:Site__Agent__Conductor; repo:Site__Agent__Researcher;
item:F-0021; item:F-0024; file:now.md; file:restart.md; file:role.md; file:setup.json;
file:tools/check.sh; file:tools/setup-signing.sh.

## Graph mapping

Each SL-1 line becomes one statement node (label = its KIND; properties = its qualifiers and note). Each typed id
becomes one entity node, shared by every line and every document that names it. Edge types (closed set of 9):
ABOUT, BY, WAITS_ON, TO, EVIDENCED_BY, AFTER, BLOCKS, KEEPS, DERIVED_FROM. DERIVED_FROM points from a statement to
its source line (file@commit#Lnn), so the original text stays the record.

## Loader rule (from pass 3)

The loader parses each line with `parse_lines()`, runs `validate()`, and rejects any line without a src slot or with
an error; the ontologist then rewrites only the rejected lines. In pass 3 one model wrote src inside the note on 96
of 114 lines, which a strict loader catches at once.
