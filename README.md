# temp-converter

A deliberately tiny command-line tool that converts a temperature between
**Celsius, Fahrenheit, and Kelvin**.

The conversion math is intentionally trivial. The point of this project is not
the logic — it is to demonstrate the practices of modern software development on
something small enough to read in five minutes:

- **Git workflow** — feature branches, pull requests, code review (see below).
- **CI/CD pipeline** — automated linting and testing on every push (GitHub Actions).
- **Modular, tested, documented, versioned code** — clean package layout, a
  pure logic core separated from I/O, unit tests, docstrings, and a version number.
- **Dependency & environment management** — `pyproject.toml` with a `venv`, plus
  a `Dockerfile` for a reproducible containerised environment.

## Project layout

```
temp-converter/
├── pyproject.toml          # deps, build config, tooling (single source of truth)
├── README.md
├── Dockerfile              # reproducible container environment
├── .dockerignore
├── .gitignore
├── .github/
│   └── workflows/
│       └── ci.yml          # CI/CD: lint + test on every push / PR
├── src/
│   └── temp_converter/
│       ├── __init__.py     # public API + __version__
│       ├── __main__.py     # enables `python -m temp_converter`
│       ├── converter.py    # PURE logic: no I/O, fully tested
│       └── cli.py          # the I/O edge: argparse + printing
└── tests/
    └── unit/
        ├── test_converter.py
        └── test_cli.py
```

The key design choice: **all real logic lives in `converter.py` as pure
functions**, while `cli.py` is the only module that touches the outside world
(reads args, prints output). That separation is what makes the core trivially
testable.

## Quick start (with venv)

```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -e ".[dev]"          # installs the package + dev tools

temp-converter 100 --from C --to F   # -> 212.00F
temp-converter 32 --from F --to K    # -> 273.15K
```

You can also run it without installing the script:

```bash
python -m temp_converter 0 --from C --to K   # -> 273.15K
```

## Running with Docker

```bash
docker build -t temp-converter .
docker run --rm temp-converter 100 --from C --to F   # -> 212.00F
```

## Development

```bash
ruff check .                 # lint
ruff format .                # format
pytest                       # run tests
pytest --cov=src/temp_converter --cov-report=term-missing   # with coverage
```

## Git / collaboration workflow

This repo is meant to be developed the "team" way even when working solo:

1. Create a branch per change: `git checkout -b feat/add-kelvin`
2. Commit small, focused changes with clear messages.
3. Push and open a **pull request** — never commit straight to `main`.
4. CI runs automatically on the PR (see `.github/workflows/ci.yml`); it must pass.
5. Get a **code review** approval, then squash-merge into `main`.

A suggested branch-protection setup on `main`: require a passing CI check and at
least one approving review before merge. See `CONTRIBUTING.md` for the full flow.

## Versioning

The project follows [Semantic Versioning](https://semver.org/). The current
version lives in `src/temp_converter/__init__.py` (`__version__`) and
`pyproject.toml`. Tag releases as `v0.1.0`, `v0.2.0`, etc.

