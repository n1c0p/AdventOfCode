# AdventOfCode
**Advent of Code** is an Advent calendar of small programming puzzles for a variety of skill levels that can be solved in any programming language you like. 
People use them as interview prep, company training, university coursework, practice problems, a speed contest, or to challenge each other.

## Setup

Il repo è un unico progetto [uv](https://docs.astral.sh/uv/) (workspace) con un solo `.venv` e `uv.lock` in root.

```bash
uv sync
```

Tutti i comandi seguenti si lanciano dalla root del repo.

## 2025

- Pacchetto `aoc_2025` (workspace member, `2025/pyproject.toml`), helper comuni in `aoc_2025/utils.py`
- Ogni giorno in `2025/src/dayN/`: `solution.py` (parte 1 e 2), `input.txt`, `input_example.txt`, testo del puzzle

```bash
uv run python 2025/src/day1/solution.py
```

## 2026

- Pacchetto `aoc_2026` (workspace member, `2026/pyproject.toml`)
- Ogni giorno in `2026/src/dayN/`: `pt1.py`, `pt2.py`, `input.txt`, `input_example.txt`, testo del puzzle

```bash
uv run python 2026/src/day1/pt1.py
```
