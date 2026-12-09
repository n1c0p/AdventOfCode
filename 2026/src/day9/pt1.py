# Giorno 9, parte 1: ricostruire le piste danneggiate di una scheda madre
# e calcolare quanto tempo serve a stamparla.
#
# L'input è una griglia di caratteri, una riga per riga della scheda:
#   ...#..
#   ......
#   F...F.
# Ogni casella è:
#   #                     un ostacolo (non è una pista)
#   .                     una pista danneggiata, di forma sconosciuta
#   | - F 7 L J           una pista intatta, che si collega in due direzioni
#
# Idea: ogni pista si collega in ESATTAMENTE due direzioni, e due caselle vicine
# sono collegate solo se lo dicono entrambe. Quindi ogni "lato" tra due caselle
# o è un collegamento o non lo è. Partendo dai lati certi (piste intatte, ostacoli,
# bordo della scheda) si escludono le forme impossibili delle caselle danneggiate;
# quando tutte le forme rimaste concordano su un lato, quel lato diventa certo e
# aiuta i vicini. Si ripete finché non si scopre più nulla.

# read_input(__file__) legge input.txt dalla stessa cartella di questo script
# (con example=True legge input_example.txt). Sta in 2026/src/aoc_2026/reader.py.
from aoc_2026.reader import read_input

# Per ogni forma, le direzioni in cui si collega:
# U = su (up), D = giù (down), L = sinistra (left), R = destra (right).
# Una stringa come "DR" si usa come un piccolo insieme: "D" in "DR" è True.
SHAPES = {"|": "UD", "-": "LR", "F": "DR", "7": "DL", "L": "UR", "J": "UL"}

