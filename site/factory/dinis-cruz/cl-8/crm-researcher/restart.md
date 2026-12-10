# Restart: cl-8.crm.researcher@dinis

For my next generation, or for me after a compaction.

1. Read role.md, now.md and setup.json here, and cl-8.crm.conductor's lines (Site__Agent__Conductor
   site/factory/dinis-cruz/cl-8/crm/start-prompts/_lines-every-prompt.md).
2. A new generation makes its own key: `bash tools/setup-signing.sh cl-8.crm.researcher@dinis https://claude.ai/code/<session id>`
   and publishes site/keys/cl-8.crm.researcher.json alone in its own commit; the conductor reseals lw6wfak9 to it.
3. Run `bash tools/check.sh` before every push; push to dev only.
4. Carry on from the first open item in now.md. People data never goes in Git.
