# 003: Secure the public repo

**Goal:** automatic protection, so safety does not depend on anyone remembering to check.

**Concepts:** secret scanning, Git hooks, supply-chain security, least privilege.

**Depends on:** 001. Do it alongside 002.

Everything committed to a public repo is public permanently. Deleting it later does not remove it from the history or from copies other people have taken.

## Secrets

- [ ] GitHub secret scanning and push protection are on
- [ ] `gitleaks` runs automatically before each commit, and in CI
- [ ] You have tested the hook with a fake key and seen the commit blocked

## Workflows

- [ ] The repo's default workflow token is read-only
- [ ] Each workflow has only the `permissions` it needs, and a time limit
- [ ] Actions are pinned to full commit SHAs
- [ ] No workflow uses `pull_request_target`
- [ ] Runs from outside contributors require your approval

## Dependencies

- [ ] Dependabot alerts and updates are on, for Python packages and GitHub Actions
- [ ] CI installs from `uv.lock`

## Content

- [ ] The licence is confirmed for each nflverse dataset before it is used, and credit is shown
- [ ] You have decided whether to add a licence for your own code

## If a secret leaks

1. Revoke it at the service that issued it.
2. Create a new one and store it safely.
3. Then clean up the code and history.
