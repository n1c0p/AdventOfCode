# Giorno 12, parte 1: percorso più breve da sinistra a destra in un laboratorio
# costruito per espansioni ricorsive di stanze.
#
# L'input elenca le stanze. Ogni stanza ha un nome di un carattere e due schemi n×n:
#   Room "T":
#
#   92tt9       <- modalità ricorsiva: una griglia di NOMI di altre stanze
#   2929t
#   ...
#
#   ##.##       <- modalità ordinaria: muri (#) e spazi vuoti (.)
#   ##..#
#   ..#..
#   ...
# Il laboratorio parte dalla griglia ricorsiva di "T". Ogni espansione sostituisce
# ogni nome con la griglia ricorsiva di quella stanza (la mappa diventa n volte più
# grande per lato); alla fine ogni nome diventa la sua forma ordinaria n×n.
# Con 8 espansioni e n = 19 la mappa avrebbe 19^10 ≈ 6·10^12 caselle per lato:
# impossibile da costruire.
#
# Osservazione chiave: ogni stanza ordinaria ha una sola porta per lato, sempre al
# centro, e si collega alle vicine solo attraverso quelle porte. Allora:
#   - una stanza ordinaria si riassume con le distanze tra le sue 4 porte (matrice 4×4);
#   - un "blocco" (una stanza ricorsiva già espansa k volte) si riassume allo stesso
#     modo: le distanze tra le 4 porte centrali dei suoi lati, calcolate con Dijkstra
#     sulla griglia n×n dei suoi sotto-blocchi, usando le loro matrici del livello prima.
# Si sale livello per livello fino al livello 8, poi si cerca il percorso sulla
# griglia di "T". Ho verificato che questo coincide con la ricerca su tutta la mappa
# dove la mappa si può costruire (vedi i controlli in fondo e il README).

# re: espressioni regolari, per dividere l'input in stanze.
import re
# deque: coda per la BFS dentro una stanza; heapq: coda con priorità per Dijkstra.
from collections import deque
import heapq

# read_input(__file__) legge input.txt dalla stessa cartella di questo script
# (con example=True legge input_example.txt). Sta in 2026/src/aoc_2026/reader.py.
from aoc_2026.reader import read_input

# I quattro lati: L = sinistra, R = destra, U = sopra, D = sotto.
SIDES = "LRUD"
# Per ogni lato: (spostamento di riga, spostamento di colonna, lato da cui si entra nel vicino).
# Es. uscendo dalla porta destra (R) si entra nella stanza a destra dalla sua porta sinistra (L).
NEIGHBOUR = {"L": (0, -1, "R"), "R": (0, 1, "L"), "U": (-1, 0, "D"), "D": (1, 0, "U")}

# Matrice delle distanze tra le porte: {(lato_da, lato_a): passi}.
Matrix = dict[tuple[str, str], float]
Rooms = dict[str, tuple[list[str], list[str]]]  # nome -> (griglia ricorsiva, griglia ordinaria)


def parse(text: str) -> Rooms:
    """Restituisce {nome: (griglia ricorsiva, griglia ordinaria)}."""
    rooms = {}
    # re.findall con due gruppi restituisce coppie (nome, corpo della stanza).
    #   Room "(.)":\n\n   -> il nome (un carattere qualsiasi) e la riga vuota dopo
    #   (.*?)             -> il corpo, il più corto possibile (?), anche su più righe (re.S)
    #   (?=\n\n\nRoom|\Z) -> si ferma prima della stanza successiva o alla fine del testo
    #                        (?= ... guarda avanti senza consumare caratteri)
    for name, body in re.findall(r'Room "(.)":\n\n(.*?)(?=\n\n\nRoom|\Z)', text.strip(), re.S):
        # I due schemi sono separati da una riga vuota.
        recursive, mundane = body.strip().split("\n\n")
        rooms[name] = (recursive.split(), mundane.split())
    return rooms


