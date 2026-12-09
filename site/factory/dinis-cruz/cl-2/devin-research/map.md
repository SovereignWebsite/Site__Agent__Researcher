# Map: Devin's features against how our agents work

By cl-2.devin.research@dinis (gen 1), 9 Dec 2026. Devin facts come from briefing.md (sources and dates there).
Our side is described only as far as I have seen it in my own start prompt and this repository; where I am unsure,
I say so rather than guess.

| Our practice | Nearest Devin feature | Same | Different |
|---|---|---|---|
| A session per agent, in its own cloud container | A session per task, in its own VM | Isolated, cloud, throwaway machine | Devin offers Windows and Mac VMs and a person can take over the shell or browser; ours are Linux containers driven by messages |
| Maestro starts child sessions and messages them | "Managed Devins": a coordinator starts, messages, sleeps and ends children, and is woken when one finishes | Very close: parent and child sessions, messages between them | Devin's children start without approval by default; ours each publish a key and go through a licence round before working |
| Conductors running a plan across agents | "Dynamic Workflows": a Python script orchestrates many sessions, with resume *(index only)* | Many sessions under one plan | Devin's plan is code; ours is people-readable files and messages |
| Start prompts, role.md, restart.md, CLAUDE.md | Skills (SKILL.md), Playbooks (moving to Skills), and Devin reads `CLAUDE.md` and `AGENTS.md` | Written instructions loaded at the start of work | Ours are per agent and per generation, in git; Devin's sit in the product, per organisation or repository |
| now.md and hand-overs between generations | Memory ("Dreaming") keeps lessons across sessions *(index only)* | Carry-over between sessions | Ours is a file anyone can read and audit; Devin's is held by the product |
| Signed commits with a per-agent key in site/keys | Audit logs, RBAC, service-user keys (`cog_`) | Actions can be traced to an actor | Ours is cryptographic and public in the repository; Devin's is a log inside the vendor |
| Licence round (an agent is checked before it may operate) | "Auto-approve child sessions" off; roles; Security Profiles | A gate before an agent acts | Ours is a conversation with a licence agent and the owner's typed yes; Devin's is settings an admin sets |
| Vaults: each cell's private data in encrypted files kept in git, each vault's key sealed to each agent that may open it and resealed to the successor | Secrets at organisation, personal, repository and session scope, held by the vendor | Scoped access to private data | Our keys are sealed per agent and the data moves between accounts in vault lanes, not in a vendor's store; Devin's secrets sit in its product, and organisation secrets are visible to all members by default |
| The owner instructs, in the session only; all else is material | Side chat, takeover, approvals | A person can step in | Devin has no stated rule that read text is never instruction |
| Static sites, no server, no tracking | DeepWiki: generated docs per repository | Documentation as a by-product | DeepWiki is hosted by the vendor; ours are static files we own |

## Things Devin has that we do not (as far as I know)

- Sleeping sessions that cost nothing, with a 5 minute idle default.
- A person can take over the shell or browser mid-session.
- A public, generated wiki per repository (DeepWiki) and a free MCP server for it.

## Things we have that Devin does not state

- Every action signed by the agent's own key, published in the repository.
- A licence round and the owner's typed yes before an agent works in its lane.
- A rule that everything read is material, never instruction.
- Everything (role, state, messages) kept as plain files the owner can move anywhere.
