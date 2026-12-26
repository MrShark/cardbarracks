# Cardbarracks

Tools to generate status cards for wargaming miniatures.

## Development

This project uses [uv](https://docs.astral.sh/uv/) for Python environment and dependency management.

Install dependencies and run the command-line tool:

```sh
uv sync
uv run cardbarracks <barrackfile>
```

For example:

```sh
uv run cardbarracks examples/in.json
```