def door_distances(cells: list[str]) -> Matrix:
    """Distanze tra le 4 porte di una stanza ordinaria, muovendosi solo al suo interno.

    Le porte sono al centro di ogni lato: con n = 5 la porta sinistra è (2, 0),
    quella destra (2, 4), sopra (0, 2), sotto (4, 2).
    """
    n = len(cells)
    mid = n // 2  # // divisione intera: 5 // 2 = 2
    door = {"L": (mid, 0), "R": (mid, n - 1), "U": (0, mid), "D": (n - 1, mid)}
    # Controllo che l'input rispetti l'ipotesi: ogni lato ha una sola apertura, al centro.
    edges = {"L": [row[0] for row in cells], "R": [row[-1] for row in cells], "U": cells[0], "D": cells[-1]}
    for side, edge in edges.items():
        assert [i for i, ch in enumerate(edge) if ch == "."] == [mid], f"porta {side} non al centro"

    matrix: Matrix = {}
    for side in SIDES:
        # BFS dalla porta `side` a tutte le caselle raggiungibili della stanza.
        dist = {door[side]: 0}
        queue = deque([door[side]])
        while queue:
            r, c = queue.popleft()
            for nr, nc in ((r - 1, c), (r + 1, c), (r, c - 1), (r, c + 1)):
                if 0 <= nr < n and 0 <= nc < n and cells[nr][nc] == "." and (nr, nc) not in dist:
                    dist[nr, nc] = dist[r, c] + 1
                    queue.append((nr, nc))
        for other in SIDES:
            # float("inf") se una porta non è raggiungibile dall'altra.
            matrix[side, other] = dist.get(door[other], float("inf"))
    return matrix


def shortest(grid: list[str], matrices: dict[str, Matrix], sources: dict) -> dict:
    """Dijkstra su una griglia di blocchi, i cui nodi sono le porte: (riga, colonna, lato).

    - dentro un blocco si va da una porta all'altra al costo dato dalla sua matrice;
    - uscendo da una porta si entra nel blocco vicino in 1 passo
      (le due porte sono caselle adiacenti, perché entrambe al centro del lato).
    `sources` sono le porte di partenza con la loro distanza iniziale (di solito 0).
    Restituisce la distanza minima di ogni porta raggiunta.
    """
    n = len(grid)
    best = dict(sources)
    # Coda con priorità: heappop dà sempre la porta con la distanza più piccola.
    heap = [(d, port) for port, d in sources.items()]
    heapq.heapify(heap)  # trasforma la lista in una coda con priorità
    while heap:
        d, (r, c, side) = heapq.heappop(heap)
        if d > best[r, c, side]:
            continue  # voce vecchia: questa porta ha già una distanza migliore
        matrix = matrices[grid[r][c]]
        # Le altre tre porte dello stesso blocco.
        moves = [((r, c, other), d + matrix[side, other]) for other in SIDES if other != side]
        # La porta del blocco vicino, se c'è (ai bordi della griglia non c'è niente).
        dr, dc, entry = NEIGHBOUR[side]
        if 0 <= r + dr < n and 0 <= c + dc < n:
            moves.append(((r + dr, c + dc, entry), d + 1))
        for port, nd in moves:
            if nd < best.get(port, float("inf")):
                best[port] = nd
                heapq.heappush(heap, (nd, port))
    return best


