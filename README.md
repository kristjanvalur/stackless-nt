# stackless-nt

A "stackless"-style cooperative scheduler for Python, built on the
[pytealet](https://github.com/kristjanvalur/pytealet) stack-switching
primitives.

## About

`stackless_nt` aims to provide a cooperative multitasking layer inspired by
[Stackless Python](http://www.stackless.com/) and built on top of
[tealet](https://github.com/kristjanvalur/pytealet) (which itself wraps
[libtealet](https://github.com/kristjanvalur/libtealet)).

The initial implementation is pure Python.  A C extension layer is planned
for future performance work.

Core goals:

- **Tasklets** — lightweight coroutine wrappers with cooperative scheduling
  semantics.
- **Channels** — synchronisation primitives for inter-tasklet communication.
- **Scheduler** — a round-robin run-queue similar to Stackless Python's.

## Project Structure

```
stackless-nt/
├── src/
│   └── stackless_nt/
│       └── __init__.py
├── tests/
│   └── test_stackless_nt.py
├── pyproject.toml
├── LICENSE
└── README.md
```

## Development

This project uses [uv](https://docs.astral.sh/uv/) for dependency and
environment management.

### Setup

```bash
uv venv --python 3.13
source .venv/bin/activate
uv sync --dev --active
```

### Running Tests

```bash
uv run --active python -m pytest tests/ -v
```

### Linting

```bash
uv run --active ruff check src/ tests/
uv run --active ruff format --check src/ tests/
```

## Related Projects

- [pytealet](https://github.com/kristjanvalur/pytealet) — Python wrapper for libtealet
- [libtealet](https://github.com/kristjanvalur/libtealet) — C library for stack-slicing
- [Stackless Python](http://www.stackless.com/) — Python with built-in microthreads
- [greenlet](https://github.com/python-greenlet/greenlet) — Original Python greenlet implementation

## License

MIT License — see [LICENSE](LICENSE) for details.
