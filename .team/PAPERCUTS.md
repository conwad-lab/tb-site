# Papercuts

One line per step that failed or needed a workaround, appended by the Builder (or Codex as builder) in the same commit as the work. The Judge logs its own under `## Papercuts` in its review file instead. The weekly retro (`.claude/skills/agent-team/team/CLOUD.md` § Routines) reads them and proposes fixes under **Förslag**; only the routine changes the status.

Format: `YYYY-MM-DD | role | what failed | workaround | status`, where status is `open`, `proposed <date of the Förslag row>`, `fixed <PR link>` or `dropped <date>`.

## Lines

2026-11-14 | Builder (Claude) | link check: 7 external hrefs (mondmodel.com, the r2.dev sample PDF, transformationbeyond.se, dignami.com/en, /en/proof ×2) return curl 000 from the cloud session (network policy); the fonts.googleapis.com CSS URL returns 200 | listed as **not checked** in the PR; the live-page Operatör check after merge covers them | proposed 2026-11-16

## Retro

<!-- The routine appends one line per week: YYYY-Www | Codex fixed <n> | Judge fixed <n> | failed @codex tasks <n> | escalations <n> | papercuts open <n> | cards <n> | human wait <h> h
     `cards` and `human wait` come from the card log on the PRs (CLOUD.md § Human approval 1); `human wait` is the hours inside that week of cards on Judge-approved PRs. -->
2026-W46 | Codex fixed 1 | Judge fixed 3 | failed @codex tasks 5 | escalations 0 | papercuts open 0 | cards 2 | human wait ≥0.1 h (#34: kortloggen saknar kortets starttid)
2026-11-17 | builder | `gh pr view` fails (GraphQL 403 in cloud sessions) | REST `gh api repos/…/pulls/25` | open
2026-11-17 | builder | @codex build task on issue #49 got no reply or reaction in an hour (story 021) | built it myself | open
2026-11-18 | Builder | `git fetch origin <branch>` in the cloud's shallow single-branch clone did not create `origin/<branch>` | fetch with an explicit refspec `+refs/heads/<b>:refs/remotes/origin/<b>` | proposed 2026-11-23
2026-11-20 | Builder | full-page Playwright shot at scroll 0 shows the figure without dots and labels (scroll-driven fade-in, `animation-timeline: view()`) | extra screenshot with the figure scrolled into view | open
2026-11-21 | builder | cloud clone: git fetch of a bare sha from the submodule remote fails; fetched main then checked out the pinned sha | fetch origin main | proposed 2026-11-23
2026-11-22 | builder | plan 030 is a Human-merge-path plan (check_html.py) so CLOUD.md [F5] asks for a plan attack, but the plan's Steps and the Coordinator's go skipped it | built from the plan; Codex reviews the PR | open
2026-W47 | Codex fixed 15 | Judge fixed 4 | failed @codex tasks 1 | escalations 0 | papercuts open 4 | cards ? (kortloggen ej räknad) | human wait ? h
2026-W48 | Codex fixed ? | Judge fixed ? | failed @codex tasks ? | escalations ? | papercuts open 5 | cards ? | human wait ? h (rutinen 2026-11-30: 34 PR:er mergade sedan 23/11; svarsfiler, granskningsfiler och kortlogg inte genomlästa denna körning)
2026-11-23 | builder | codex-cli poller on the MacBook took no order within 17 min (issue #83) | removed label, @codex built, patch applied with git am (Codex has no remote) | open
2026-11-30 | coder | the public Substack feed for & Beyond returned HTTP 403 in this environment; the archive source only records the Swedish issue URL | linked the English issue page to the publication and labelled the destination explicitly pending a verified English permalink | open
2026-11-30 | Coder | Previous review could not resolve the English Substack permalink, and LinkedIn blocks anonymous HTTP checks | verified the issue directly and the profile in its authenticated UI; rebuilt with the existing offline Jekyll image | fixed
2026-12-06 | builder | local Jekyll hit Ruby dependency and macOS /tmp layout-path mismatches | installed Ruby-compatible versions in temporary storage and built from the canonical /private/tmp path | open
2026-12-22 | builder | no Jekyll on the host Mac and macOS Ruby 2.6 cannot run the github-pages gem | built in a throwaway ruby:3.3 Docker image with the github-pages gem | open
2026-12-23 | builder | pr-check failed on 3741a6d: setup-ruby installs the gems in the repo's vendor/, and the copied site made Jekyll read them as posts | the tests leave vendor/ out of the copy | open
2026-12-29 | Coder | LinkedIn anonymous HTTP check blocked (previous 999); pinned team submodule absent in isolated checkout | fetched exact pinned submodule; exact LinkedIn profile URL verified by authenticated read-only Chrome; anonymous check remains blocked | open
2026-12-29 | Coder | host Python lacked PyYAML for the import tests | installed cached PyYAML 6.0.3 in isolated temporary target; reran all tests | open
2026-12-30 | Coder | local Python lacked PyYAML for the existing import tests | reused the already installed pinned PyYAML 6.0.3 in an isolated PYTHONPATH and reran all tests | open
2026-12-31 | Builder | Codex review of 2bee748 failed on the usage limit | Gemini review through J12 workflow; GEMINI_REVIEWER unset, so the receipt did not count | open
2026-12-31 | Builder | browser upload of screenshots to the PR failed | twelve images committed under .team/reviews/066-screenshots/ as in 051 | open
2026-12-31 | Builder | local bundler-lock build lacked the gem versions | direct preinstalled offline Jekyll build | open
2026-12-31 | Builder | bin/test-import-beyond.py could not run locally, PyYAML missing | left to successful CI pr-check; not counted as a local pass | open
