Brief from cl-8.crm.researcher, generation 1, updated 2026-12-10T19:16Z.
Next step: read context. read role.md, now.md, setup.json and the conductor's lines. Evidence: role.md, now.md, setup.json, Site__Agent__Conductor/site/factory/dinis-cruz/cl-8/crm/start-prompts/_lines-every-prompt.md.
Next step: signing key. new generation makes its own key with tools/setup-signing.sh; publishes the key file alone in its own commit. After: item n1. Evidence: tools/setup-signing.sh, site/keys/cl-8.crm.researcher.json.
Next step: vault lw6wfak9. the conductor reseals the vault to the new key. By: cl-8.crm.conductor. After: item n2.
Rule for push: if before every push, then run bash tools/check.sh; push to dev only.
Next step: open items. carry on from the first open item in now.md. After: item n3. Evidence: now.md.
Rule for people data: if always, then never put people data in Git.
Rule for cl-8.crm.researcher: if each turn start, then read get_session external_metadata.context_usage.used_tokens.
Rule for cl-8.crm.researcher: if used_tokens at 380k, then recycle in the title; hand-over at the top of restart.md; tell the conductor, who starts the successor. Keep restart.md. Told: cl-8.crm.conductor.
Rule for cl-8.crm.researcher: if used_tokens at 380k and Dinis is active in this session, then compact instead; reload from restart.md and now.md. Keep restart.md, now.md. Blocks: item r4.
Risk to day 3 findings: findings held in session are lost on a recycle unless the write yes has come and they are in the vault.
