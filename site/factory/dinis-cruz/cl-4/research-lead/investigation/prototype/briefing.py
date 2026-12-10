"""briefing.py: a briefing language written as code (prototype, cl-4.research.lead, 10 Dec 2026).

One typed statement model, three renderings:
  to_text()   plain English sentences from fixed templates (STE-style: one fact per sentence, active voice)
  to_lines()  the SL-1 meta language (one statement per line, see ../meta-language.md)
  to_graph()  nodes and typed edges (JSON), with every qualifier kept as a node property
and one parser, parse_lines(), so SL-1 text goes back to the same statements (round trip).

No dependencies beyond the Python standard library. Python 3.10+.
"""
from __future__ import annotations

import json
import re
import shlex
from dataclasses import dataclass, field, asdict
from typing import Literal, Optional

Kind = Literal["STATE", "DONE", "NEXT", "WAIT", "HOLD", "ASK", "DECISION", "RULE", "FACT", "MSG", "RISK"]
KINDS: tuple[str, ...] = ("STATE", "DONE", "NEXT", "WAIT", "HOLD", "ASK", "DECISION", "RULE", "FACT", "MSG", "RISK")

# Which slots each kind must fill. A brief that misses one does not build (validate()).
REQUIRED: dict[str, tuple[str, ...]] = {
    "STATE": ("subject", "text"),
    "DONE": ("subject", "text"),
    "NEXT": ("subject", "text"),
    "WAIT": ("subject", "on", "text"),
    "HOLD": ("subject", "by", "text"),
    "ASK": ("subject", "to", "text"),
    "DECISION": ("subject", "by", "at", "text"),
    "RULE": ("subject", "when", "do"),
    "FACT": ("subject", "text"),
    "MSG": ("subject", "to", "at", "text"),
    "RISK": ("subject", "text"),
}

# Slot -> graph edge type. Slots not listed here stay as properties of the statement node (qualifiers).
EDGE_SLOTS: dict[str, str] = {
    "subject": "ABOUT",
    "by": "BY",
    "on": "WAITS_ON",
    "to": "TO",
    "refs": "EVIDENCED_BY",
    "after": "AFTER",
    "blocks": "BLOCKS",
    "keep": "KEEPS",
    "src": "DERIVED_FROM",   # provenance: the original text this statement was written from (file@commit#Lnn)
}
QUALIFIER_SLOTS = ("at", "until", "where", "when", "do", "status", "estimate", "verified", "cost")


@dataclass
class Stmt:
    """One statement. Entity values use typed ids: agent:x, person:x, file:x, commit:x, repo:x, url:x, item:x."""
    kind: Kind
    id: str
    subject: str
    text: str = ""
    by: Optional[str] = None
    on: Optional[str] = None
    to: list[str] = field(default_factory=list)
    at: Optional[str] = None          # ISO 8601 UTC, e.g. 2026-12-09T16:22Z
    until: Optional[str] = None
    where: Optional[str] = None
    when: Optional[str] = None        # RULE condition
    do: Optional[str] = None          # RULE action
    status: Optional[str] = None      # pass, fail, open, done, draft
    keep: list[str] = field(default_factory=list)
    refs: list[str] = field(default_factory=list)
    after: list[str] = field(default_factory=list)
    blocks: list[str] = field(default_factory=list)
    estimate: bool = False            # the house rule: every estimate is marked
    verified: Optional[bool] = None
    cost: Optional[str] = None
    src: list[str] = field(default_factory=list)   # provenance, e.g. file:now.md@5d5ee4a#L3

    def validate(self) -> list[str]:
        errs = []
        if self.kind not in KINDS:
            errs.append(f"{self.id}: unknown kind {self.kind}")
        for slot in REQUIRED.get(self.kind, ()):
            if not getattr(self, slot):
                errs.append(f"{self.id}: {self.kind} needs '{slot}'")
        for slot in ("subject", "by", "on", *self.to, *self.refs, *self.keep, *self.src):
            v = getattr(self, slot) if slot in ("subject", "by", "on") else slot
            if v and ":" not in v and not v.startswith("#"):  # src values keep @commit#Lnn after the id
                errs.append(f"{self.id}: '{v}' is not a typed id (agent:, person:, file:, commit:, repo:, url:, item:)")
        if self.kind == "DECISION" and not (self.refs or self.src):
            errs.append(f"{self.id}: DECISION needs refs or src (a link to the original words)")
        if self.at and not re.fullmatch(r"\d{4}-\d{2}-\d{2}(T\d{2}:\d{2}(:\d{2})?Z)?", self.at):
            errs.append(f"{self.id}: at={self.at} is not ISO 8601 UTC")
        return errs


