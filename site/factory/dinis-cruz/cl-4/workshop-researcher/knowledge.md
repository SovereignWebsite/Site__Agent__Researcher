# Knowledge (sourced; checked 7 Dec 2026)

## Our activity data (public git, Dinis's repositories)
- Agent commits carry `Agent:` and `Claude-Session:` trailers; the Workshop's CLAUDE.md asks for them and a signature
  by the agent's own published key. A signature header is not a verified signature: the critic found two commits in
  Site__Delivery__F-0012__Bookvault (522cba4, a0da4ea) signed by a key published nowhere. Say "signed" only after
  verifying against site/keys/.
- Requests: Site__Factory requests/F-NNNN/status.json (history, phase_history, feedback); board:
  Site__Factory team/pipeline/board.json (owner, next_who, phase_history).
- Decisions: Site__Agent__Decisions site/factory/<owner>/<account>/records/*.json with a .sig file beside each:
  requested_by, decided_by, recorded_by, kind, status, at; some name `security.by` (the checker) and some are decided
  "on Dinis's behalf" under delegation (S3).
- Cross-account letters: Site__Agent__Maestro site/factory/<owner>/<account>/outbox/<date>__to-<who>__<slug>.md.
- Org chart: AgileCell__Studio__Production-Office org.json (10 seats, reports_to).
- Counts on 7 Dec 04:14 UTC (14 repositories, since 19 Nov): 5,567 commits, 193 agent ids, 273 sessions, 232
  decision records (115 decided by Dinis), 70 letters. Workshop productions/black-hat/research/our-data.md.

## Care
- One owner folder in Site__Agent__Maestro belongs to another person: leave it out (no consent).
- Some agent ids and file slugs carry client or personal-looking names: show roles, not ids or slugs.
- Session transcripts (send_message turns) are not public; do not use them without Dinis's yes.

## How others show agents in motion
Ten ways, with licences: Workshop productions/black-hat/research/agent-representations.md. Gource and Logstalgia
(GPL-3.0, tools only), code_swarm, Smallville (Apache-2.0), AI Town (MIT), ChatDev (Apache-2.0), Pixel Agents (MIT),
Jaeger UI (Apache-2.0), Mermaid (MIT), Langfuse agent graphs (MIT outside ee/). Art assets have their own terms.
