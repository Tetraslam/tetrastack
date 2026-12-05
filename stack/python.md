# python

scripts, cli tools, ml, and anything that touches hardware.

### [uv](https://docs.astral.sh/uv)
the only way python gets installed, run or given a dependency. `uv add`, `uv run`, a `uv.lock` in every project.
- **not this**: pip, poetry, conda, a hand-made venv.

### [ruff](https://docs.astral.sh/ruff)
lint and format in one fast tool. the python counterpart of biome.
- **not this**: black + flake8 + isort.

### [pytest](https://docs.pytest.org)
tests. put the whole check in one script (`./check`: ruff, then pytest) so an agent runs what ci would.

### [modal](https://modal.com)
gpus and long jobs without owning a server: a python function becomes a container with a gpu attached.
- **reach for it when**: training, evals, batch inference, or anything that needs a gpu for minutes and nothing the rest of the day.

### [typer](https://typer.tiangolo.com) + [rich](https://rich.readthedocs.io)
command-line tools: typer for the commands, rich for output a person reads.
- **watch out**: a cli an agent will drive needs a plain mode too. tables and colour are for people.

### [pydantic](https://docs.pydantic.dev)
schemas at every trust boundary, the python counterpart of zod.
