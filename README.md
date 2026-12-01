# Wizard Master

A Zork-style text dungeon game in Python. Work your way through a grid of rooms, find the boss, and survive.

## Setup

Requires Python 3.10+ and [uv](https://docs.astral.sh/uv/).

```bash
uv venv
uv sync
```

## Run

```bash
uv run python dungeon.py
```

## Project structure

- `dungeon.py` — game entry point (rooms + movement)
- `src/wizard_master/` — package (installed by `uv sync`, provides the `wizard-master` command)
