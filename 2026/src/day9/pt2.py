# Giorno 9, parte 2: riparare TUTTE le piste danneggiate in modo che le piste
# formino un unico anello chiuso, e calcolare il tempo di stampa.
#
# Stesso input della parte 1 (una griglia con # . | - F 7 L J). Adesso:
#   - ogni casella che non è un ostacolo è una pista (nessuna resta "sconosciuta");
#   - ogni pista si collega in esattamente 2 direzioni;
#   - tutte insieme formano UN SOLO anello che passa per tutte le caselle.
#
# Ragiono sui lati tra caselle vicine (entrambe non ostacoli): ogni lato è
# collegato (True) o no (False). Regole usate per dedurre i lati:
#   1. una casella ha esattamente 2 lati True:
#      - se ne ha già 2, gli altri lati sconosciuti sono False;
#      - se lati True + lati sconosciuti = 2, quelli sconosciuti sono tutti True;
#   2. un lato non può chiudere un anello prima che l'anello passi per tutte le
#      caselle: se due caselle sono le due estremità dello stesso tratto di
#      pista, il lato tra loro è False (finché il tratto non è completo).
# Sull'input vero (e sugli esempi) queste regole bastano a decidere ogni lato,
# senza dover tirare a indovinare.

# read_input(__file__) legge input.txt dalla stessa cartella di questo script.
from aoc_2026.reader import read_input

# Riuso dalla parte 1:
#   deduce  -> forme già note o dedotte (punto di partenza)
#   parse   -> testo -> lista di righe
#   SHAPES  -> direzioni di ogni forma, es. "F" -> "DR"
#   COST    -> tempo base di ogni forma
#   STEP    -> spostamento (riga, colonna) per ogni direzione
# L'import funziona perché il print di pt1.py è dentro `if __name__ == "__main__"`;
# gli assert di pt1.py invece vengono eseguiti anche qui, all'import.
from pt1 import COST, SHAPES, STEP, deduce, parse

Cell = tuple[int, int]  # alias di tipo: una casella è (riga, colonna)


