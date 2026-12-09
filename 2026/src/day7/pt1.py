# Giorno 7, parte 1: trovare le coordinate della SHOVEL (la pala).
#
# Ogni riga dell'input è un'istruzione su una posizione 2D, in uno di tre formati:
#   A is at 10606,13707          -> A si trova esattamente in (10606, 13707)
#   B is +17,-161 from A         -> B = A spostata di (+17, -161)
#   SHOVEL is between F and C    -> SHOVEL è il punto medio fra F e C
# Le istruzioni sono in ordine sparso e molte non servono (riguardano nomi mai
# definiti). Il metodo: si parte dalle posizioni note ("at") e si propagano
# ripetutamente alle altre regole finché non si scopre più niente (punto fisso).

# re: modulo della libreria standard per le espressioni regolari,
# usato per riconoscere i tre formati di riga ed estrarne i pezzi.
import re

# read_input(__file__) legge input.txt dalla stessa cartella di questo script
# (con example=True legge input_example.txt). Sta in 2026/src/aoc_2026/reader.py.
from aoc_2026.reader import read_input

# Alias di tipo: d'ora in poi "Point" è solo un nome più leggibile per
# tuple[int, int], cioè una coppia (x, y) di interi. Non crea una nuova classe.
Point = tuple[int, int]

# re.compile prepara un'espressione regolare una volta sola, per riusarla su ogni riga.
# Ogni coppia di parentesi tonde è un gruppo, letto poi con m[1], m[2], ...
#   (\w+)    -> un nome (lettere/cifre), es. "A" o "SHOVEL"
#   (-?\d+)  -> un intero con segno meno facoltativo, es. "10606" o "-3"
#   ([+-]\d+)-> un intero con segno obbligatorio, es. "+17" o "-161"
# Esempio: AT su "A is at 10606,13707" -> gruppi "A", "10606", "13707".
AT = re.compile(r"(\w+) is at (-?\d+),(-?\d+)")
# Esempio: "B is +17,-161 from A" -> gruppi "B", "+17", "-161", "A".
FROM = re.compile(r"(\w+) is ([+-]\d+),([+-]\d+) from (\w+)")
# Esempio: "SHOVEL is between F and C" -> gruppi "SHOVEL", "F", "C".
BETWEEN = re.compile(r"(\w+) is between (\w+) and (\w+)")


def parse(text: str) -> list[tuple[str, str, tuple]]:
    """Ogni riga diventa (nome, tipo, argomenti). Lo stesso nome può comparire su più righe."""
    rules = []
    # splitlines() divide il testo in una lista di righe (senza il "\n" finale).
    for line in text.splitlines():
        # `:=` è l'operatore "walrus": assegna e restituisce il valore nello stesso punto.
        # Qui m riceve il risultato di fullmatch e l'if controlla se è "vero":
        # fullmatch restituisce un oggetto match se TUTTA la riga rispetta il modello,
        # altrimenti None (che conta come falso). Senza walrus servirebbero due righe:
        #   m = AT.fullmatch(line)
        #   if m: ...
        if m := AT.fullmatch(line):
            # "A is at 10606,13707" -> ("A", "at", (10606, 13707))
            # int("+17") e int("-3") funzionano: int accetta il segno.
            rules.append((m[1], "at", (int(m[2]), int(m[3]))))
        elif m := FROM.fullmatch(line):
            # "B is +17,-161 from A" -> ("B", "from", (17, -161, "A"))
            rules.append((m[1], "from", (int(m[2]), int(m[3]), m[4])))
        elif m := BETWEEN.fullmatch(line):
            # "SHOVEL is between F and C" -> ("SHOVEL", "between", ("F", "C"))
            rules.append((m[1], "between", (m[2], m[3])))
        else:
            # Riga che non rispetta nessun formato: meglio fermarsi subito con un errore
            # chiaro. f"...{line!r}" è una f-string: inserisce il valore di line nel testo;
            # !r usa repr(), che mostra la stringa tra apici (utile per vedere spazi strani).
            raise ValueError(f"riga non riconosciuta: {line!r}")
    return rules


