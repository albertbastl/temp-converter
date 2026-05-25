# Contributing

This project follows a standard branch-and-pull-request workflow, even for solo
work. The goal is to demonstrate a professional collaboration process.

## Workflow

1. **Branch from `main`** for every change. Use a descriptive prefix:
   - `feat/...` for new features (e.g. `feat/add-rankine-scale`)
   - `fix/...` for bug fixes
   - `docs/...` for documentation
   - `chore/...` for tooling/maintenance

   ```bash
   git checkout main
   git pull
   git checkout -b feat/add-rankine-scale
   ```

2. **Make small, focused commits** with clear messages. A good message explains
   *why*, not just *what*:

   ```
   feat: add Rankine scale support

   Rankine is requested by users in thermodynamics contexts. Added it to the
   Scale enum and the C<->R conversion in converter.py, with tests.
   ```

3. **Run the checks locally** before pushing — this is the same thing CI runs:

   ```bash
   ruff check .
   ruff format --check .
   pytest
   ```

4. **Push and open a pull request** against `main`. Never push directly to `main`.

   ```bash
   git push -u origin feat/add-rankine-scale
   ```

5. **CI runs automatically** on the PR (`.github/workflows/ci.yml`). It must be
   green before the PR can merge.

6. **Code review:** at least one approving review is required. Reviewers check
   for correctness, readability, test coverage, and adherence to the conventions
   in this repo.

7. **Squash-merge** the PR into `main` once approved and green, then delete the
   branch.

## Recommended branch protection on `main`

In the GitHub repo settings, protect `main` so that:

- Direct pushes are blocked.
- A pull request is required to merge.
- The `CI` status check must pass.
- At least one review approval is required.

This makes the workflow above mandatory rather than optional.

## Coding conventions

- Keep logic pure and in `converter.py`; keep I/O in `cli.py`.
- Public functions get type hints and a docstring.
- Add a test for every new behaviour and every bug fix.
- Bump `__version__` and the `pyproject.toml` version following SemVer when
  cutting a release.