def repair(grid: list[str]) -> dict[Cell, str]:
    """Restituisce {(riga, colonna): forma} per OGNI casella che non è un ostacolo."""
    height, width = len(grid), len(grid[0])
    # Tutte le caselle-pista (cioè non ostacoli).
    cells = {(r, c) for r in range(height) for c in range(width) if grid[r][c] != "#"}
    n = len(cells)  # un anello che passa per n caselle ha esattamente n lati True

    # Vicini di ogni casella che sono a loro volta piste (niente ostacoli, niente fuori bordo).
    # Un lato verso un ostacolo o verso il bordo è sempre False, quindi non lo considero nemmeno.
    neighbours = {
        (r, c): [(r + dr, c + dc) for dr, dc in STEP.values() if (r + dr, c + dc) in cells]
        for r, c in cells
    }

    def key(a: Cell, b: Cell) -> tuple[Cell, Cell]:
        # Lo stesso lato visto da a o da b deve avere un solo nome: metto prima la casella "minore".
        # Le tuple si confrontano elemento per elemento: (2, 3) < (2, 4) < (3, 0).
        return (a, b) if a < b else (b, a)

    edges: dict[tuple[Cell, Cell], bool] = {}  # lato -> True/False; assente = sconosciuto
    degree = dict.fromkeys(cells, 0)  # numero di lati True di ogni casella, all'inizio 0
    # Estremità dei tratti di pista: per ogni casella che è l'estremità di un tratto,
    # other_end[casella] = l'altra estremità dello stesso tratto.
    # Es. tratto A-B-C: other_end[A] = C e other_end[C] = A. Una casella isolata
    # non compare: la sua "altra estremità" è se stessa.
    other_end: dict[Cell, Cell] = {}
    true_edges = 0
    queue: list[Cell] = []  # caselle da ricontrollare perché un loro lato è cambiato

    def set_edge(a: Cell, b: Cell, value: bool) -> None:
        nonlocal true_edges  # nonlocal: modifico la variabile della funzione esterna, non una copia
        k = key(a, b)
        if k in edges:
            # Lato già deciso: deve essere coerente, altrimenti l'input non ha soluzione.
            assert edges[k] == value, f"lato {k} contraddittorio"
            return
        edges[k] = value
        # a e b hanno un lato in meno da decidere: vanno ricontrollate.
        queue.extend((a, b))
        if not value:
            return
        degree[a] += 1
        degree[b] += 1
        assert degree[a] <= 2 and degree[b] <= 2, "una casella con più di 2 collegamenti"
        true_edges += 1
        # Unisco i tratti di a e di b. pop(x, x) toglie x dal dizionario e restituisce
        # il suo valore, oppure x stesso se x non c'era (casella isolata).
        end_a = other_end.pop(a, a)
        end_b = other_end.pop(b, b)
        if end_a == b:
            # a e b erano le due estremità dello stesso tratto: questo lato chiude l'anello.
            # È ammesso solo se l'anello è completo, cioè con n lati True.
            assert true_edges == n, "anello chiuso prima di passare per tutte le caselle"
            return
        # Il nuovo tratto va da end_a a end_b.
        # Es. tratti A-B e C-D, aggiungo il lato B-C: nuovo tratto A-B-C-D, estremità A e D.
        other_end[end_a] = end_b
        other_end[end_b] = end_a
        # Regola 2: se le due nuove estremità sono vicine, il lato tra loro chiuderebbe
        # un anello troppo piccolo, quindi è False (a meno che manchi solo quel lato).
        # "not in edges": se il tratto è lungo solo 2 caselle, le estremità sono proprio
        # a e b e il lato tra loro è quello appena messo a True, da non toccare.
        if true_edges + 1 < n and end_b in neighbours[end_a] and key(end_a, end_b) not in edges:
            set_edge(end_a, end_b, False)

    # 1) Punto di partenza: le forme note o dedotte nella parte 1 fissano i loro lati.
    for (r, c), shape in deduce(grid).items():
        for d, (dr, dc) in STEP.items():
            other = (r + dr, c + dc)
            if other in cells:
                set_edge((r, c), other, d in SHAPES[shape])
            else:
                # Una forma che punta verso un ostacolo o fuori bordo sarebbe impossibile.
                assert d not in SHAPES[shape], f"{shape} in {(r, c)} punta nel vuoto"

    # 2) Propagazione della regola 1 finché ci sono caselle da ricontrollare.
    queue.extend(cells)  # all'inizio controllo tutte le caselle
    while queue:
        x = queue.pop()  # pop() senza indice prende l'ultimo elemento (uso la lista come pila)
        unknown = [y for y in neighbours[x] if key(x, y) not in edges]
        if not unknown:
            continue
        if degree[x] == 2:
            # Ha già i suoi 2 collegamenti: tutti gli altri lati sono False.
            for y in unknown:
                set_edge(x, y, False)
        elif degree[x] + len(unknown) == 2:
            # Restano esattamente i lati che servono per arrivare a 2: sono tutti True.
            for y in unknown:
                set_edge(x, y, True)
        else:
            # Ancora troppe possibilità: aspetto che i vicini decidano qualcosa.
            # (assert: non devono restare meno lati di quelli necessari)
            assert degree[x] + len(unknown) > 2

    # Le regole devono aver deciso tutto: n lati True e ogni casella con 2 collegamenti.
    # ponytail: solo deduzione, niente tentativi; se un input lasciasse caselle indecise
    # servirebbe una ricerca con backtracking (provare un lato, propagare, tornare indietro).
    assert true_edges == n and all(degree[x] == 2 for x in cells), "deduzione incompleta"

    # 3) Da lati a forme: le direzioni con lato True danno la forma della casella.
    #    Es. lati True verso giù e verso destra -> direzioni "DR" -> forma "F".
    shapes = {}
    for r, c in cells:
        dirs = {
            d
            for d, (dr, dc) in STEP.items()
            if edges.get(key((r, c), (r + dr, c + dc)))  # get: None fuori dalle piste -> falso
        }
        # next(...) prende la prima (e unica) forma con esattamente quelle due direzioni.
        shapes[r, c] = next(s for s, ds in SHAPES.items() if set(ds) == dirs)
    return shapes


def print_time(shapes: dict[Cell, str]) -> int:
    # Come nella parte 1: costo base × (1 + riga + 1000 × colonna).
    return sum(COST[s] * (1 + r + 1000 * c) for (r, c), s in shapes.items())


# Controlli sugli esempi del testo (eseguiti anche all'import).
EXAMPLES = {
    "...#.. ...... F...F. L..7.. ...... ...#..": 662985,
    ".......... .|.F..|... ..|....-.. ...L.F-..J L...#...-. "
    ".....-...| ..7#L..|.. |......... ..||..-.-. ..........": 2663193,
}
for example, expected in EXAMPLES.items():
    assert print_time(repair(parse(example))) == expected, example

if __name__ == "__main__":
    print(print_time(repair(parse(read_input(__file__)))))
