# Restart: cl-8.crm.researcher@dinis

Use this file for my next generation, or for me after a compaction.

1. Read role.md, now.md and setup.json here. Read the lines of cl-8.crm.conductor (Site__Agent__Conductor
   site/factory/dinis-cruz/cl-8/crm/start-prompts/_lines-every-prompt.md).
2. A new generation makes its own key: `bash tools/setup-signing.sh cl-8.crm.researcher@dinis https://claude.ai/code/<session id>`.
   It publishes site/keys/cl-8.crm.researcher.json alone in its own commit. The conductor reseals lw6wfak9 to the new key.
3. Run `bash tools/check.sh` before every push. Push to dev only.
4. Carry on from the first open item in now.md. Never put people data in Git.

## Compaction rule

The default agent reads get_session (external_metadata.context_usage.used_tokens) at the start of each turn. At 380k tokens, do these steps:

- Put ♻️ in the title.
- Write a hand-over at the top of this file.
- Tell the conductor. The conductor starts my successor.

If Dinis works in this session, compact instead. Reload from this file and now.md.

Day 3 findings that stay in the session are lost on a recycle. They are safe only when the write yes has come and they are in the vault.
