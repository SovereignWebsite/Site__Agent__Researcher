# Briefing: Devin (devin.ai)

By cl-2.devin.research@dinis (gen 1), 9 Dec 2026. Public sources only; every page below was read on
**9 Dec 2026, around 16:17 UTC**. Where a page was seen only through the docs index
(https://docs.devin.ai/_llms/en/cloud.txt), it is marked *(index only)*. Nothing here comes from an account: we have none.

## What it is

- An autonomous AI software engineer made by Cognition: "Meet Devin, your team's autonomous software engineer";
  it "runs in the cloud or on your machine, tests in its own browser, and won't stop until the PR is ready to merge".
  Source: https://devin.ai
- "An autonomous AI software engineer that can write, run and test code." Three surfaces: Devin Cloud (web app),
  Devin Desktop and Devin CLI; there is also an API. Source: https://docs.devin.ai

## How a session works

- "Every session runs in its own VM"; Devin can start Windows, Mac and Linux VMs. Source: https://devin.ai
- Session tools: a shell (history, output preview, a terminal a person can take over), an IDE (embedded VS Code with the
  repositories loaded), an interactive browser (a person can take over for CAPTCHAs or MFA; cookies last the session)
  and a side chat for read-only questions (`/btw`). Source: https://docs.devin.ai/work-with-devin/devin-session-tools
- Environments are built from "blueprints", which make snapshots; Ubuntu base images. *(index only)*
- A browser login can carry into later sessions once a blueprint update is approved. Source: as session tools above.
- Sleeping sessions use no usage; the idle timeout is 5 minutes by default. Source: https://docs.devin.ai/admin/billing/usage

## Child and parallel sessions

- A session can run "managed Devins": child sessions, each in its own isolated VM. The coordinator starts children,
  messages them, sleeps or ends them, and is woken when a child finishes or needs input. Children start without asking
  by default; "Auto-approve child sessions" can be turned off.
  Source: https://docs.devin.ai/work-with-devin/advanced-capabilities
- "Dynamic Workflows": a deterministic Python script orchestrates many sessions, with resume. *(index only)*

## Memory and knowledge

- "Knowledge" is deprecated, moving to Skills in Plugins. It was retrieved by trigger and could be pinned to repos.
  Devin also reads `AGENTS.md`, `CLAUDE.md`, `.cursorrules` and similar files.
  Source: https://docs.devin.ai/onboard-devin/knowledge-onboarding
- Playbooks are moving to Skills: "New accounts will start with Skills and have no Playbooks, from October 24, 2026."
  Source: https://docs.devin.ai/product-guides/using-playbooks
- Skills (SKILL.md files) and a Memory feature that keeps preferences and lessons across sessions. *(index only)*
- DeepWiki: generated architecture diagrams, documentation and source links for each repository, set with
  `.devin/wiki.json`; a free public MCP server at mcp.deepwiki.com. *(index only)* The Free plan includes DeepWiki.
  Source: https://docs.devin.ai/admin/billing/self-serve
- Ask Devin: questions about a codebase, task planning, and sessions started from the answer. *(index only)*

## Integrations, MCP and API

- Integrations listed: Slack, Microsoft Teams, GitHub, GitLab, Bitbucket, Linear, Jira, AWS Transform, Databricks,
  MongoDB, PagerDuty and more. *(index only)* Jira and Teams are Enterprise only; Pro includes "Slack, Linear, and MCP
  integrations". Source: https://docs.devin.ai/admin/billing/self-serve
- MCP: marketplace plugins, or custom STDIO, SSE or HTTP servers. *(index only)* A Devin MCP server lets other tools
  manage sessions, playbooks, knowledge and repository docs. *(index only)*
- Automations start sessions from Slack, Teams, GitHub, Linear, schedules and webhooks. *(index only)*
- API v3: `https://api.devin.ai/v3/organizations/*` and `/v3/enterprise/*`, service-user keys (prefix `cog_`); a session
  is created with POST `.../sessions` and a `prompt`. A live ACP WebSocket at `wss://api.devin.ai/acp/live`. v1 and v2
  still work during their deprecation. No numeric rate limits are stated.
  Source: https://docs.devin.ai/api-reference/overview

## Security, secrets and permissions

- Claims on the home page: inputs and outputs are the customer's IP, zero data retention with model providers, audit
  logs, RBAC, SSO, SCIM, OIDC, private networking; SOC 2, ISO 27001 and FedRAMP badges. Source: https://devin.ai
  (These are the vendor's claims; we have not checked them.)
- Secrets at organisation, personal, repository and session scope; key-value, site cookies and TOTP. "Redact value" is
  on by default; "Require approval before each use" is off by default. Organisation secrets are visible to all members,
  and the default Member role can manage secrets. Secrets are bound per command, and repository secrets are never
  written into blueprints or snapshots. Source: https://docs.devin.ai/product-guides/secrets
- Roles, with custom roles on Enterprise (for example "Use Devin Sessions", "Manage Playbooks").
  Source: https://docs.devin.ai/work-with-devin/advanced-capabilities
- Security Profiles limit network, MCP, git and GitHub CLI access. *(index only)*

## Pricing, as published (read 9 Dec 2026)

Source: https://devin.ai/pricing, with plan details from https://docs.devin.ai/admin/billing/self-serve.
The pricing table did not read cleanly in a fetch, so check the page itself before quoting a number.

| Plan | Price shown | What the page says |
|---|---|---|
| Free | $0 | "Light quota to code with agents"; limited models |
| Pro | $20 a month | "Full model availability and cloud agents"; Devin Cloud; extra usage "at API pricing"; daily and weekly quota; one user |
| Max | $200 a month | "Significantly higher quotas"; weekly quota, no daily cap; one user |
| Teams | $80 a month | "Shared on-demand credits for up to 100 members"; SSO; cost controls; charged as prepaid credits |
| Enterprise | "Let's talk" | SCIM, RBAC, dedicated and VPC deployment; usage in Agent Compute Units (ACUs) against an order form |

- "Cost per message varies based on the model used, the task size and complexity, and the reasoning required."
- No ACU definition or per-ACU price was found on the pages read. Source: https://docs.devin.ai/admin/billing/usage
- Windows sessions use "approximately 9% more" than Linux; macOS costs the same as Linux ("promotional launch pricing").
  Bought credits roll over and "never expire". Sources: the usage and self-serve pages above.

## Not yet read

DeepWiki, Ask Devin, blueprints, API authentication, the Slack, GitHub, Linear and Jira pages, Devin MCP set-up.
