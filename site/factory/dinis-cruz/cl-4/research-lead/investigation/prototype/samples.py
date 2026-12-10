"""Two real state documents, encoded by hand in the briefing language (the gold standard for the graph tests).

Sample A: cl-2.devin.research now.md, the State section (Site__Agent__Researcher dev, 9 Dec 2026).
Sample B: cl-8.crm.researcher restart.md, the whole file (Site__Agent__Researcher dev, 10 Dec 2026).
The source files are not changed; this is a reading of them. Where the source is ambiguous, the reading chosen is
marked with "reading:" in the statement text (see the report, section on ambiguity).
"""
from briefing import Brief, Stmt

A = Brief("agent:cl-2.devin.research", 1, "2026-12-09T16:21Z").add(
    Stmt("DONE", "d1", "item:signing-key", "key published; b.maestro told",
         refs=["commit:3f828e3", "file:site/keys/cl-2.devin.research.json"], to=["agent:b.maestro"]),
    Stmt("DONE", "d2", "item:area", "area set up",
         refs=["file:agent.json", "file:role.md", "file:restart.md", "file:setup.json", "file:now.md"]),
    Stmt("DONE", "d3", "item:every-prompt-lines", "every-prompt lines read; text from b.maestro",
         at="2026-12-09T16:20Z", refs=["agent:b.maestro"]),
    Stmt("STATE", "s1", "item:licence-round", "accountant and security pass", at="2026-12-09T16:22Z", status="pass",
         by="agent:accountant"),
    Stmt("STATE", "s2", "item:licence-round", "jml and abp leave two items open (reading: the hook and R1)",
         at="2026-12-09T16:22Z", status="open", by="agent:jml", blocks=["#w1", "#w2"]),
    Stmt("WAIT", "w1", "item:root-compact-hook", "root compact hook, with infra", on="agent:infra",
         where="via b.maestro"),
    Stmt("WAIT", "w2", "item:R1", "Dinis's typed yes to my lane", on="person:dinis"),
    Stmt("RULE", "r1", "agent:cl-2.devin.research", when="context about 380k tokens",
         do="compact, not recycle", keep=["file:now.md", "file:restart.md"], estimate=True),
    Stmt("WAIT", "w3", "item:lane-sentence", "lane sentence waits for Dinis's yes", on="person:dinis",
         where="this session", refs=["file:setup.json"], status="open"),
    Stmt("DONE", "d4", "item:drafts", "briefing.md, map.md, integrate.md drafted", at="2026-12-09T16:20Z",
         status="draft", refs=["file:briefing.md", "file:map.md", "file:integrate.md"]),
    Stmt("DONE", "d5", "repo:Site__Platform__Devin", "key and /briefing/, /map/, /integrate/ pages on dev",
         refs=["commit:ad75c8c", "commit:298cc46"], status="pass"),
    Stmt("DONE", "d6", "item:vaults-row", "vaults row on the map filled, no ids or keys", at="2026-12-09T16:21Z",
         refs=["agent:b.maestro", "file:map.md"]),
    Stmt("NEXT", "n1", "item:docs-pages",
         "read the docs pages marked index only (DeepWiki, blueprints, integrations); firm up pricing from the page"),
)

B = Brief("agent:cl-8.crm.researcher", 1, "2026-12-10T19:16Z").add(
    Stmt("NEXT", "n1", "item:read-context", "read role.md, now.md, setup.json and the conductor's lines",
         refs=["file:role.md", "file:now.md", "file:setup.json",
               "file:Site__Agent__Conductor/site/factory/dinis-cruz/cl-8/crm/start-prompts/_lines-every-prompt.md"]),
    Stmt("NEXT", "n2", "item:signing-key",
         "new generation makes its own key with tools/setup-signing.sh; publishes the key file alone in its own commit",
         after=["#n1"], refs=["file:tools/setup-signing.sh", "file:site/keys/cl-8.crm.researcher.json"]),
    Stmt("NEXT", "n3", "item:vault-lw6wfak9", "the conductor reseals the vault to the new key",
         by="agent:cl-8.crm.conductor", after=["#n2"]),
    Stmt("RULE", "r1", "item:push", when="before every push", do="run bash tools/check.sh; push to dev only"),
    Stmt("NEXT", "n4", "item:open-items", "carry on from the first open item in now.md", after=["#n3"],
         refs=["file:now.md"]),
    Stmt("RULE", "r2", "item:people-data", when="always", do="never put people data in Git"),
    Stmt("RULE", "r3", "agent:cl-8.crm.researcher", when="each turn start",
         do="read get_session external_metadata.context_usage.used_tokens"),
    Stmt("RULE", "r4", "agent:cl-8.crm.researcher", when="used_tokens at 380k",
         do="recycle in the title; hand-over at the top of restart.md; tell the conductor, who starts the successor",
         keep=["file:restart.md"], to=["agent:cl-8.crm.conductor"]),
    Stmt("RULE", "r5", "agent:cl-8.crm.researcher", when="used_tokens at 380k and Dinis is active in this session",
         do="compact instead; reload from restart.md and now.md", keep=["file:restart.md", "file:now.md"],
         blocks=["#r4"]),
    Stmt("RISK", "k1", "item:day-3-findings",
         "findings held in session are lost on a recycle unless the write yes has come and they are in the vault"),
)

SAMPLES = {"A": A, "B": B}
