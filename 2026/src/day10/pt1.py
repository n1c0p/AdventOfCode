# Giorno 10, parte 1: portare ogni robot in un rifugio diverso con il minor numero
# totale di mosse, regione per regione, e moltiplicare i risultati.
#
# L'input è una serie di regioni separate da righe vuote. Ogni regione è una mappa:
#   ###################
#   #@#...#@....#@....#
#   #.#.#.#.###.#.#####
#   ...
#   #  cristallo (muro)   .  sentiero   @  robot (parte su un sentiero)   S  rifugio
#
# Idea: i robot sono tutti uguali, conta solo che ogni rifugio riceva un robot.
# Allora il problema diventa:
#   1. per ogni robot, la distanza minima (BFS) da ogni rifugio;
#   2. scegliere quale robot va in quale rifugio in modo che la somma delle
#      distanze sia minima (problema di assegnamento).
# Le collisioni (due robot nella stessa casella) non costano mosse in più: se un
# robot trova la strada occupata da un altro, i due possono scambiarsi gli
# obiettivi senza allungare il totale. L'ho verificato simulando le mosse una per
# una su esempi e input vero: il totale reale coincide sempre con la somma.

# deque: coda a doppia estremità; popleft() toglie il primo elemento in tempo costante
# (con una lista, pop(0) dovrebbe spostare tutti gli altri). Serve per la BFS.
from collections import deque
# cache: decoratore che ricorda i risultati di una funzione per ogni combinazione di
# argomenti; la seconda chiamata con gli stessi argomenti restituisce subito il valore.
from functools import cache
# prod: moltiplica tutti gli elementi di una sequenza (come sum, ma con *).
from math import prod

# read_input(__file__) legge input.txt dalla stessa cartella di questo script
# (con example=True legge input_example.txt). Sta in 2026/src/aoc_2026/reader.py.
from aoc_2026.reader import read_input

Cell = tuple[int, int]  # alias di tipo: una casella è (riga, colonna)


def distances(grid: list[str], start: Cell) -> dict[Cell, int]:
    """BFS: numero minimo di mosse da `start` a ogni casella raggiungibile."""
    dist = {start: 0}
    queue = deque([start])
    while queue:
        # La BFS visita le caselle in ordine di distanza: prima tutte quelle a 1 mossa,
        # poi quelle a 2, ecc. Quindi la prima volta che trova una casella, la distanza è minima.
        r, c = queue.popleft()
        # Le quattro caselle vicine: su, giù, sinistra, destra.
        for nr, nc in ((r - 1, c), (r + 1, c), (r, c - 1), (r, c + 1)):
            # Il bordo della mappa è tutto "#", quindi non si esce mai dalla griglia.
            # Si entra solo in caselle non muro e non ancora visitate.
            if grid[nr][nc] != "#" and (nr, nc) not in dist:
                dist[nr, nc] = dist[r, c] + 1  # dist[nr, nc] equivale a dist[(nr, nc)]
                queue.append((nr, nc))
    return dist


def min_moves(region: str) -> int:
    """Mosse minime per portare tutti i robot della regione in rifugi diversi."""
    grid = region.splitlines()  # una stringa per ogni riga della mappa
    # Posizioni di robot e rifugi, lette scorrendo la mappa.
    # enumerate dà (indice, elemento): per le righe (r, "###..."), per i caratteri (c, "#").
    robots = [(r, c) for r, row in enumerate(grid) for c, ch in enumerate(row) if ch == "@"]
    shelters = [(r, c) for r, row in enumerate(grid) for c, ch in enumerate(row) if ch == "S"]
    assert len(robots) == len(shelters), "servono tanti rifugi quanti robot"

    # cost[i][j] = mosse dal robot i al rifugio j.
    # Se il rifugio non è raggiungibile (muri in mezzo) uso un numero enorme,
    # così l'assegnamento non lo sceglierà mai.
    unreachable = 10**9
    cost = []
    for robot in robots:
        dist = distances(grid, robot)
        cost.append([dist.get(s, unreachable) for s in shelters])  # get: valore di default se manca

    # Assegnamento ottimo con programmazione dinamica sui sottoinsiemi ("bitmask").
    # best(i, used) = mosse minime per sistemare i robot da i in poi, sapendo che i
    # rifugi indicati in `used` sono già occupati.
    # `used` è un intero usato come insieme di bit: il bit j vale 1 se il rifugio j è preso.
    #   es. used = 0b0101 (= 5) -> rifugi 0 e 2 occupati.
    # Gli stati possibili sono len(robots) × 2^len(shelters): con 12 robot, 12 × 4096,
    # pochi grazie a @cache (provare tutte le 12! = 479 milioni di permutazioni sarebbe troppo).
    @cache
    def best(i: int, used: int) -> int:
        if i == len(robots):
            return 0  # tutti i robot sono sistemati
        # Provo a mandare il robot i in ogni rifugio j ancora libero.
        #   used >> j & 1  -> legge il bit j (1 se il rifugio j è occupato)
        #   used | 1 << j  -> segna il rifugio j come occupato
        return min(
            cost[i][j] + best(i + 1, used | 1 << j)
            for j in range(len(shelters))
            if not used >> j & 1
        )

    total = best(0, 0)  # parto dal robot 0 con nessun rifugio occupato
    assert total < unreachable, "qualche robot non può raggiungere un rifugio libero"
    return total


def solve(text: str) -> int:
    # Le regioni sono separate da una riga vuota, cioè da due "\n" di fila.
    # strip() toglie gli a capo finali, così non nasce una regione vuota in fondo.
    regions = text.strip().split("\n\n")
    # prod moltiplica i minimi delle regioni: es. 28 * 36 * 48 = 48384.
    return prod(min_moves(region) for region in regions)


# Controlli sull'esempio del testo. Vengono eseguiti ogni volta che il file viene
# caricato, anche quando pt2.py lo importa: se la logica si rompe, assert ferma
# subito lo script invece di dare una risposta sbagliata.
EXAMPLE = read_input(__file__, example=True)
assert [min_moves(region) for region in EXAMPLE.strip().split("\n\n")] == [28, 36, 48]
assert solve(EXAMPLE) == 48384

# Questo blocco gira solo quando lo script viene eseguito direttamente
# (uv run python 2026/src/day10/pt1.py), non quando pt2.py fa `from pt1 import ...`.
if __name__ == "__main__":
    print(solve(read_input(__file__)))
