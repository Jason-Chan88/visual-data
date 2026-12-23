# NFL chart-of-the-day website, built with a professional workflow

## Context

You want a site that publishes one engaging NFL chart a day from nflverse data, with an image ready to post on Twitter/X. Just as important, you want to practise how software developers work day to day: tickets, branches, pull requests, reviews, automated checks and deployments.

Your choices:
- **You write the code; I guide and review.**
- You know Python but are new to CI/CD and web development.
- The site is a daily gallery with an archive.
- You post to X by hand.

Starting point: the project folder is empty. Git, Node, Docker and VS Code are installed. Python and the GitHub CLI are not.

## How it works

```
nflverse files -> Python pipeline -> chart PNG + caption -> static site -> GitHub Pages
                  (runs daily on GitHub Actions)                       \-> you post to X
```

The daily job fetches the data, not the visitor's browser. Visitors get plain, fast pages, and there is no server to run.

| Need | Choice | Why |
|---|---|---|
| Python and packages | `uv` | Installs Python too, and locks versions so your PC and CI match |
| NFL data | `nflreadpy` | Official nflverse package; the older `nfl_data_py` is deprecated |
| Data work | Polars | What `nflreadpy` returns; `.to_pandas()` is available if you get stuck |
| Charts | matplotlib | Full control, and exports PNGs for both the site and X |
| Site | Jinja2 templates + CSS | Stays in Python while you learn HTML and CSS |
| Checks | ruff, pytest | Common linting and testing tools |
| CI/CD and hosting | GitHub Actions + GitHub Pages | Free for a public repo |

Not in version 1: database, backend, Docker, JavaScript framework, X API.

## Project layout

```
src/gridiron/          (working name; you choose)
  data.py              load from nflverse, check freshness
  charts/              one file per chart, plus registry.py listing them
  style.py             shared look: fonts, team colours, credit line
  select.py            choose today's chart
  publish.py           write PNG + metadata JSON
  site.py              build HTML from the metadata
  cli.py               `generate` and `build-site` commands
templates/  static/    HTML and CSS
tests/                 tests using small made-up data, no network
.github/workflows/     ci.yml, deploy.yml, daily.yml
```

Each chart follows one pattern: `prepare(data) -> table` (pure logic, easy to test), then `draw(table) -> figure`. Its registry entry holds a title, caption template and when it is relevant.

## The routine for every ticket

1. I write a GitHub issue: goal, acceptance criteria, hints, concepts to learn.
2. You create a branch, write the code and tests, and commit.
3. You open a pull request and CI runs.
4. I review it as a teammate would: comments and questions, not rewritten code.
5. You fix, CI passes, you squash-merge, and the site deploys.

If you're stuck, I give a hint first, then a small example, and the full solution only if you ask.

## Milestones

The regular season ends in early January, so the order gets a real chart online early.

### 0. Setup
- Install `uv` and the GitHub CLI with `winget`, then Python through `uv`.
- Secure the GitHub account, then create a public repo, `.gitignore`, README and `uv` project.
- I add a `CLAUDE.md` recording the mentoring rules above so future sessions follow them.
- **Done when:** `uv run pytest` passes one trivial test and the repo is on GitHub.

### 1. Continuous integration
- `ci.yml` runs ruff and pytest on every pull request.
- Protect `main`: changes only by pull request with CI passing.
- **Done when:** you have opened a deliberately broken PR, seen it blocked, then fixed it.

### 2. First chart
- Load this season's play-by-play and explore it.
- Build one chart: **offensive vs defensive EPA per play by team** (EPA measures how much each play changes expected points).
- Test `prepare()` with a tiny hand-made table whose answer you can work out yourself.
- **Done when:** one command creates a PNG that is readable at phone size.

### Repo security (alongside milestone 1)
- Complete ticket 003: secret scanning, dependency alerts and safe workflow settings.
- **Done when:** every item in ticket 003 is checked.

### 3. Site online (continuous deployment)
- Homepage with the latest chart, a page per chart, and an archive.
- `deploy.yml` publishes to GitHub Pages whenever `main` changes.
- Add social preview tags so links show the chart.
- **Done when:** merging a PR updates the public site without any manual step.

### 4. Daily automation
- `daily.yml` runs each morning after nflverse's overnight update, with a manual "run now" button.
- Generated charts go to a separate `content` branch, so `main` stays protected and code history stays clean.
- `daily.yml` calls `deploy.yml` directly, because a push made by a workflow's default token does not trigger other workflows.
- Safety checks: stop if data is missing, stale or has impossible values. Rerunning a day replaces it rather than duplicating it. A failed run leaves the current site untouched.
- **Done when:** three days in a row publish without you touching anything.

### 5. Chart library and choosing what to post
Add one chart per PR. Starting rotation:

| Day | Theme | Example |
|---|---|---|
| Mon | Sunday's story | Biggest win-probability swings |
| Tue | Team form | EPA tiers and biggest movers |
| Wed | Quarterbacks | Efficiency vs accuracy over expected |
| Thu | Tonight's game | Head-to-head matchup |
| Fri | Record watch | Player pace vs the season record |
| Sat | Debate starter | Luckiest teams, fourth-down boldness |
| Sun | Game-day preview | Key mismatches |

- In the offseason, switch to history, records and draft charts.
- Each chart makes **one claim**, stated in its title, such as "Nobody blitzes less than X".
- **Done when:** at least seven charts rotate and the choice of chart is tested.

### 6. Posting to X
- Each run also produces an X-sized image, suggested caption and alt text, on a simple "ready to post" page.
- You check the numbers, post by hand, and note views and replies in a small log to learn which themes work.
- Automating later is possible. Third-party guides list X's API at about $0.015 per post, or $0.20 with a link; check X's own pricing first.

### 7. Running it like production
- Failed daily runs open a GitHub issue automatically.
- Practise a rollback by reverting a PR, and write a short post-mortem after the first real failure.
- Optional: custom domain, interactive charts, a preview site per PR.

## Things to watch

- **Data rights:** I haven't confirmed the licence for every nflverse dataset. Check each one before using it, and credit nflverse on every chart. Use team colours, not NFL logos.
- **Small samples:** set minimum plays or attempts, and print them on the chart.
- **Schedules:** GitHub's timed runs can start late, and are disabled after 60 days without repo activity in public repos. This matters in the offseason.
- **Secrets:** version 1 needs none. Never commit any if that changes.

## Verification

- **Every PR:** `uv run ruff check .` and `uv run pytest` pass locally and in CI.
- **Charts:** compare a few values with a public source such as Pro Football Reference before first publishing each chart type.
- **Site:** build locally, open it with `uv run python -m http.server`, and check desktop and phone widths.
- **Full run:** trigger `daily.yml` by hand; confirm the new chart appears live and in the archive, then rerun and confirm there is no duplicate.
- **Failure:** feed it stale data; confirm the run fails and the live site is unchanged.

## First step after approval

Start Milestone 0. I give you the install commands to run and explain each one, then write `CLAUDE.md` and your first tickets. You choose the project name and create the GitHub repo.
