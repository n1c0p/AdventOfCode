# Giorno 10, parte 2: modalità broadcast. Ogni istruzione (su, giù, sinistra,
# destra) arriva a TUTTI i robot della regione: chi può muoversi si muove, chi
# ha un muro davanti resta fermo. Si cerca la sequenza più corta che porta tutti
# i robot nei rifugi nello stesso momento; poi si moltiplicano i risultati.
#
# Stesso input della parte 1 (regioni separate da righe vuote, # . @ S).
# Nell'input vero, e negli esempi, ogni robot sta in un compartimento chiuso tutto
# suo, con un solo rifugio: i robot non si incontrano mai. Ogni robot è quindi una
# piccola "macchina a stati" (stato = casella in cui si trova) e serve una sequenza
# che porti tutte le macchine contemporaneamente nel loro stato finale.
#
# Stato della ricerca = tupla con la posizione di ogni robot. Gli stati possibili
# sono tantissimi (con 12 robot e 17 caselle ciascuno: 17^12), quindi invece di
# una BFS su tutto uso A*, guidato da una stima sempre ottimistica:
#   per ogni COPPIA di robot calcolo in anticipo la distanza esatta (quante
#   istruzioni servono a portare in rifugio almeno quei due insieme); la stima di
#   uno stato è la più grande tra queste distanze. Nessuna sequenza può essere più
#   corta di quella che serve a una sua coppia, quindi A* trova comunque il minimo.

# deque: coda per le BFS (popleft in tempo costante).
from collections import deque
# heapq: coda con priorità su una lista; heappop restituisce sempre l'elemento più piccolo.
import heapq
# combinations(range(3), 2) -> (0, 1), (0, 2), (1, 2): tutte le coppie senza ripetizioni.
from itertools import combinations
# prod: moltiplica tutti gli elementi di una sequenza.
from math import prod

# read_input(__file__) legge input.txt dalla stessa cartella di questo script
# (con example=True legge input_example.txt). Sta in 2026/src/aoc_2026/reader.py.
from aoc_2026.reader import read_input

# Spostamento (riga, colonna) per ogni istruzione. L'ordine conta: l'istruzione
# numero k (0..3) è la k-esima chiave, e le tabelle sotto usano questo indice.
MOVES = {"U": (-1, 0), "D": (1, 0), "L": (0, -1), "R": (0, 1)}
INF = 10**9  # "infinito": distanza di uno stato da cui il rifugio non si raggiunge


class Robot:
    """Un robot nel suo compartimento, con le caselle numerate 0, 1, 2, ...

    Numerare le caselle permette di usare liste invece di dizionari, più veloci:
      step[c][k]  = casella in cui finisce il robot dalla casella c con l'istruzione k
      back[k][c]  = caselle da cui l'istruzione k porta in c (il contrario di step)
      start, shelter = numero della casella di partenza e del rifugio
    """

    def __init__(self, grid: list[str], start: tuple[int, int]):
        def move(cell: tuple[int, int], k: int) -> tuple[int, int]:
            # Applica l'istruzione k: se davanti c'è un muro il robot resta dov'è.
            dr, dc = list(MOVES.values())[k]
            nxt = (cell[0] + dr, cell[1] + dc)
            return cell if grid[nxt[0]][nxt[1]] == "#" else nxt

        # Caselle raggiungibili dal robot (il suo compartimento), con una BFS.
        cells = [start]
        seen = {start}
        queue = deque([start])
        while queue:
            cell = queue.popleft()
            for k in range(len(MOVES)):
                nxt = move(cell, k)
                if nxt not in seen:
                    seen.add(nxt)
                    cells.append(nxt)
                    queue.append(nxt)
        # Numero di ogni casella: il robot parte dalla casella 0 (la prima della lista).
        index = {cell: i for i, cell in enumerate(cells)}
        self.start = 0
        # Il compartimento ha un solo rifugio (lo verifica l'unpacking: errore se 0 o più di 1).
        (self.shelter,) = [i for i, (r, c) in enumerate(cells) if grid[r][c] == "S"]
        # step[c] = lista delle 4 caselle di arrivo, una per istruzione.
        self.step = [[index[move(cell, k)] for k in range(len(MOVES))] for cell in cells]
        # back[k][c]: per ogni istruzione k, chi arriva in c. Una casella contro un muro
        # può avere più predecessori (sé stessa, perché resta ferma, e il vicino).
        self.back = [[[] for _ in cells] for _ in MOVES]
        for c, row in enumerate(self.step):
            for k, nxt in enumerate(row):
                self.back[k][nxt].append(c)


