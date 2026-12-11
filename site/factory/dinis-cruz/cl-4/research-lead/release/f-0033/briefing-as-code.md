# F-0033: briefs as code (`briefing.py`)

A prototype of a briefing language written as typed Python. One statement model, three renderings, two parsers.
File: `../../investigation/prototype/briefing.py` (standard library only, Python 3.10 or later). Examples:
`../../investigation/prototype/samples.py` (two real state documents encoded by hand).

## What it does

| Part | What it is |
|---|---|
| `Stmt`, `Brief` | dataclasses; `Kind` is a closed set of 11 |
| `validate()` | required slots per kind, typed ids, ISO times, links to unknown `#id`, duplicate ids, a DECISION without a link to the original words |
| `to_text()` | plain English, one fact per sentence, from fixed templates |
| `to_lines()` / `parse_lines()` | SL-1 out and back in, without loss |
| `to_compact()` / `parse_compact()` | a shorter spelling of SL-1 (saves about 3% tokens; not recommended, models read it less well) |
| `to_graph()` | nodes and typed edges as JSON; qualifiers kept on nodes; `src` becomes DERIVED_FROM |
| `to_json()` | the statements as JSON |

## Run it

```
cd site/factory/dinis-cruz/cl-4/research-lead/investigation/prototype
python3 -I briefing.py
```
Expected: both samples validate with no errors and round-trip through SL-1 and SL-1c.

Check an SL-1 file:
```
python3 -c "import sys; from briefing import parse_lines; b=parse_lines(open(sys.argv[1]).read()); print(len(b.statements), b.validate())" <file>
```

Build a brief in code:
```python
from briefing import Brief, Stmt
b = Brief("agent:cl-4.research.lead", 1, "2026-12-11T00:10Z").add(
    Stmt("WAIT", "w1", "item:f-0033-adoption", "adoption of the recommendation", on="person:dinis"),
    Stmt("DONE", "d1", "item:f-0033-release", "release written", refs=["commit:d0a9e55"]),
)
assert not b.validate()
print(b.to_lines()); print(b.to_text()); print(b.to_graph())
```

## Compared with text

| | Prose | SL-1 text | Code |
|---|---|---|---|
| Checked when written | no | parser and validate() | types and validate() |
| Graph without a model | no | yes | yes |
| Tokens to send to a model | lowest | about 1.7 to 2.9 times prose | JSON 2.2 to 4.9 times prose; send SL-1 instead |

Use: generate start prompts and hand-overs from code where a program writes them; the ontologist's output is SL-1,
which this module loads.
