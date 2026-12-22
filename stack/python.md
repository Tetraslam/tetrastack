# python

scripts, cli tools, ml, and anything that touches hardware.

### [uv](https://docs.astral.sh/uv)
the only way python gets installed, run or given a dependency. `uv add`, `uv run`, a `uv.lock` in every project.
- **not this**: pip, poetry, conda, a hand-made venv.
- **shipped in**: tetravoice, tetrachat, tetrapod, re-zero, delve-onsite, decision-twins, catan-cle

### [ruff](https://docs.astral.sh/ruff)
lint and format in one fast tool. the python counterpart of biome.
- **not this**: black + flake8 + isort.
- **shipped in**: catan-cle

### [ty](https://docs.astral.sh/ty)
astral's type checker, written in rust: the third piece next to uv and ruff, fast enough to run on every save. `uv run ty check`.
- **reach for it when**: any python that will be kept. put it in `./check` after ruff.
- **watch out**: 1.0 came out on 2026-12-01, with two more releases that week. not yet tried here, so expect to pin it and to read its notes when a rule changes.
- **not this**: mypy, pyright.

### [pytest](https://docs.pytest.org)
tests. put the whole check in one script (`./check`: ruff, ty, then pytest) so an agent runs what ci would.
- **shipped in**: catan-cle

### [hypothesis](https://hypothesis.works)
property-based and stateful testing for python, plugging straight into pytest. covers the python half of the stack where [tear](ship.md#tear) doesn't run.
- **reach for it when**: parsers, state machines, numerical or trading invariants, or anything where hand-picked examples miss edge cases.
- **watch out**: not yet tried here.

### [modal](https://modal.com)
gpus and long jobs without owning a server: a python function becomes a container with a gpu attached.
- **reach for it when**: training, evals, batch inference, or anything that needs a gpu for minutes and nothing the rest of the day.
- **shipped in**: tetravoice, tetrachat, re-zero, computah, catan-cle

### [typer](https://typer.tiangolo.com) + [rich](https://rich.readthedocs.io)
command-line tools: typer for the commands, rich for output a person reads.
- **watch out**: a cli an agent will drive needs a plain mode too. tables and colour are for people.
- **shipped in**: catan-cle

### [pydantic](https://docs.pydantic.dev)
schemas at every trust boundary, the python counterpart of zod.
- **shipped in**: re-zero, catan-cle

