# Advent of Code 2025

Soluzioni in Python. Pacchetto `aoc_2025`, membro del workspace uv della root.

## Struttura

```
2025/
  pyproject.toml        # dipendenze: scipy (giorno 8), ortools (giorno 10)
  src/
    aoc_2025/utils.py   # lettura input (read_input, read_input_str, ...) e create_grid
    dayN/
      solution.py       # parte 1 e parte 2
      input.txt         # input del puzzle
      input_example.txt # input dell'esempio
      puzzle.md         # testo originale
      puzzle_ita.md     # traduzione italiana
      README.md         # spiegazione della soluzione
```

Gli helper di `utils` ricevono il numero del giorno e leggono `src/dayN/input.txt`; con `example=True` leggono `input_example.txt`.

## Esecuzione

Dalla root del repo:

```bash
uv run python 2025/src/day1/solution.py
```

## Giorni

| Giorno | Titolo | Parte 1 | Parte 2 |
|---|---|---|---|
| [1](src/day1) | L'entrata segreta | `964` | `5872` |
| [2](src/day2) | Il negozio di souvenir | `18700015741` | `20077272987` |
| [3](src/day3) | L'atrio | `17193` | `171297349921310` |
| [4](src/day4) | Il reparto stampa | `1508` | `8538` |
| [5](src/day5) | Mensa | `513` | `339668510830757` |
| [6](src/day6) | Compattatore di rifiuti | `5667835681547` | `9434900032651` |
| [7](src/day7) | Laboratori | `1590` | `20571740188555` |
| [8](src/day8) | Parco giochi | `54600` | `107256172` |
| [9](src/day9) | Cinema | `4748985168` | `1550760868` |
| [10](src/day10) | Fabbrica | `401` | `15017` |
| [11](src/day11) | Reattore | `477` | `383307150903216` |
| [12](src/day12) | Piantagione di alberi di Natale | `557` | — |
