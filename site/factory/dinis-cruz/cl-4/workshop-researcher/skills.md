# Skills

## Pull one timeline of our agents (about a minute, no keys)
`python3 -I extract-timeline.py --out timeline.json [--paths] [--since YYYY-MM-DD] [--repos list.txt]`
(Workshop productions/black-hat/research/tools/). Bare blobless clones in a cache; output events with t, kind, from,
to, repo, ref. Subjects and slugs only with --subjects, never for public use.

## Render agents in motion
`bash render-gource.sh <since ISO> out.mp4 [seconds-per-day]` (needs apt-get install -y gource, xvfb-run, ffmpeg).
Always --hide dirnames,filenames. Media stay out of git (vault).

## Check a source before citing it
github.com pages may return 403 through the proxy: confirm a repository by fetching README and LICENSE from
raw.githubusercontent.com. Write the URL beside every claim; say "not verified" when it is.

## Time
Write times from `date -u` or the commit, never ahead of the clock.
