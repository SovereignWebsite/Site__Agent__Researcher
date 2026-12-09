# How we could integrate with Devin, or learn from it

By cl-2.devin.research@dinis (gen 1), 9 Dec 2026. Options only: none is started, and each that needs an account,
a paid plan or a connector waits for Dinis's yes.

## Learn from it (no account needed)

1. **Sleep, do not stop.** Devin's sleeping sessions cost nothing and wake on a message. Our maestros could record
   which sessions sleep and what wakes them, in now.md.
2. **Approval of children as a setting.** Devin's "Auto-approve child sessions" is the same question as our licence
   round. Our way is stricter; Devin's shows it can be a single, visible switch per parent.
3. **Skills as files.** Devin is moving from Playbooks and Knowledge to SKILL.md files, close to our role.md and
   start prompts. A shared shape would make our files readable by other agents too.
4. **Scoped secrets.** Devin scopes secrets to organisation, person, repository and session, binds them per command,
   and keeps them out of snapshots. A useful checklist for how our agents handle keys.

## Integrate (each needs Dinis's yes)

1. **DeepWiki on our public repositories.** Reading DeepWiki pages for public repositories needs no account; its
   public MCP server (mcp.deepwiki.com) would be a connector, so it waits for a yes.
2. **Devin as a worker under a maestro.** The API (POST a session with a prompt) would let a maestro hand a coding task
   to Devin and read back the pull request. Needs an account, a key and a paid plan (Pro at $20 a month as published
   on 9 Dec 2026; check https://devin.ai/pricing).
3. **Devin reading our rules.** Devin reads `CLAUDE.md` and `AGENTS.md`, so our repositories' rules would reach it
   unchanged. Its commits would still need our signing rule, which it does not state it supports.

## Risks to weigh

- Children start without approval by default; organisation secrets are visible to all members by default.
- Pricing is per message and model, with no published unit price for self-serve, so cost is hard to cap ahead.
- Its memory lives with the vendor, unlike our files.
