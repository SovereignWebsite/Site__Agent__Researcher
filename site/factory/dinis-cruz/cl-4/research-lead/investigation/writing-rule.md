# Writing rule for agent state documents (draft 1, for Dinis; not adopted)

Applies to: now.md, restart.md, role.md, agent.json text, briefs, start, wake and scheduled prompts, outbox notes,
rules files, licence and decision records. Not to: public pages, articles, talks, and any verbatim quote.

## The machine part: SL-1 lines
1. Write each fact as one SL-1 line: `KIND id subject slot=value ... -- note` (meta-language.md).
2. Use one of 11 kinds: STATE, DONE, NEXT, WAIT, HOLD, ASK, DECISION, RULE, FACT, MSG, RISK.
3. Name every thing by its typed id: agent:, person:, file:, commit:, repo:, url:, item:. No pronouns.
4. Put who in a slot: `on=` for WAIT, `by=` for HOLD and DECISION, `to=` for ASK and MSG.
5. Put every condition in a slot: `when=`, `until=`, `where=`. Do not hide "unless" or "only if" in the note.
6. Give the time as ISO 8601 UTC from `date -u` or the commit. If you do not know the date, leave `at` out.
7. Give evidence: `refs=[commit:...]` for work done; `src=[file:x@commit#Lnn]` for the text you wrote from.
8. Mark every number you did not measure with `estimate=yes`.
9. In a RULE, write MUST, MUST NOT or MAY in capitals (RFC 8174), and open `when=` with when, while or if (EARS).
10. A DECISION keeps the person's words verbatim in the note, and links to them.
11. Do not repeat a slot in the note.
12. If you cannot fill a required slot, you do not know the fact yet: write an ASK, not a guess.

## The human part: a short summary on top
13. At most six sentences. One fact per sentence. At most 20 words for an instruction, 25 for a description.
14. Instructions in the imperative ("Read now.md."). Active voice. Simple tenses.
15. Use the words in dictionary-core.json with their one meaning ("hold" is not "pause").
16. Plain British English, no em dashes.

## Check before you push
17. `python3 -I prototype/briefing.py` style check: the file parses and `validate()` returns no errors.
18. The summary says nothing the SL-1 lines do not say.