# `Point | None` nel tipo di ritorno significa "un Point oppure None".
def evaluate(kind: str, args: tuple, known: dict[str, Point]) -> Point | None:
    """Posizione data da una regola, oppure None se dipende da posizioni ancora ignote."""
    # "at": la posizione è già scritta nella regola, es. args = (10606, 13707).
    if kind == "at":
        return args
    if kind == "from":
        # Spacchettamento di tupla: args = (17, -161, "A") -> dx=17, dy=-161, base="A".
        dx, dy, base = args
        # Si può calcolare solo se la posizione di partenza è già nota.
        if base in known:
            x, y = known[base]
            # Es. A=(10606, 13707) -> B=(10623, 13546). La virgola crea la tupla (x, y).
            return x + dx, y + dy
        return None
    # Se arriviamo qui il tipo è "between": args = ("F", "C").
    a, b = args
    # Il punto medio richiede che entrambi gli estremi siano noti.
    if a in known and b in known:
        # Spacchettamento annidato: known[a] = (ax, ay) e known[b] = (bx, by) in una riga.
        (ax, ay), (bx, by) = known[a], known[b]
        # assert controlla una condizione e, se è falsa, ferma il programma con il
        # messaggio dato. Qui verifica che le somme siano pari, cioè che il punto
        # medio abbia coordinate intere (altrimenti l'input sarebbe incoerente).
        assert (ax + bx) % 2 == 0 and (ay + by) % 2 == 0, "punto medio non intero"
        # // è la divisione intera. Es. F=(9960, 13817), C=(10410, 13777) -> (10185, 13797).
        return (ax + bx) // 2, (ay + by) // 2
    return None


def locate(rules: list[tuple[str, str, tuple]]) -> dict[str, Point]:
    """Propaga le posizioni note finché non se ne scoprono di nuove (punto fisso).

    Le regole che dipendono da nomi mai definiti, o da cicli, restano semplicemente
    irrisolte: sono le istruzioni "che non c'entrano" del testo.
    """
    # Dizionario nome -> posizione per i punti già determinati, es. {"A": (10606, 13707)}.
    known: dict[str, Point] = {}
    # Ciclo "a punto fisso": si ripassano tutte le regole finché un giro intero
    # non aggiunge nessuna posizione nuova. Serve perché l'ordine delle righe è casuale:
    # nell'esempio "D is between E and B" si risolve solo dopo che B è stata trovata.
    changed = True
    while changed:
        changed = False
        # Ogni regola è una tupla (nome, tipo, argomenti), spacchettata nel for.
        for name, kind, args in rules:
            point = evaluate(kind, args, known)
            # Regola non ancora calcolabile: si passa alla successiva (riproveremo al giro dopo).
            if point is None:
                continue
            if name not in known:
                # Posizione nuova: la registro e segno che serve un altro giro.
                known[name] = point
                changed = True
            else:
                # Il nome era già noto da un'altra regola: le due devono dare lo stesso punto.
                assert known[name] == point, f"definizioni incoerenti per {name}"
    return known


# Controllo sull'esempio del testo (stringa su più righe tra triple virgolette).
# Gli assert a livello di modulo vengono eseguiti ogni volta che il file viene
# caricato, anche quando pt2.py fa `from pt1 import ...`: se la logica si rompe,
# lo script si ferma con AssertionError invece di dare una risposta sbagliata.
EXAMPLE = """A is at 10606,13707
B is +17,-161 from A
C is -91,+60 from D
E is at 10379,13888
G is +0,-0 from H
SHOVEL is between F and C
F is at 9960,13817
D is between E and B"""
assert locate(parse(EXAMPLE))["SHOVEL"] == (10185, 13797)

# Questo blocco gira solo quando lo script viene eseguito direttamente
# (uv run python 2026/src/day7/pt1.py), non quando pt2.py lo importa.
if __name__ == "__main__":
    # locate restituisce il dizionario di tutte le posizioni trovate; prendo quella
    # della SHOVEL e la spacchetto in x e y.
    x, y = locate(parse(read_input(__file__)))["SHOVEL"]
    # f-string: stampa ad es. "14770,18422".
    print(f"{x},{y}")
