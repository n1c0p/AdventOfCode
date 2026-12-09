# Giorno 6, parte 2: orientare la griglia e trovare le coordinate della luce 2026.
#
# Stesso input della parte 1 (righe "luce-collegate", es. "5-7,6,2").
# La griglia va ruotata e/o ribaltata in modo che le luci 1, 2 e 3 cadano
# in coordinate date; poi si legge dove finisce la luce cercata.
# Nell'esempio, con 1 in (11,20), 2 in (10,22) e 3 in (12,20), la luce 7 finisce in (12,22).
# Il risultato si stampa come "x,y".

# isqrt: radice quadrata intera, per ricavare il lato della griglia dal numero di luci.
from math import isqrt

# read_input(__file__) legge input.txt dalla stessa cartella di questo script
# (con example=True legge input_example.txt). Sta in 2026/src/aoc_2026/reader.py.
from aoc_2026.reader import read_input
# Quando si esegue "python 2026/src/day6/pt2.py", Python aggiunge la cartella dello script
# ai percorsi di ricerca dei moduli, quindi pt1.py (che sta accanto) si importa come "pt1".
# L'import esegue anche gli assert di pt1, ma non il suo blocco if __name__ == "__main__".
from pt1 import EXAMPLE, distances, parse  # stesso grafo della parte 1

# Alias di tipo: "Point" è solo un nome più leggibile per una coppia di interi (x, y).
Point = tuple[int, int]

# le 8 simmetrie del quadrato: 4 rotazioni, ciascuna con o senza ribaltamento
# Ogni elemento è una lambda, cioè una piccola funzione senza nome:
# "lambda x, y: (-y, x)" equivale a "def f(x, y): return (-y, x)".
# Prima riga: rotazioni di 0°, 90°, 180°, 270° (es. (1, 0) -> (0, 1) con la seconda).
# Seconda riga: le stesse, precedute da un ribaltamento.
SYMMETRIES = [
    lambda x, y: (x, y), lambda x, y: (-y, x), lambda x, y: (-x, -y), lambda x, y: (y, -x),
    lambda x, y: (-x, y), lambda x, y: (y, x), lambda x, y: (x, -y), lambda x, y: (-y, -x),
]


def grid_coords(graph: dict[str, set[str]]) -> dict[str, Point]:
    """Coordinate (x, y) di ogni luce in un sistema locale qualsiasi.

    Con l'angolo A in (0, 0) e un angolo adiacente B in (s, 0), dove s = lato - 1,
    le distanze di Manhattan danno dA = x + y e dB = (s - x) + y, quindi:
    x = (dA - dB + s) / 2 e y = (dA + dB - s) / 2.
    """
    # s è la distanza fra due angoli adiacenti: con 9 luci il lato è 3 e s = 2.
    s = isqrt(len(graph)) - 1
    # Gli angoli sono le luci con solo 2 collegamenti (come nella parte 1).
    corners = [node for node, links in graph.items() if len(links) == 2]
    # Distanze di tutte le luci dal primo angolo A.
    d_a = distances(graph, corners[0])
    # Gli angoli adiacenti ad A distano s, quello opposto 2*s: next(...) prende il primo
    # angolo del generatore che soddisfa la condizione.
    corner_b = next(c for c in corners if d_a[c] == s)  # uno dei due angoli adiacenti ad A
    d_b = distances(graph, corner_b)
    # Comprensione di dizionario {chiave: valore for ...}: per ogni luce n applico le formule
    # della docstring. // è la divisione intera (qui il risultato è sempre esatto).
    # Esempio sull'esempio del puzzle: per la luce centrale dA = 2, dB = 2, s = 2
    #   x = (2 - 2 + 2) // 2 = 1,  y = (2 + 2 - 2) // 2 = 1  -> (1, 1)
    return {n: ((d_a[n] - d_b[n] + s) // 2, (d_a[n] + d_b[n] - s) // 2) for n in graph}


def place(graph: dict[str, set[str]], anchors: dict[str, Point], target: str) -> Point:
    """Coordinate di `target` dopo aver orientato la griglia in modo che le luci `anchors` cadano dove richiesto."""
    # Coordinate locali di tutte le luci (orientamento ancora arbitrario).
    local = grid_coords(graph)
    # Raccolgo in un insieme le posizioni di target ottenute con le simmetrie valide.
    solutions = set()
    # Provo ognuna delle 8 simmetrie (sym è una delle lambda di SYMMETRIES).
    for sym in SYMMETRIES:
        # la prima ancora fissa la traslazione; le altre verificano la simmetria scelta
        # iter(...) crea un iteratore sulle coppie (luce, punto) e next(...) prende la prima:
        # con anchors = {"1": (11, 20), ...} ottengo ("1", (11, 20)).
        # "first, (fx, fy) = ..." spacchetta in un colpo solo anche la tupla interna:
        # first = "1", fx = 11, fy = 20.
        first, (fx, fy) = next(iter(anchors.items()))
        # sym(*local[first]): l'asterisco spacchetta la tupla (x, y) in due argomenti separati,
        # cioè sym(x, y) invece di sym((x, y)). Ottengo la posizione ruotata/ribaltata.
        sx, sy = sym(*local[first])
        # Spostamento (traslazione) che porta la prima ancora esattamente dove richiesto.
        dx, dy = fx - sx, fy - sy

        # Funzione definita dentro il ciclo (una "closure"): usa sym, dx e dy del giro corrente.
        # Dato un nodo, applica la simmetria e poi lo spostamento.
        def moved(node: str) -> Point:
            x, y = sym(*local[node])
            return x + dx, y + dy

        # La simmetria è giusta se TUTTE le ancore finiscono nel punto richiesto
        # (la prima ci finisce per costruzione, le altre fanno da verifica).
        if all(moved(node) == point for node, point in anchors.items()):
            solutions.add(moved(target))
    # (result,) = solutions spacchetta un insieme che deve avere esattamente un elemento:
    # se le soluzioni fossero zero o più di una, Python solleverebbe un ValueError.
    (result,) = solutions  # deve esistere un solo orientamento valido
    return result


# Controllo sull'esempio del testo: viene eseguito anche a ogni avvio dello script.
assert place(parse(EXAMPLE), {"1": (11, 20), "2": (10, 22), "3": (12, 20)}, "7") == (12, 22)

# Questo blocco gira solo quando lo script viene eseguito direttamente.
if __name__ == "__main__":
    # place restituisce una tupla (x, y) che spacchetto in due variabili.
    x, y = place(parse(read_input(__file__)), {"1": (47, 30), "2": (29, 59), "3": (56, 35)}, "2026")
    # f-string: i valori tra graffe vengono inseriti nel testo, es. "28,53".
    print(f"{x},{y}")
