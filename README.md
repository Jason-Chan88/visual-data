# Visual Data

A website that will publish a new NFL chart every day, covering that week's games, player performances and record chases. Data comes from [nflverse](https://github.com/nflverse).

**Status:** early development. The project setup is in place, and the first chart is next.

## Setup

Install [uv](https://docs.astral.sh/uv/), then run this from the project folder:

```
uv sync
```

This installs the exact package versions listed in `uv.lock`, and Python too if you need it.

Install [gitleaks](https://github.com/gitleaks/gitleaks), then turn on the check that blocks commits containing keys:

```
uv run pre-commit install
```

## Checks

Run the tests:

```
uv run pytest
```

Check the code for mistakes and style problems:

```
uv run ruff check .
```

## Roadmap

See [docs/plan.md](docs/plan.md).
