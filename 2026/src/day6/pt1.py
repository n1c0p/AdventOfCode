# Giorno 6, parte 1: trovare la luce al centro di una griglia quadrata aggrovigliata.
#
# Ogni riga dell'input è "luce-elenco di luci collegate", con i collegamenti senza direzione:
#   7-8        -> la luce 7 è collegata alla 8
#   5-7,6,2    -> la luce 5 è collegata alla 7, alla 6 e alla 2
# Le luci formano una griglia quadrata collegata in orizzontale e in verticale;
# l'esempio, districato, è:
#   4--9--2
#   1--6--5
#   3--8--7
# e la luce al centro è la 6.

# defaultdict: un dizionario che crea da solo un valore iniziale per le chiavi mancanti.
# deque: una coda a doppio ingresso, veloce sia ad aggiungere in fondo sia a togliere in testa (per la BFS).
from collections import defaultdict, deque
# isqrt: radice quadrata intera (arrotondata per difetto), per ricavare il lato della griglia.
from math import isqrt

# read_input(__file__) legge input.txt dalla stessa cartella di questo script
# (con example=True legge input_example.txt). Sta in 2026/src/aoc_2026/reader.py.
from aoc_2026.reader import read_input


def parse(text: str) -> dict[str, set[str]]:
    """Grafo non orientato: "5-7,6,2" collega 5 con 7, 6 e 2 (e viceversa)."""
    # Il grafo è un dizionario {luce: insieme delle luci collegate}.
    # Con defaultdict(set), leggere una chiave che non c'è crea un insieme vuoto,
    # quindi posso fare graph[x].add(...) senza controllare prima se x esiste.
    graph = defaultdict(set)
    for line in text.split():
        # "5-7,6,2".split("-") -> ["5", "7,6,2"]: i due pezzi vanno in light e others.
        light, others = line.split("-")
        # "7,6,2".split(",") -> ["7", "6", "2"]
        for other in others.split(","):
            # Il collegamento vale nei due sensi, quindi lo registro su entrambe le luci.
            graph[light].add(other)
            graph[other].add(light)
    return graph


def distances(graph: dict[str, set[str]], start: str) -> dict[str, int]:
    """BFS: distanza (numero di cavi) da `start` a ogni luce."""
    # dist ricorda le luci già raggiunte e la loro distanza da start.
    dist = {start: 0}
    # La BFS (visita in ampiezza) usa una coda: le luci escono nello stesso ordine
    # in cui entrano, quindi prima tutte quelle a distanza 1, poi a distanza 2, ecc.
    queue = deque([start])
    while queue:
        # popleft() toglie e restituisce il primo elemento della coda.
        node = queue.popleft()
        for nxt in graph[node]:
            # Se nxt non ha ancora una distanza, è la prima volta che la raggiungo,
            # e la BFS garantisce che questa sia la strada più corta.
            if nxt not in dist:
                dist[nxt] = dist[node] + 1
                # append() aggiunge in fondo alla coda.
                queue.append(nxt)
    return dist


def center(graph: dict[str, set[str]]) -> str:
    # In una griglia quadrata il numero di luci è lato * lato: 9 luci -> lato 3.
    side = isqrt(len(graph))
    # Il centro esiste solo se la griglia è davvero quadrata e il lato è dispari.
    # Il testo dopo la virgola è il messaggio mostrato se l'assert fallisce.
    assert side * side == len(graph) and side % 2 == 1, "serve una griglia quadrata di lato dispari"

    # gli angoli sono le uniche luci con 2 soli collegamenti
    # (le luci sul bordo ne hanno 3, quelle interne 4).
    # .items() restituisce le coppie (luce, insieme dei collegamenti).
    corners = [node for node, links in graph.items() if len(links) == 2]
    assert len(corners) == 4

    # in una griglia la distanza è quella di Manhattan: il centro è l'unica luce
    # che dista esattamente side - 1 cavi da tutti e quattro gli angoli
    # (side // 2 in orizzontale + side // 2 in verticale = side - 1, perché side è dispari).
    # from_corners è una lista di 4 dizionari: le distanze da ciascun angolo.
    from_corners = [distances(graph, c) for c in corners]
    half = side - 1
    # all(...) è True se la luce ha distanza half da OGNI angolo.
    # (middle,) = [...] spacchetta una lista che deve avere esattamente un elemento:
    # se ne avesse zero o più di uno, Python solleverebbe un ValueError.
    # È un controllo gratuito che il centro trovato sia unico.
    (middle,) = [node for node in graph if all(d[node] == half for d in from_corners)]
    return middle


# Controllo sull'esempio del testo: viene eseguito ogni volta che il file viene
# caricato, anche quando pt2.py lo importa. Gli spazi fanno da a capo per .split().
EXAMPLE = "7-8 6-9,8 1-4,6 5-7,6,2 9-2,4 3-1 8-3"
assert center(parse(EXAMPLE)) == "6"

# Questo blocco gira solo quando lo script viene eseguito direttamente
# (uv run python 2026/src/day6/pt1.py), non quando pt2.py fa `from pt1 import ...`.
if __name__ == "__main__":
    print(center(parse(read_input(__file__))))
