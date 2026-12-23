# tb-site

This repo is worked on by an agent team. The team's rulebook, roles and templates are a pinned git submodule at `.claude/skills/agent-team/`.

**Read `.claude/skills/agent-team/team/READING.md` now and the list for your role and mode; local mode: `team/TEAM.md`.** It tells you which role you are, what you own, and how handoffs work. Who the human is and which models run which role: `.team/team.md`.

**Cloud mode is on** (`mode:` in `.team/team.md`): your reading list is in `READING.md` as above. `AGENTS.md`, `.team/team.md`, `REVIEW.md` and `.team/roles/*` are the rulebook.

## Project conventions

- Stack: one static page, `index.html` (inline CSS + a small inline script), `assets/favicon.svg`, `CNAME`. No build step, no framework, no package.json. Band images, OG image and the sample PDF live on R2 (`pub-4ef719d99967461999898e674993d796.r2.dev/brand/tb/`) and are not in this repo.
- Hosting: GitHub Pages from `master`, custom domain transformationbeyond.se. **A merge to master is a production deploy.**
- Sister site: dignami.com (separate repo). T&B advises; Dignami builds and runs. Copy on this site must never claim more than dignami.com claims about Dignami.
- Copy language: English. Team files and briefs may be in Swedish.
- Current work: `.team/briefs/2026-10-site-refresh.md`.
- Run tests: see Team settings.
- Lint / format: none.
- Default branch: master

## Hard rails (no role reasons around these)

- No claim about the founder's credentials, clients, figures or product status without a source the Reviewer can open. The founder holds a bachelor's degree; the commercial-law studies at Lund are master's-level courses, **not** a master's degree.
- No legal advice on the page; no certifications that are not held.
- Do not change the price, the Cal.com booking URL or the contact address without an ORDER row saying so.
- Do not touch `CNAME`.
- Do not add third-party scripts, trackers or fonts from new hosts.
- Cloud mode: `master` takes changes only by PR, board files too (`.claude/skills/agent-team/team/CLOUD.md` § Walls). Never push to `master`, never force-push, never `gh pr merge --admin`, never change branch protection or rulesets.

## Team settings