@dataclass
class Brief:
    agent: str
    generation: int
    updated: str
    statements: list[Stmt] = field(default_factory=list)

    def add(self, *stmts: Stmt) -> "Brief":
        self.statements.extend(stmts)
        return self

    def validate(self) -> list[str]:
        errs = [e for s in self.statements for e in s.validate()]
        ids = [s.id for s in self.statements]
        errs += [f"duplicate id {i}" for i in sorted({i for i in ids if ids.count(i) > 1})]
        known = set(ids)
        for s in self.statements:
            for ref in (*s.after, *s.blocks):
                if ref.startswith("#") and ref[1:] not in known:
                    errs.append(f"{s.id}: points to unknown statement {ref}")
        return errs

    # ---------- renderers ----------
    def to_lines(self) -> str:
        out = [f"BRIEF {self.agent} gen={self.generation} updated={self.updated}"]
        for s in self.statements:
            parts = [s.kind, s.id, s.subject]
            for k, v in asdict(s).items():
                if k in ("kind", "id", "subject", "text") or v in (None, [], False, ""):
                    continue
                if isinstance(v, list):
                    v = "[" + ",".join(v) + "]"
                elif v is True:
                    v = "yes"
                parts.append(f"{k}={_q(str(v))}")
            if s.text:
                parts.append("-- " + s.text)
            out.append(" ".join(parts))
        return "\n".join(out) + "\n"

    def to_text(self) -> str:
        out = [f"Brief from {_n(self.agent)}, generation {self.generation}, updated {self.updated}."]
        for s in self.statements:
            out.append(_sentence(s))
        return "\n".join(out) + "\n"

    def to_graph(self) -> dict:
        nodes: dict[str, dict] = {}
        edges: list[dict] = []

        def ent(i: str) -> str:
            if i.startswith("#"):
                return "stmt:" + i[1:]
            nodes.setdefault(i, {"id": i, "type": i.split(":", 1)[0]})
            return i

        for s in self.statements:
            sid = "stmt:" + s.id
            props = {k: getattr(s, k) for k in QUALIFIER_SLOTS if getattr(s, k) not in (None, False)}
            nodes[sid] = {"id": sid, "type": s.kind, "text": s.text, **props}
            for slot, etype in EDGE_SLOTS.items():
                v = getattr(s, slot)
                for target in (v if isinstance(v, list) else [v] if v else []):
                    edges.append({"from": sid, "type": etype, "to": ent(target)})
        return {"brief": {"agent": self.agent, "generation": self.generation, "updated": self.updated},
                "nodes": list(nodes.values()), "edges": edges}

    def to_json(self) -> str:
        return json.dumps({"agent": self.agent, "generation": self.generation, "updated": self.updated,
                           "statements": [{k: v for k, v in asdict(s).items() if v not in (None, [], False, "")}
                                          for s in self.statements]}, indent=1, ensure_ascii=False)


# ---------- SL-1c: the compact variant (optimisation pass; same model, shorter spelling) ----------
KEY_SHORT = {"refs": "r", "to": "t", "on": "o", "by": "b", "after": "a", "blocks": "x", "keep": "k", "where": "w",
             "status": "s", "until": "u", "estimate": "e", "verified": "v", "when": "if", "do": "do", "at": "at", "cost": "c", "src": "src"}
PREFIX_SHORT = {"agent:": "a:", "person:": "p:", "file:": "f:", "commit:": "c:", "repo:": "r:", "item:": "i:", "url:": "u:"}
LIST_SLOTS = ("to", "keep", "refs", "after", "blocks", "src")


def _short_id(v: str) -> str:
    for long, short in PREFIX_SHORT.items():
        if v.startswith(long):
            return short + v[len(long):]
    return v


def _long_id(v: str) -> str:
    for long, short in PREFIX_SHORT.items():
        if v.startswith(short):
            return long + v[len(short):]
    return v


def to_compact(brief: Brief) -> str:
    out = [f"BRIEF {_short_id(brief.agent)} {brief.generation} {brief.updated}"]
    for s in brief.statements:
        parts = [s.kind, s.id, _short_id(s.subject)]
        for k, v in asdict(s).items():
            if k in ("kind", "id", "subject", "text") or v in (None, [], False, ""):
                continue
            if isinstance(v, list):
                v = ",".join(_short_id(x) for x in v)
            elif v is True:
                v = "y"
            elif k in ("by", "on"):
                v = _short_id(v)
            parts.append(f"{KEY_SHORT[k]}={_q(str(v))}")
        if s.text:
            parts.append("-- " + s.text)
        out.append(" ".join(parts))
    return "\n".join(out) + "\n"