def pair_distances(a: Robot, b: Robot) -> dict[tuple[int, int], int]:
    """Per ogni coppia di posizioni (pa, pb): istruzioni minime per portare a e b
    nei rifugi insieme. BFS all'indietro, partendo dallo stato finale (rifugio, rifugio)."""
    goal = (a.shelter, b.shelter)
    dist = {goal: 0}
    queue = deque([goal])
    while queue:
        sa, sb = queue.popleft()
        for k in range(len(MOVES)):
            # Gli stati da cui l'istruzione k porta in (sa, sb): ogni predecessore di sa
            # combinato con ogni predecessore di sb (la stessa istruzione vale per entrambi).
            for pa in a.back[k][sa]:
                for pb in b.back[k][sb]:
                    if (pa, pb) not in dist:
                        dist[pa, pb] = dist[sa, sb] + 1
                        queue.append((pa, pb))
    return dist


def broadcast_moves(region: str) -> int:
    """Numero minimo di istruzioni broadcast per mettere tutti i robot nei rifugi."""
    grid = region.splitlines()
    robots = [Robot(grid, (r, c)) for r, row in enumerate(grid) for c, ch in enumerate(row) if ch == "@"]
    n = len(robots)
    # Distanze esatte di ogni coppia: dict {(i, j): {(pos_i, pos_j): distanza}}.
    pairs = {(i, j): pair_distances(robots[i], robots[j]) for i, j in combinations(range(n), 2)}

    def estimate(state: tuple[int, ...]) -> int:
        # Stima ottimistica: la coppia più "lontana" dai rifugi. Se una coppia non può
        # più arrivarci (stato assente dal dizionario), lo stato è senza uscita: INF.
        # default=0: con un solo robot non ci sono coppie e la stima vale 0
        # (sempre ottimistica, A* diventa una normale BFS).
        return max((dist.get((state[i], state[j]), INF) for (i, j), dist in pairs.items()), default=0)

    start = tuple(robot.start for robot in robots)
    goal = tuple(robot.shelter for robot in robots)
    # A*: best[stato] = istruzioni minime trovate finora per arrivarci.
    best = {start: 0}
    # Coda con priorità di tuple (stima totale, istruzioni fatte, stato):
    # heappop prende la tupla più piccola, cioè lo stato con la stima totale più bassa.
    heap = [(estimate(start), 0, start)]
    while heap:
        _, done, state = heapq.heappop(heap)
        if done > best[state]:
            continue  # voce vecchia: questo stato è già stato raggiunto con meno istruzioni
        if state == goal:
            # Con una stima che non supera mai il vero, il primo arrivo al traguardo è il minimo.
            return done
        for k in range(len(MOVES)):
            # La stessa istruzione k per tutti: ogni robot va in step[sua posizione][k].
            # tuple(... for ...) costruisce la nuova tupla di posizioni.
            nxt = tuple(robot.step[pos][k] for robot, pos in zip(robots, state))
            if done + 1 < best.get(nxt, INF):
                guess = estimate(nxt)
                if guess >= INF:
                    continue  # da qui i rifugi non sono più raggiungibili insieme
                best[nxt] = done + 1
                heapq.heappush(heap, (done + 1 + guess, done + 1, nxt))
    raise ValueError("nessuna sequenza porta tutti i robot nei rifugi")


def solve(text: str) -> int:
    # Come nella parte 1: regioni separate da righe vuote, risultati moltiplicati.
    return prod(broadcast_moves(region) for region in text.strip().split("\n\n"))


# Controlli sull'esempio del testo (21, 16 e 34 istruzioni). Vengono eseguiti ogni
# volta che il file viene caricato: se la logica si rompe, assert ferma lo script.
EXAMPLE = read_input(__file__, example=True)
assert [broadcast_moves(region) for region in EXAMPLE.strip().split("\n\n")] == [21, 16, 34]

# Questo blocco gira solo quando lo script viene eseguito direttamente
# (uv run python 2026/src/day10/pt2.py).
if __name__ == "__main__":
    print(solve(read_input(__file__)))