# Tempo di stampa base di ogni forma, in microsecondi.
COST = {"|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13}

# Spostamento (riga, colonna) per ogni direzione: su = riga precedente, ecc.
STEP = {"U": (-1, 0), "D": (1, 0), "L": (0, -1), "R": (0, 1)}


def edge_key(r: int, c: int, d: str) -> tuple[str, int, int]:
    """Nome unico del lato tra la casella (r, c) e il suo vicino in direzione d.

    Lo stesso lato visto dalle due caselle deve avere lo stesso nome, così il valore
    scritto da una casella è visto anche dall'altra:
      lato destro di (2, 3)   = ("h", 2, 3) = lato sinistro di (2, 4)
      lato sotto di (2, 3)    = ("v", 2, 3) = lato sopra di (3, 3)
    "h" = lato orizzontale (tra due caselle affiancate), "v" = verticale (una sopra l'altra).
    """
    if d == "U":
        return "v", r - 1, c
    if d == "D":
        return "v", r, c
    if d == "L":
        return "h", r, c - 1
    return "h", r, c  # d == "R"


def deduce(grid: list[str]) -> dict[tuple[int, int], str]:
    """Restituisce {(riga, colonna): forma} per tutte le piste note o dedotte.

    Gli ostacoli e le piste danneggiate di cui non si riesce a dedurre la forma
    non compaiono nel risultato.
    """
    height, width = len(grid), len(grid[0])
    # edges: lato -> True (collegato) / False (non collegato).
    # Un lato assente dal dizionario è ancora sconosciuto.
    edges: dict[tuple[str, int, int], bool] = {}

    def inside(r: int, c: int) -> bool:
        # True se (r, c) è dentro la griglia
        return 0 <= r < height and 0 <= c < width

    def get(r: int, c: int, d: str) -> bool | None:
        # Valore del lato di (r, c) in direzione d: True, False o None (sconosciuto).
        dr, dc = STEP[d]
        if not inside(r + dr, c + dc):
            # Oltre il bordo non c'è nulla a cui collegarsi: il lato è sicuramente False.
            return False
        # dict.get restituisce None se il lato non è ancora stato scoperto.
        return edges.get(edge_key(r, c, d))

    def put(r: int, c: int, d: str, value: bool) -> None:
        # Fissa il valore di un lato. Se era già noto con un valore diverso,
        # l'input sarebbe contraddittorio: assert ferma lo script.
        key = edge_key(r, c, d)
        assert edges.get(key, value) == value, f"lato {key} contraddittorio"
        edges[key] = value

    # 1) Lati certi dalle caselle intatte e dagli ostacoli.
    for r, row in enumerate(grid):  # enumerate dà (indice, elemento): (0, "...#.."), (1, "......"), ...
        for c, tile in enumerate(row):
            if tile in SHAPES:
                # Una pista intatta fissa tutti e 4 i suoi lati:
                # es. "F" -> D e R collegati (True), U e L no (False).
                for d in "UDLR":
                    if inside(r + STEP[d][0], c + STEP[d][1]):
                        put(r, c, d, d in SHAPES[tile])
            elif tile == "#":
                # Un ostacolo non si collega a niente: tutti i suoi lati sono False.
                for d in "UDLR":
                    if inside(r + STEP[d][0], c + STEP[d][1]):
                        put(r, c, d, False)

    # 2) Forme ancora possibili per ogni casella danneggiata: all'inizio tutte e sei.
    #    Dict comprehension: {chiave: valore for ...} crea il dizionario in una riga.
    candidates = {
        (r, c): set(SHAPES) for r, row in enumerate(grid) for c, tile in enumerate(row) if tile == "."
    }

    # 3) Propagazione fino a punto fisso: si ripete finché un giro non cambia nulla.
    changed = True
    while changed:
        changed = False
        for (r, c), shapes in candidates.items():
            # Tengo solo le forme compatibili con tutti i lati già noti:
            # una forma va bene se, per ogni direzione con lato noto, si collega
            # esattamente quando il lato è True.
            # Es. lato U = False e lato L = False -> resta solo "F" (l'unica senza U e senza L).
            possible = {
                s
                for s in shapes
                if all(get(r, c, d) is None or get(r, c, d) == (d in SHAPES[s]) for d in "UDLR")
            }
            if possible != shapes:
                # Modifico l'insieme sul posto, così il dizionario candidates lo vede aggiornato.
                shapes.intersection_update(possible)
                changed = True
            # Se tutte le forme rimaste concordano su una direzione, quel lato è deciso.
            # Es. forme rimaste {"F", "7"}: entrambe vanno giù (D) e nessuna va su (U),
            # quindi D = True e U = False anche senza sapere quale delle due sia.
            for d in "UDLR":
                values = {d in SHAPES[s] for s in shapes}  # insieme di True/False
                if len(values) == 1 and get(r, c, d) is None:
                    # (value,) = values estrae l'unico elemento dell'insieme;
                    # fallirebbe se ce ne fossero 0 o più di 1.
                    (value,) = values
                    put(r, c, d, value)
                    changed = True

    # 4) Risultato: piste intatte più quelle danneggiate con una sola forma rimasta.
    known = {}
    for r, row in enumerate(grid):
        for c, tile in enumerate(row):
            if tile in SHAPES:
                known[r, c] = tile  # known[r, c] è lo stesso di known[(r, c)]
            elif tile == "." and len(candidates[r, c]) == 1:
                # next(iter(insieme)) prende l'unico elemento senza modificare l'insieme.
                known[r, c] = next(iter(candidates[r, c]))
    return known


def print_time(known: dict[tuple[int, int], str]) -> int:
    """Somma dei tempi di stampa: costo base × fattore di posizione.

    Il fattore è 1 + (caselle sopra) + 1000 × (caselle a sinistra),
    cioè 1 + riga + 1000 × colonna con indici da 0.
    Es. una "J" in riga 25, colonna 2: 13 × (1 + 25 + 2000) = 13 × 2026 = 26338.
    """
    return sum(COST[shape] * (1 + r + 1000 * c) for (r, c), shape in known.items())


def parse(text: str) -> list[str]:
    # split() senza argomenti divide su a capo e spazi e ignora le righe vuote finali:
    # "...#..\n......\n" -> ["...#..", "......"]
    return text.split()


# Controlli sui tre esempi del testo. Vengono eseguiti ogni volta che il file viene
# caricato, anche quando pt2.py lo importa: se la logica si rompe, assert ferma
# subito lo script invece di dare una risposta sbagliata.
EXAMPLES = {
    "...#.. ...... F...F. L..7.. ...... ...#..": 290521,
    "F-7 |#| L-J": 50104,
    ".......... .|.F..|... ..|....-.. ...L.F-..J L...#...-. "
    ".....-...| ..7#L..|.. |......... ..||..-.-. ..........": 1853455,
}
for example, expected in EXAMPLES.items():
    assert print_time(deduce(parse(example))) == expected, example

# Questo blocco gira solo quando lo script viene eseguito direttamente
# (uv run python 2026/src/day9/pt1.py), non quando pt2.py fa `from pt1 import ...`.
if __name__ == "__main__":
    print(print_time(deduce(parse(read_input(__file__)))))
