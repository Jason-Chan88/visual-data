# 001: Set up the project

**Goal:** a Python project in a public GitHub repo that can be installed and tested with one command.

**Concepts:** package managers, virtual environments, lockfiles, commits, remotes.

## Steps

Run these in the VS Code terminal (PowerShell), from the project folder.

### 1. Install the tools

```powershell
winget install --id astral-sh.uv -e
winget install --id GitHub.cli -e
```

Close and reopen VS Code so it finds them, then check:

```powershell
uv --version
gh --version
```

### 2. Create the project

The project name is lowercase with no spaces.

```powershell
uv init --package --name visual-data --python 3.13
uv add --dev pytest ruff
```

Look at what appeared: `pyproject.toml`, `uv.lock`, `.gitignore`, `.python-version` and `src/`. Before going on, try to answer:

- What is the difference between `pyproject.toml` and `uv.lock`?
- Why is `.venv` listed in `.gitignore`, but `uv.lock` is not?

Add these lines to `.gitignore` now, before any secret exists:

```
.env
.env.*
*.pem
*.key
```

### 3. Write one test (your code)

Create `tests/test_smoke.py` with one test that imports your package and asserts something true about it.

*Hint:* pytest finds functions whose names start with `test_`. Open `src/<name>/__init__.py` to see what there is to import.

```powershell
uv run pytest
uv run ruff check .
```

Make the test fail on purpose once, and read the output. You'll see it often.

### 4. Write the README (your words)

Cover what the project is, how to install it, and how to run the tests.

### 5. Secure your GitHub account

- Turn on two-factor authentication: Settings > Password and authentication.
- Settings > Emails: turn on "Keep my email addresses private" and "Block command line pushes that expose my email". Copy the `noreply` address shown there.

Do this before your first commit. Commits store your email permanently, and everything in a public repo can be seen by anyone.

```powershell
git config user.name "Name you are happy to show publicly"
git config user.email "YOUR-NOREPLY-ADDRESS"
```

### 6. Commit and push

```powershell
git add .
git status
```

Read the file list. Is there anything you wouldn't want a stranger to see? If not:

```powershell
git commit -m "Set up project"
git branch -M main
git log --format="%an %ae"
gh auth login
gh repo create visual-data --public --source . --push
gh repo view --json visibility
```

`git log` should show your `noreply` address, and the last command should say `PUBLIC`.

## Acceptance criteria

- [ ] `uv run pytest` passes
- [ ] `uv run ruff check .` passes
- [ ] Claude checked the files before the first commit, and `.venv` is not in the repo
- [ ] Two-factor authentication is on, and commits use the `noreply` address
- [ ] The README explains how to install and test the project