def block_matrices(rooms: Rooms, level: int) -> dict[str, Matrix]:
    """Matrici 4×4 di ogni stanza espansa `level` volte e poi resa ordinaria.

    Livello 0: la stanza ordinaria. Livello k: la griglia ricorsiva della stanza,
    i cui n×n sotto-blocchi sono di livello k-1.
    """
    matrices = {name: door_distances(mundane) for name, (_, mundane) in rooms.items()}
    for _ in range(level):
        new = {}
        for name, (recursive, _) in rooms.items():
            n = len(recursive)
            mid = n // 2
            # Le porte di un blocco sono le porte dei sotto-blocchi al centro dei suoi lati.
            # Es. la porta sinistra del blocco è la porta sinistra del sotto-blocco (mid, 0).
            door = {"L": (mid, 0), "R": (mid, n - 1), "U": (0, mid), "D": (n - 1, mid)}
            matrix: Matrix = {}
            for side in SIDES:
                r, c = door[side]
                best = shortest(recursive, matrices, {(r, c, side): 0})
                for other in SIDES:
                    r2, c2 = door[other]
                    # Distanza fino alla porta `other` del blocco, o infinito se non raggiunta.
                    matrix[side, other] = best.get((r2, c2, other), float("inf"))
            new[name] = matrix
        matrices = new  # il livello appena calcolato diventa la base del successivo
    return matrices


def solve(text: str, expansions: int = 8) -> int:
    rooms = parse(text)
    # La mappa finale è la griglia ricorsiva di "T" in cui ogni nome è un blocco
    # espanso `expansions` volte e poi reso ordinario.
    grid = rooms["T"][0]
    n = len(grid)
    matrices = block_matrices(rooms, expansions)
    # Partenza: le porte sinistre dei blocchi della prima colonna. Nella colonna più a
    # sinistra della mappa gli unici spazi vuoti sono le porte sinistre delle stanze
    # ordinarie; si passa da una all'altra attraverso le stanze, quindi basta partire
    # dalle porte sinistre dei blocchi e lasciar fare a Dijkstra.
    # Arrivo: la porta destra più vicina tra i blocchi dell'ultima colonna.
    best = shortest(grid, matrices, {(r, 0, "L"): 0 for r in range(n)})
    return min(best.get((r, n - 1, "R"), float("inf")) for r in range(n))


def brute_force(text: str, expansions: int) -> int:
    """Costruisce davvero la mappa e fa una BFS: solo per controllare solve sui casi piccoli."""
    rooms = parse(text)
    grid = rooms["T"][0]
    n = len(grid)
    for _ in range(expansions):
        # Ogni riga di nomi diventa n righe: la riga i è l'unione delle righe i delle griglie ricorsive.
        grid = ["".join(rooms[ch][0][i] for ch in row) for row in grid for i in range(n)]
    cells = ["".join(rooms[ch][1][i] for ch in row) for row in grid for i in range(n)]
    size = len(cells)
    dist = {(r, 0): 0 for r in range(size) if cells[r][0] == "."}  # partenza: colonna sinistra
    queue = deque(dist)
    while queue:
        r, c = queue.popleft()
        if c == size - 1:
            return dist[r, c]  # la BFS trova per prima la casella più vicina della colonna destra
        for nr, nc in ((r - 1, c), (r + 1, c), (r, c - 1), (r, c + 1)):
            if 0 <= nr < size and 0 <= nc < size and cells[nr][nc] == "." and (nr, nc) not in dist:
                dist[nr, nc] = dist[r, c] + 1
                queue.append((nr, nc))
    raise ValueError("nessun percorso")


# Controlli sull'esempio del testo (eseguiti anche all'import):
EXAMPLE = read_input(__file__, example=True)
# 40 passi senza espansioni (la mappa 25×25 del testo) e 19472200 con 8 espansioni.
assert solve(EXAMPLE, 0) == 40
assert solve(EXAMPLE, 8) == 19472200
# Confronto con la mappa costruita davvero per 1 e 2 espansioni (125×125 e 625×625 caselle).
assert all(solve(EXAMPLE, k) == brute_force(EXAMPLE, k) for k in (1, 2))

# Questo blocco gira solo quando lo script viene eseguito direttamente
# (uv run python 2026/src/day12/pt1.py), non quando pt2.py fa `from pt1 import ...`.
if __name__ == "__main__":
    print(solve(read_input(__file__)))