def parse_compact(text: str) -> Brief:
    inv = {v: k for k, v in KEY_SHORT.items()}
    lines = [l for l in text.splitlines() if l.strip()]
    _, agent, gen, updated = lines[0].split()
    brief = Brief(_long_id(agent), int(gen), updated)
    for line in lines[1:]:
        main, _, note = line.partition(" -- ")
        toks = shlex.split(main)
        args: dict = {}
        for t in toks[3:]:
            k, v = t.split("=", 1)
            k = inv[k]
            if k in LIST_SLOTS:
                args[k] = [_long_id(x) for x in v.split(",") if x]
            elif v == "y" and k in ("estimate", "verified"):
                args[k] = True
            else:
                args[k] = _long_id(v) if k in ("by", "on") else v
        brief.add(Stmt(kind=toks[0], id=toks[1], subject=_long_id(toks[2]), text=note.strip(), **args))
    return brief


# ---------- SL-1 parser (meta language back to statements) ----------
def parse_lines(text: str) -> Brief:
    lines = [l for l in text.splitlines() if l.strip() and not l.startswith("#")]
    head = shlex.split(lines[0])
    assert head[0] == "BRIEF", "first line must be BRIEF"
    kv = dict(p.split("=", 1) for p in head[2:])
    brief = Brief(head[1], int(kv["gen"]), kv["updated"])
    for line in lines[1:]:
        main, _, note = line.partition(" -- ")
        toks = shlex.split(main)
        kind, sid, subject = toks[:3]
        args: dict = {}
        for t in toks[3:]:
            k, v = t.split("=", 1)
            if v.startswith("[") and v.endswith("]"):
                args[k] = [x for x in v[1:-1].split(",") if x]
            elif v == "yes":
                args[k] = True
            else:
                args[k] = v
        brief.add(Stmt(kind=kind, id=sid, subject=subject, text=note.strip(), **args))
    return brief


# ---------- helpers ----------
def _q(v: str) -> str:
    return shlex.quote(v) if re.search(r"\s|['\"]", v) else v


def _n(i: Optional[str]) -> str:
    """Readable name for a typed id."""
    if not i:
        return ""
    if i.startswith("#"):
        return "item " + i[1:]
    t, _, v = i.partition(":")
    return {"person": v.capitalize(), "agent": v, "file": v, "commit": "commit " + v,
            "repo": v, "url": v, "item": v.replace("-", " ")}.get(t, v)


def _sentence(s: Stmt) -> str:
    when = f" at {s.at}" if s.at else ""
    est = " (estimate)" if s.estimate else ""
    refs = f" Evidence: {', '.join(_n(r) for r in s.refs)}." if s.refs else ""
    refs += f" Source: {', '.join(_n(r) for r in s.src)}." if s.src else ""
    subj = _n(s.subject)
    t = s.text
    body = {
        "STATE": f"State of {subj}: {t}{when}.",
        "DONE": f"Done: {subj}. {t}{when}.",
        "NEXT": f"Next step: {subj}. {t}.",
        "WAIT": f"{subj} waits for {_n(s.on)}: {t}.",
        "HOLD": f"{subj} is on hold by {_n(s.by)}: {t}.",
        "ASK": f"Question to {', '.join(_n(x) for x in s.to)} about {subj}: {t}",
        "DECISION": f"{_n(s.by)} decided{when}: {t}.",
        "RULE": f"Rule for {subj}: if {s.when}, then {s.do}." + (f" Keep {', '.join(_n(k) for k in s.keep)}." if s.keep else ""),
        "FACT": f"Fact about {subj}: {t}.",
        "MSG": f"Message{when} to {', '.join(_n(x) for x in s.to)}: {t}.",
        "RISK": f"Risk to {subj}: {t}.",
    }[s.kind]
    if s.where:
        body += f" Where: {s.where}."
    if s.until:
        body += f" Until: {s.until}."
    if s.by and s.kind not in ("HOLD", "DECISION"):
        body += f" By: {_n(s.by)}."
    if s.to and s.kind not in ("ASK", "MSG"):
        body += f" Told: {', '.join(_n(x) for x in s.to)}."
    if s.after:
        body += f" After: {', '.join(_n(x) for x in s.after)}."
    if s.blocks:
        body += f" Blocks: {', '.join(_n(x) for x in s.blocks)}."
    if s.status:
        body += f" Status: {s.status}."
    out = (body + est + refs).replace("..", ".")
    return out[0].upper() + out[1:]


if __name__ == "__main__":
    import os
    import sys
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    from samples import SAMPLES
    for name, brief in SAMPLES.items():
        errs = brief.validate()
        rt = parse_lines(brief.to_lines())
        ok = rt.to_json() == brief.to_json()
        okc = parse_compact(to_compact(brief)).to_json() == brief.to_json()
        print(f"{name}: {len(brief.statements)} statements, validate errors={len(errs)}, "
              f"round trip SL-1={'ok' if ok else 'FAIL'}, SL-1c={'ok' if okc else 'FAIL'}")
        for e in errs:
            print("  ", e)
    sys.exit(0)
