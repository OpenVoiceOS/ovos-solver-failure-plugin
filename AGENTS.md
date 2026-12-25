# ovos-solver-failure-plugin

A chat engine for OpenVoiceOS personas. It replies with a fixed "no brain" line and is meant to be the last handler of a persona.

## Map

| Path | Content |
|---|---|
| `ovos_solver_failure_plugin/__init__.py` | `FailureChatEngine`, the whole plugin |
| `ovos_solver_failure_plugin/locale/<lang>/no_brain.dialog` | Reply lines, one per line |
| `ovos_solver_failure_plugin/version.py` | Version block that the release workflows edit |
| `pyproject.toml` | Metadata, dependencies, `opm.agents.chat` entry point |
| `test/test_failure.py` | Unit tests |
| `docs/` | User pages, and `check_examples.py` |

## Setup and test

```bash
uv venv .venv
uv pip install --python .venv/bin/python --prerelease=allow -e ".[test]"
.venv/bin/pytest test -v
```

`.github/workflows/build_tests.yml` installs the `test` extra and runs `pytest test`.

`.github/workflows/lint.yml` runs ruff:

```bash
ruff check .
```

Check the docs against the source with the standard library:

```bash
python3 docs/check_examples.py
```

## Rules that a test or a workflow enforces

- Each folder in `locale/` holds a `no_brain.dialog` with at least one line that is not blank and not a comment (`test/test_failure.py`).
- The engine is a `ChatEngine` (`test/test_failure.py`).
- A call with no language, or with a language that no folder covers, gets `404` (`test/test_failure.py`).
- Blank lines and `#` lines of a dialog file are not replies (`test/test_failure.py`).
- `.github/workflows/locale-check.yml` checks that the package build includes the files of `ovos_solver_failure_plugin/locale`.
- `.github/workflows/opm-check.yml` checks the plugin entry point.

## Other rules

- Do not edit `version.py` or `CHANGELOG.md` by hand: the release workflows write them.
- Open pull requests against `dev`.
