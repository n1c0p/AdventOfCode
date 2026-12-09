# Giorno 7, parte 2: trovare le coordinate della X (dove è sepolto il barile).
#
# Le istruzioni sono le stesse della parte 1, ad esempio:
#   A is at 10606,13707          -> A = (10606, 13707)
#   B is +17,-161 from A         -> B - A = (17, -161)
#   SHOVEL is between F and C    -> 2·SHOVEL - F - C = (0, 0)
# Qui però la X non si trova propagando in avanti come nella parte 1 (ci sono
# dipendenze circolari). Ogni istruzione viene quindi vista come un'equazione
# lineare e l'insieme di tutte come un sistema, risolto con l'eliminazione di
# Gauss-Jordan su frazioni esatte. Il sistema è "sparso": ogni equazione contiene
# al massimo 3 variabili, quindi si usano dizionari invece di una matrice piena.

# defaultdict: un dizionario che, quando si legge una chiave mancante, la crea
# con un valore iniziale (es. defaultdict(int) -> 0, defaultdict(set) -> set()).
from collections import defaultdict
# Fraction: numeri razionali esatti (es. Fraction(1, 3)). A differenza dei float
# non ci sono errori di arrotondamento quando si divide durante l'eliminazione.
from fractions import Fraction

# read_input(__file__) legge input.txt dalla stessa cartella di questo script.
# Sta in 2026/src/aoc_2026/reader.py.
from aoc_2026.reader import read_input
# Riuso della parte 1: l'import non stampa niente perché in pt1.py il print è dentro
# `if __name__ == "__main__"`. Gli assert di pt1 invece vengono eseguiti anche qui.
from pt1 import EXAMPLE, parse  # stesse istruzioni della parte 1

# Alias di tipo: nomi più leggibili per tipi composti (non creano nuove classi).
Point = tuple[int, int]
# un'equazione lineare: {nome: coefficiente} = (costante x, costante y)
# Esempio: "B is +17,-161 from A" -> ({"B": 1, "A": -1}, (17, -161)), cioè
#   1·B - 1·A = 17  sulle x   e   1·B - 1·A = -161  sulle y.
# x e y hanno gli stessi coefficienti, quindi si risolvono insieme con una sola eliminazione.
Equation = tuple[dict[str, Fraction], tuple[Fraction, Fraction]]


def equations(rules) -> list[Equation]:
    """Ogni istruzione è un'equazione lineare sulle posizioni (x e y hanno gli stessi coefficienti)."""
    eqs = []
    # rules viene da pt1.parse: tuple (nome, tipo, argomenti).
    for name, kind, args in rules:
        if kind == "at":  # P = (x, y)
            # Assegnazione multipla: coeffs = {name: 1} e const = args = (x, y).
            coeffs, const = {name: 1}, args
        elif kind == "from":  # P - Q = (dx, dy)
            dx, dy, base = args
            coeffs, const = {name: 1, base: -1}, (dx, dy)
        else:  # 2P - A - B = 0
            # P è il punto medio: P = (A + B) / 2  ->  2P - A - B = 0.
            a, b = args
            # defaultdict(int, {name: 2}) parte da {name: 2}; le chiavi mancanti valgono 0.
            # Così `-= 1` funziona anche se a o b non ci sono ancora, e gestisce i casi
            # strani in cui a == b o a == name (i coefficienti si sommano sulla stessa chiave).
            # Es. "SHOVEL is between F and C" -> {"SHOVEL": 2, "F": -1, "C": -1}.
            coeffs = defaultdict(int, {name: 2})
            coeffs[a] -= 1
            coeffs[b] -= 1
            const = (0, 0)
        # Converte tutto in Fraction:
        # - la dict comprehension {n: Fraction(c) for ...} copia i coefficienti scartando
        #   quelli a zero (`if c` è falso per 0), es. {"P": 1, "A": 0} -> {"P": Fraction(1)};
        # - map(Fraction, const) applica Fraction a ogni costante, tuple(...) ne fa una tupla.
        eqs.append(({n: Fraction(c) for n, c in coeffs.items() if c}, tuple(map(Fraction, const))))
    return eqs