- **Test before commit:** `find . -name '*.html' -not -path './.claude/*' -not -path './.git/*' -print0 | xargs -0 python3 .github/scripts/check_html.py` (the same check as pr-check). Then, by the Builder and the Judge, not the Codex CLI poller: open each changed page with Playwright at 1440×900 and 390×844, take full-page screenshots after scrolling to the bottom (reveal animations), and check that every link returns 200 (mail links excluded).
- **Baseline:** the same screenshot + link check on `master` before planning.
- **CI-only checks:** `pr-check` (`.github/workflows/pr-check.yml`: every `*.html` outside `.claude/` passes `.github/scripts/check_html.py`, and `bin/test-import-beyond.py` and `bin/test-home-editorial.py` pass with a Jekyll build); it is the `master` ruleset's required check (strict, up to date before merge).
- **A plan must name:** every visible copy string that changes (old → new), and whether the change touches the price block, booking CTA or footer.
- **Review checks:** every factual claim on the page traced to a source or to the brief; compare Dignami-related wording against https://www.dignami.com/en/proof and /en/about; WCAG AA contrast for any colour that changes; screenshots at both widths attached to the PR.
- **Operator triggers:** every merged PR (it deploys to production — Conny checks the live page); any needed URL the brief says Conny must supply.
- **Coder extras:** keep `README.md` deploy notes current if hosting details change. Team files (`AGENTS.md`, `CLAUDE.md`, `.team/`, `docs/`, `README.md`) must stay excluded from the published site via `_config.yml`.
- **Docs to verify:** `README.md`
- **Adversarial paths:** none
- **Data changes:** none (a static page; no production data store, no content export)
- **Stories in flight:** 2
- **Human-merge paths:** `CNAME`, `_config.yml`, `.github/workflows/agent-team-merge.yml` (the merge workflow, CLOUD.md § Walls), `.claude/settings.json` (the deny list, CLOUD.md § Walls), `.github/workflows/pr-check.yml` and `.github/scripts/check_html.py` (the check the ruleset requires), and any diff that changes the price, the Cal.com booking URL, the contact address or a claim about the founder (the hard rails above).
- **Auto-merge:** release, rules, agreed <!-- Conny 2026-11-21 (agent-team story T, v0.8.15; installed by story 028) and 2026-11-23 (story X, v0.8.19; installed by story 034): the merge workflow's job `auto` merges, with no card, (1) a release bump: a PR that only moves the agent-team submodule forward, with its .team/ board and review files, version and model lines in .team/team.md and Team settings lines other than the guarded ones; and (2) a green rule change: a PR titled `Rulebook story.` that does not move the submodule and changes only .team/ board and review files and .team/team.md (never human, merge, mode, runner, agent-account, auth or seats, nor what is nested under them); AGENTS.md is on Guard paths below, so a change to it is never green here. Both only once the Judge's approving review is posted on the head, Codex found no P0/P1 or M/S on the last code commit, every check is green and the branch holds main (team/SETUP.md step 8 and § Walls in full). A pause file .team/automerge-pause with a date not yet passed stops (2). Class `agreed` (v0.8.33, story AU) merges any other PR on agreement, Human-merge paths included, unless a changed path is on Human-only paths; only Human-only paths keep their card. Changing this line or Guard paths is never such a PR -->
- **Guard paths:** `AGENTS.md` <!-- story X, v0.8.19: backticked globs the `rules` class also treats as red, on top of the walls the workflow hardcodes (.github/, .claude/, REVIEW.md, the submodule, everything outside .team/ and AGENTS.md Team settings) and Human-only paths. AGENTS.md is here because this repo's Team settings hold walls the workflow does not know by name (Codex M1 on mondmodel #963): a rule change to AGENTS.md takes a card, so the green class here is .team/ board and review files and .team/team.md version and model lines. A PR that only adds a glob here merges on the Judge's approve; removing one takes a card -->
- **Human-only paths:** none
- **Signal sources:** the live page (https://transformationbeyond.se/ — every `href` 200, screenshots at both widths), the GitHub Pages build for the latest merge, open Dependabot alerts.
- **Where checks run in the cloud:** `python3 -m html.parser` everywhere; Playwright screenshots and the link check by the Builder and the Judge (a URL the session's network blocks is listed as **not checked**, never as passed). A check the change needs that could not run anywhere becomes an Operatör line before merge.
- **Builder:** each plan's `## Estimate` names its builder (`.claude/skills/agent-team/team/CLOUD.md` [T2]); `builder: codex-cli` in `.team/team.md` is the fallback for a plan without one, and `codex` when the poller does not pick up the order (`team/CODEX-CLI.md`). With codex-cli (`team/CODEX-CLI.md`), the Builder thread posts the CLI work order on the story's issue and adds the label `codex-cli`; it runs the full Test before commit (screenshots, link check) on the poller's head before each review or Judge request, as for codex. With codex, per CLOUD.md § Builder: the Builder thread opens the issue `NNN: <story title>` and posts the `@codex` build task there; Codex writes the code and every fix (`@codex fix Mn` on the PR). The Builder thread drives the rest: it runs **Test before commit** on Codex's head before every review request and before asking for a Judge, including the Playwright screenshots at both widths and the link check, which Codex's environment may not run, and attaches the screenshots to the PR. Codex failing the same task twice (an error reply, no PR or diff within the hour, or a head that fails Test before commit) → the Builder thread builds that task and says so in the response file.

## Papercuts

When you build (as Coder or Builder, including Codex from a build task) and a step fails or needs a workaround (a tool error, a blocked command, a retry, a rule that did not fit the case), append one line to `.team/PAPERCUTS.md` in the same commit as the work: `YYYY-MM-DD | role | what failed | workaround | open`. The weekly retro turns repeated papercuts into proposals; never edit or remove other lines. As an attacker (a GitHub review) you write no files: say in the review which check you could not run and why. The Judge logs its papercuts in its review file (`roles/reviewer.md`).

## If you are Codex

You have two jobs here (`.claude/skills/agent-team/team/CLOUD.md`). Started by the host poller as Coder (`codex-cli`), follow the work order and end your last message with the `Hinder:` line it asks for. When a `@codex` task on a story issue or a `@codex fix` comment asks you to build, you are the Coder. In review you are the **attacker**, also on a PR you built yourself: review it as if someone else wrote it. The Claude Builder thread drives each PR and the verdict is the Judge's. Follow **Code Review Rules** below. If a task or comment instead asks you to build, you are the Coder (`roles/coder.md`, with `CLOUD.md` winning): build exactly the plan, PR titled `NNN: <story title>`, never merge, never force-push, never cross a hard rail. Sign `— Coder (Codex) on behalf of Conny Wadbro`.

## Code Review Rules

Codex's automatic PR review is **on** for this repo. You are the attacker in this team's review: try to prove the change wrong. Your findings go to the Builder, who answers each one, and to the Judge, who rules on them. You do not give the verdict.

- Number findings `M1…` (Must fix: correctness, a hard rail above, the rulebook, a missing check for a stated behavior), `S1…` (Should fix), `N1…` (nit), each with `file:line`, what, and why it matters. Keep P0/P1 labels too if you use them.
- Check the diff against the story in `.team/backlog/NNN-*.md`: an acceptance criterion the diff does not meet, or a change the story did not ask for, is a finding.
- Check every claim in the PR body against the diff, and every factual claim on the page against a source or `.team/briefs/2026-10-site-refresh.md`.
- Run the **Test before commit** commands if your environment can; say which ran and which did not. Never report a check as passed that you did not run.
- A request comment may name a focus ("security", "failure paths", "story fit"): stay on it.
- Flag any change to `AGENTS.md`, `.team/team.md`, `REVIEW.md` or `.team/roles/*` when the story's first line is not `Rulebook story.`
- When you review a PR you built yourself, review it as if someone else wrote it.
