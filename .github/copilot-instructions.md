# GitHub Copilot Instructions for stackless-nt

## Project Overview

`stackless_nt` is a "stackless"-style cooperative scheduler for Python,
built on top of [pytealet](https://github.com/kristjanvalur/pytealet) stack-
switching primitives.  It is modelled after
[Stackless Python](http://www.stackless.com/) and is intended to provide
tasklets, channels, and a cooperative scheduler at the Python level, with an
optional C extension layer in the future.

Core intent:

- Keep the scheduler semantics correct and deterministic.
- Provide a clean, minimal Python API first; add C acceleration later.
- Prioritise correctness over feature completeness.

## Current Project Structure

```
stackless-nt/
├── src/
│   └── stackless_nt/
│       └── __init__.py
├── tests/
│   └── test_stackless_nt.py
├── .github/
│   ├── copilot-instructions.md
│   └── workflows/
│       ├── ci.yml
│       └── release-publish.yml
├── pyproject.toml
├── LICENSE
└── README.md
```

## Development Environment

Preferred tooling is `uv`.

### Standard dev setup

```bash
uv venv --python 3.13
source .venv/bin/activate
uv sync --active --dev
```

## Test Workflow

```bash
uv run --active python -m pytest tests/ -v
```

### Linting

```bash
uv run --active ruff check src/ tests/
uv run --active ruff format --check src/ tests/
```

## Style Guide

### Python

- **Docstrings**: Use Google-style docstrings.  Every public module, class,
  and function should have a one-line summary sentence.  Add extended
  description paragraphs and `Args:` / `Returns:` / `Raises:` sections where
  meaningful.
- **Type hints**: Annotate all public function signatures.
- **Imports**: Standard library first, then third-party, then local — each
  group separated by a blank line.
- **Line length**: Maximum 120 characters (enforced by `ruff`).
- **Formatting**: Use `ruff format` for consistent style.  Do not mix tabs
  and spaces.
- **Naming**: `snake_case` for variables, functions, and modules;
  `PascalCase` for classes; `UPPER_SNAKE_CASE` for module-level constants.
- **Comments**: Prefer self-documenting code over inline comments.  When a
  comment is necessary, write it as a full sentence starting with a capital
  letter.

### C (future extension)

- Use C89-style block comments (`/* ... */`) — no `//` comments.
- Preserve ownership and reference-count invariants at every call site.
- Keep changes narrow and localised to the affected subsystem.
- Add a corresponding Python test for every new C-level behaviour.

### Tests

- One test module per source module, named `test_<module>.py`.
- Test functions are named `test_<what_is_being_tested>`.
- Keep tests focused; avoid combinatorial fixtures where simple parameterised
  cases suffice.
- Do not skip tests unless a skip reason is provided.

### Documentation and Change Hygiene

- Keep `README.md` accurate and up to date with setup/run instructions.
- Update inline docstrings when function signatures or semantics change.
- Use the imperative mood in commit messages ("Add tasklet", not "Added").

## Coding Principles

- **Correctness first**: A deterministic, correct result is always preferred
  over a faster or shorter one.
- **Minimal surface area**: Expose the smallest API that is useful; internal
  helpers should be private (`_name`).
- **No hidden state**: Avoid module-level mutable globals; make state
  explicit through objects or parameters.

## References

- pytealet: https://github.com/kristjanvalur/pytealet
- libtealet: https://github.com/kristjanvalur/libtealet
- Stackless Python: http://www.stackless.com/
- greenlet: https://github.com/python-greenlet/greenlet