def solve(eqs: list[Equation]) -> dict[str, Point]:
    """Eliminazione di Gauss-Jordan esatta (Fraction) sul sistema sparso.

    Ogni equazione viene risolta rispetto a una sua variabile (il pivot), che poi viene
    sostituita in tutte le altre. Alla fine una variabile è determinata solo se la sua
    equazione non contiene altre variabili libere.
    """
    # Esempio: dopo "A is at 10606,13707" e "B is +17,-161 from A" si avrà
    #   pivots = {"A": ({"A": 1}, (10606, 13707)), "B": ({"B": 1}, (10623, 13546))}
    # cioè ogni equazione ridotta dice "pivot + altri termini = costante".
    pivots: dict[str, Equation] = {}  # pivot -> equazione ridotta con coefficiente 1 sul pivot
    # Indice inverso per trovare in fretta le equazioni da aggiornare quando una
    # variabile diventa pivot. Es. uses["D"] = {"C"} se l'equazione del pivot C contiene D.
    uses = defaultdict(set)  # variabile -> pivot le cui equazioni la contengono

    # Si aggiungono le equazioni una alla volta. (cx, cy) spacchetta la tupla delle costanti.
    for coeffs, (cx, cy) in eqs:
        # Copia del dizionario: lo modificheremo senza alterare l'equazione originale.
        coeffs = dict(coeffs)
        # sostituisce i pivot già trovati
        # La lista [v for v in coeffs if v in pivots] è costruita PRIMA del ciclo:
        # non si può modificare un dizionario (pop/assegnazioni) mentre lo si scorre.
        for var in [v for v in coeffs if v in pivots]:
            # k = coefficiente di var nella nuova equazione; pop lo legge e lo rimuove.
            k = coeffs.pop(var)
            # Equazione del pivot: var + Σ c·v = (px, py), quindi var = (px, py) - Σ c·v.
            p_coeffs, (px, py) = pivots[var]
            # Sostituendo, ogni altra variabile v del pivot riceve -k·c.
            for v, c in p_coeffs.items():
                if v != var:
                    # coeffs.get(v, 0): coefficiente attuale di v, o 0 se non c'è.
                    coeffs[v] = coeffs.get(v, 0) - k * c
                    # Se il coefficiente si è annullato, la variabile sparisce dall'equazione.
                    if not coeffs[v]:
                        del coeffs[v]
            # Le costanti si spostano allo stesso modo: k·(px, py) passa a destra.
            # Es. nuova "B - A = (17, -161)" con A pivot a (10606, 13707), k = -1:
            #   B = (17 + 10606, -161 + 13707) = (10623, 13546).
            cx, cy = cx - k * px, cy - k * py
        # Non è rimasta nessuna variabile: l'equazione era ridondante (0 = 0) oppure
        # contraddiceva le precedenti (0 = qualcosa), che sarebbe un errore nell'input.
        # `cx == cy == 0` è un confronto a catena: equivale a cx == cy and cy == 0.
        if not coeffs:
            assert cx == cy == 0, "istruzioni incoerenti"
            continue
        # sceglie come pivot la variabile meno usata, per limitare il riempimento
        # min(..., key=...) confronta le variabili in base al valore della funzione key.
        # lambda v: (len(uses[v]), v) è una funzione anonima che restituisce una tupla:
        # prima il numero di equazioni che usano v, poi il nome stesso a parità di conteggio
        # (così la scelta è deterministica). Meno usi = meno equazioni da aggiornare e
        # meno nuovi termini ("riempimento") creati nel sistema sparso.
        var = min(coeffs, key=lambda v: (len(uses[v]), v))
        # Normalizzo: divido tutta l'equazione per il coefficiente del pivot, così diventa 1.
        # Es. {"SHOVEL": 2, "F": -1, "C": -1} = (0, 0) con pivot SHOVEL
        #   -> {"SHOVEL": 1, "F": -1/2, "C": -1/2} = (0, 0). Fraction tiene il valore esatto.
        k = coeffs[var]
        coeffs = {v: c / k for v, c in coeffs.items()}
        cx, cy = cx / k, cy / k
        # elimina il nuovo pivot dalle equazioni già ridotte
        # (è la parte "Jordan": ogni pivot deve comparire solo nella propria equazione).
        # list(uses[var]) fa una COPIA dell'insieme: nel ciclo uses viene modificato,
        # e Python non permette di modificare un set mentre lo si scorre.
        for other in list(uses[var]):
            o_coeffs, (ox, oy) = pivots[other]
            # m = coefficiente di var nell'equazione di `other`; viene tolto.
            m = o_coeffs.pop(var)
            # Sottraggo m volte la nuova equazione: le sue altre variabili entrano in `other`.
            for v, c in coeffs.items():
                if v != var:
                    o_coeffs[v] = o_coeffs.get(v, 0) - m * c
                    # Aggiorno l'indice inverso: v ora compare (o non compare più) in `other`.
                    if o_coeffs[v]:
                        uses[v].add(other)
                    else:
                        del o_coeffs[v]
                        # discard, a differenza di remove, non dà errore se l'elemento manca.
                        uses[v].discard(other)
            # Le tuple non si modificano: si salva una nuova tupla con le costanti aggiornate.
            pivots[other] = (o_coeffs, (ox - m * cx, oy - m * cy))
        # var ormai non compare più in nessun'altra equazione ridotta: tolgo la sua voce
        # (il None evita l'errore se la chiave non c'era).
        uses.pop(var, None)
        # Registro la nuova equazione come quella del pivot var...
        pivots[var] = (coeffs, (cx, cy))
        # ...e segno che le sue altre variabili (ancora libere) sono usate da var.
        for v in coeffs:
            if v != var:
                uses[v].add(var)

    # determinate: equazioni rimaste con il solo pivot
    # Un'equazione {"X": 1} = (cx, cy) dice direttamente X = (cx, cy). Se invece contiene
    # ancora altre variabili libere, la posizione dipende da qualcosa di ignoto e non è nota.
    solved = {}
    for var, (coeffs, (cx, cy)) in pivots.items():
        if len(coeffs) == 1:
            # .denominator è il denominatore della frazione: 1 significa che è un intero.
            assert cx.denominator == cy.denominator == 1, f"{var} non ha coordinate intere"
            solved[var] = (int(cx), int(cy))
    return solved


# sull'esempio il sistema completo ritrova la SHOVEL della parte 1
# (assert a livello di modulo: gira a ogni caricamento del file).
assert solve(equations(parse(EXAMPLE)))["SHOVEL"] == (10185, 13797)

# Questo blocco gira solo quando lo script viene eseguito direttamente
# (uv run python 2026/src/day7/pt2.py).
if __name__ == "__main__":
    # Pipeline: testo -> regole (pt1.parse) -> equazioni -> soluzioni; poi prendo la X.
    x, y = solve(equations(parse(read_input(__file__))))["X"]
    # f-string: stampa ad es. "10783,16349".
    print(f"{x},{y}")
