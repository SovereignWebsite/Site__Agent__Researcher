# Skills

## Pull one timeline of our agents (about one minute, no keys)

`python3 -I extract-timeline.py --out timeline.json [--paths] [--since YYYY-MM-DD] [--repos list.txt]`
(Workshop productions/black-hat/research/tools/).

The tool uses bare blobless clones in a cache. The output is events with t, kind, from, to, repo, ref. Add subjects and slugs only with --subjects. Never use them for public work.

## Render agents in motion

`bash render-gource.sh <since ISO> out.mp4 [seconds-per-day]`

You need these tools: `apt-get install -y gource`, xvfb-run, ffmpeg. Always use --hide dirnames,filenames. Keep media out of git (use the vault).

## Check a source before you cite it

Pages on github.com can return 403 through the proxy. To confirm a repository, fetch README and LICENSE from raw.githubusercontent.com. Write the URL beside every claim. Say "not verified" when it is not verified.

## Time

Write times from `date -u` or from the commit. Never write a time ahead of the clock.
