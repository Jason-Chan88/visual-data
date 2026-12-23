# 002: Check every pull request automatically

**Goal:** every pull request is tested and linted before it is merged.

**Concepts:** CI, GitHub Actions (workflow, job, step), branches, pull requests, least privilege.

**Depends on:** 001

## Tasks

1. Create a branch: `git switch -c ci-checks`
2. Write `.github/workflows/ci.yml`. It should:
   - run on every pull request, and on pushes to `main`
   - have read-only access to the repo
   - check out the code
   - install `uv`
   - install dependencies exactly as locked
   - run ruff, then pytest
3. Push the branch and open a pull request with `gh pr create`.
4. Once CI has passed and the PR is reviewed, squash-merge it.
5. Protect `main` (see below).
6. Open a second PR with a failing test. See that merging is blocked, fix it, then merge.

## Hints

- A workflow has three main parts: `on` (when), `jobs` (what) and `runs-on` (which machine).
- Look up the `permissions` key. What is the least this workflow needs?
- Look up `actions/checkout` and `astral-sh/setup-uv`. Pin each to a full commit SHA rather than a tag. Why is a tag less safe?
- `uv sync` has an option that fails if the lockfile is out of date. Why would you want that in CI?
- Indentation matters in YAML. If a workflow never appears on GitHub, check that first.

## Protect `main`

After CI has run once, go to the repo settings and add a rule for `main`: require a pull request, require the CI check to pass, and block force pushes. Do not require approvals, because you cannot approve your own PR.

## Acceptance criteria

- [ ] CI runs on each PR and shows ruff and pytest as separate steps
- [ ] The workflow has read-only permissions and pinned actions
- [ ] A failing test blocks merging, and a direct push to `main` is rejected
