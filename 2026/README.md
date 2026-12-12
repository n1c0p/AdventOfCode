# Advent of Code 2026

Soluzioni in Python. Pacchetto `aoc_2026`, membro del workspace uv della root.

## Struttura

```
2026/
  pyproject.toml
  src/
    aoc_2026/reader.py  # read_input(__file__, example=False)
    dayN/
      pt1.py, pt2.py    # una soluzione per parte (il giorno 12 ha solo pt1.py)
      input.txt         # input del puzzle
      input_example.txt # input dell'esempio
      puzzle.md         # testo originale
      puzzle_ita.md     # traduzione italiana
      README.md         # spiegazione della soluzione
```

`read_input(__file__)` legge `input.txt` dalla cartella dello script che lo chiama; con `example=True` legge `input_example.txt`.

## Esecuzione

Dalla root del repo:

```bash
uv run python 2026/src/day1/pt1.py
```

## Giorni

| Giorno | Titolo | Parte 1 | Parte 2 |
|---|---|---|---|
| [1](src/day1) | Il capanno polveroso | `289762200` | `67156852` |
| [2](src/day2) | Campi fulminanti | `3692` | `6079` |
| [3](src/day3) | La foresta nebbiosa | `382` | `1865` |
| [4](src/day4) | Il molo pericoloso | `8221` | `1837` |
| [5](src/day5) | La fabbrica ritmica | `27059` | `41879145` |
| [6](src/day6) | L'aeroporto offuscato | `1552` | `28,53` |
| [7](src/day7) | Colate di lava | `14770,18422` | `10783,16349` |
| [8](src/day8) | Il passo della parola | `gvcnrpvcfwrngvcn` | `gnfwrrncvgnfrpvg` |
| [9](src/day9) | La gelateria tranquilla | `7937823281` | `8778441737` |
| [10](src/day10) | La distesa ghiacciata | `41269702656` | `965580000` |
| [11](src/day11) | Il magazzino sconfinato | `7647170` | `210288458120528` |
| [12](src/day12) | Il laboratorio insondabile | `904690662860112` | — |
