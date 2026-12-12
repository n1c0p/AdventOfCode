# Giorno 11, parte 2: il programma va letto al contrario. Riceve l'ID di una
# posizione (un intero qualsiasi, anche negativo) e restituisce il numero di un
# oggetto. Bisogna contare QUANTI ID di posizione producono l'oggetto 2026.
#
# Stesso input della parte 1 (istruzioni "acc = acc + X" / "acc = X - acc",
# con condizione facoltativa "if acc < Y" / "if acc > Y").
#
# Le soluzioni sono tantissime (circa 2·10^14), quindi non si possono elencare:
# l'insieme esploderebbe in memoria. Invece si conta.
#
# Idea: dopo ogni istruzione tengo una funzione "conteggio":
#     count(v) = quanti valori iniziali portano l'accumulatore al valore v.
# All'inizio count(v) = 1 per ogni intero v (ogni ID parte da se stesso).
# Ogni istruzione sposta (acc + X) o ribalta (X - acc) i valori, sempre con
# pendenza ±1, quindi count resta "a gradini": costante su intervalli. La
# rappresento come lista di intervalli (inizio, fine, conteggio), che restano
# pochi (al massimo un centinaio) anche se i conteggi diventano enormi.
# Alla fine la risposta è count(2026).

# defaultdict(int): dizionario che vale 0 per le chiavi mancanti; comodo per sommare.
from collections import defaultdict
# inf: infinito (un float). Serve per l'intervallo iniziale "tutti gli interi":
# -inf < qualsiasi numero < inf, e inf + 1 == inf, quindi i calcoli restano validi.
from math import inf

# read_input(__file__) legge input.txt dalla stessa cartella di questo script.
from aoc_2026.reader import read_input
# Riuso dalla parte 1: parse scompone le istruzioni in (tipo, X, condizione),
# run esegue il programma su un valore (serve solo per i controlli).
# L'import non stampa niente perché in pt1.py il print è dentro
# `if __name__ == "__main__"`; gli assert di pt1 invece vengono eseguiti anche qui.
from pt1 import EXAMPLE, parse, run

# Un intervallo di valori dell'accumulatore, estremi compresi, con il numero di
# valori iniziali che arrivano su ciascun valore dell'intervallo.
# Es. (10, 15, 2): ognuno dei valori 10, 11, ..., 15 è raggiunto da 2 valori iniziali.
Piece = tuple[float, float, int]


def split(lo: float, hi: float, condition) -> tuple[tuple, tuple]:
    """Divide l'intervallo [lo, hi] in (parte dove l'istruzione si esegue, parte dove no).

    Una parte vuota ha inizio > fine. Esempio con "if acc < 100" e [90, 120]:
      eseguita = [90, 99]      saltata = [100, 120]
    """
    if condition is None:
        return (lo, hi), (1, 0)  # nessuna condizione: si esegue sempre; (1, 0) è vuoto
    op, y = condition
    if op == "<":
        # min/max tagliano l'intervallo al confine della condizione.
        return (lo, min(hi, y - 1)), (max(lo, y), hi)
    # op == ">"
    return (max(lo, y + 1), hi), (lo, min(hi, y))


def normalize(pieces: list[Piece]) -> list[Piece]:
    """Rende gli intervalli disgiunti sommando i conteggi dove si sovrappongono.

    Tecnica degli "eventi": un intervallo (lo, hi, c) aggiunge c in lo e toglie c in hi+1.
    Scorrendo i punti in ordine, la somma corrente è il conteggio tra un punto e il successivo.
    Es. (0, 9, 1) e (5, 14, 2) -> eventi {0: +1, 5: +2, 10: -1, 15: -2}
        -> intervalli (0, 4, 1), (5, 9, 3), (10, 14, 2).
    """
    events = defaultdict(int)
    for lo, hi, c in pieces:
        events[lo] += c
        events[hi + 1] -= c
    points = sorted(events)
    result: list[Piece] = []
    total = 0
    # zip(points, points[1:]) dà le coppie di punti consecutivi: (p0, p1), (p1, p2), ...
    for start, nxt in zip(points, points[1:]):
        total += events[start]
        if total == 0:
            continue  # tratto non raggiunto da nessun valore iniziale: non serve tenerlo
        # Se il tratto continua il precedente con lo stesso conteggio, li unisco,
        # così la lista resta corta.
        if result and result[-1][1] == start - 1 and result[-1][2] == total:
            result[-1] = (result[-1][0], nxt - 1, total)
        else:
            result.append((start, nxt - 1, total))
    return result


def count_preimages(program, target: int) -> int:
    """Quanti valori iniziali (interi qualsiasi) portano il programma a `target`."""
    pieces: list[Piece] = [(-inf, inf, 1)]  # all'inizio: ogni intero, raggiunto da se stesso
    for kind, x, condition in program:
        moved: list[Piece] = []
        for lo, hi, c in pieces:
            (run_lo, run_hi), (skip_lo, skip_hi) = split(lo, hi, condition)
            if run_lo <= run_hi:
                if kind == "add":
                    # acc + X: l'intervallo si sposta di X. Es. [90, 99] + 10 -> [100, 109].
                    moved.append((run_lo + x, run_hi + x, c))
                else:
                    # X - acc: l'intervallo si ribalta, gli estremi si scambiano.
                    # Es. 93 - [10, 20] -> [73, 83].
                    moved.append((x - run_hi, x - run_lo, c))
            if skip_lo <= skip_hi:
                # Condizione falsa: i valori restano dove sono.
                moved.append((skip_lo, skip_hi, c))
        # Le parti spostate possono finire sopra quelle rimaste ferme:
        # normalize somma i conteggi dove si sovrappongono.
        pieces = normalize(moved)
    # next(..., 0): conteggio dell'intervallo che contiene target, oppure 0 se nessuno lo contiene.
    return next((c for lo, hi, c in pieces if lo <= target <= hi), 0)


# Controlli (eseguiti anche all'import).
example = parse(EXAMPLE)
# L'esempio del testo: 40 posizioni producono l'oggetto 2026.
assert count_preimages(example, 2026) == 40
# Confronto con la forza bruta sull'esempio: provo tutti gli ID in un intervallo ampio
# (l'esempio sposta i valori al massimo di qualche migliaio) e conto dove finiscono.
brute = defaultdict(int)
for start in range(-20_000, 20_000):
    brute[run(example, start)] += 1
assert all(count_preimages(example, v) == brute[v] for v in range(-1000, 6000, 37))

# Questo blocco gira solo quando lo script viene eseguito direttamente
# (uv run python 2026/src/day11/pt2.py).
if __name__ == "__main__":
    print(count_preimages(parse(read_input(__file__)), 2026))
