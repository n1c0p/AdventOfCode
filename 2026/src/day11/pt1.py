# Giorno 11, parte 1: eseguire il programma del software logistico partendo
# dall'accumulatore a 2026 e leggere il valore finale.
#
# Ogni riga dell'input è un'istruzione, con una condizione facoltativa in fondo:
#   acc = acc + 48 if acc < 460     -> se acc < 460, acc diventa acc + 48
#   acc = 1538 - acc                -> sempre: acc diventa 1538 - acc
#   acc = 2109 - acc if acc > 1055  -> se acc > 1055, acc diventa 2109 - acc
# Le istruzioni si eseguono una dopo l'altra, dall'alto verso il basso, una volta sola.

# re: modulo della libreria standard per le espressioni regolari,
# usato per scomporre ogni riga nei suoi pezzi.
import re

# read_input(__file__) legge input.txt dalla stessa cartella di questo script
# (con example=True legge input_example.txt). Sta in 2026/src/aoc_2026/reader.py.
from aoc_2026.reader import read_input

# Un'istruzione già scomposta: (tipo, X, condizione).
#   tipo        "add" per acc = acc + X, "sub" per acc = X - acc
#   X           il numero dell'istruzione
#   condizione  None se non c'è, altrimenti (operatore, Y), es. ("<", 460)
Instruction = tuple[str, int, tuple[str, int] | None]

# Espressione regolare per una riga. Le parti tra parentesi tonde sono gruppi:
#   acc = (?:acc \+ (-?\d+)|(-?\d+) - acc)
#       due alternative separate da |: "acc + X" (gruppo 1) oppure "X - acc" (gruppo 2).
#       (?:...) raggruppa senza creare un gruppo numerato; \+ è il "+" letterale
#       (senza \ significherebbe "una o più volte").
#   (?: if acc ([<>]) (-?\d+))?
#       la condizione facoltativa (il ? finale): operatore in gruppo 3, Y in gruppo 4.
#   -?\d+  un intero con segno meno facoltativo, es. "48", "-3", "-116689000915230".
LINE = re.compile(r"acc = (?:acc \+ (-?\d+)|(-?\d+) - acc)(?: if acc ([<>]) (-?\d+))?")


def parse(text: str) -> list[Instruction]:
    program = []
    # splitlines() divide il testo in righe, senza il "\n" finale.
    for line in text.splitlines():
        m = LINE.fullmatch(line)  # fullmatch: tutta la riga deve rispettare il modello
        if m is None:
            raise ValueError(f"riga non riconosciuta: {line!r}")
        # m.groups() restituisce i 4 gruppi; quelli che non hanno partecipato valgono None.
        #   "acc = acc + 48 if acc < 460" -> ("48", None, "<", "460")
        #   "acc = 1538 - acc"            -> (None, "1538", None, None)
        add, sub, op, y = m.groups()
        # Espressione condizionale: valore_se_vero if condizione else valore_se_falso.
        kind, x = ("add", int(add)) if add is not None else ("sub", int(sub))
        condition = (op, int(y)) if op is not None else None
        program.append((kind, x, condition))
    return program


def run(program: list[Instruction], acc: int) -> int:
    """Esegue il programma partendo dal valore `acc` e restituisce il valore finale."""
    for kind, x, condition in program:
        if condition is not None:
            op, y = condition
            # Se la condizione è falsa l'istruzione non fa nulla: si passa alla prossima.
            # Es. acc = 100 con "if acc < 100": 100 < 100 è falso -> istruzione saltata.
            if op == "<" and not acc < y:
                continue
            if op == ">" and not acc > y:
                continue
        # Esempi: acc = 11, "acc = acc + -3" -> 8; poi "acc = 93 - acc" -> 85.
        acc = acc + x if kind == "add" else x - acc
    return acc


# Controlli sugli esempi del testo. Vengono eseguiti ogni volta che il file viene
# caricato, anche quando pt2.py lo importa: se la logica si rompe, assert ferma
# subito lo script invece di dare una risposta sbagliata.
assert run(parse("acc = acc + -3\nacc = 93 - acc"), 11) == 85
assert run(parse("acc = acc + 10 if acc < 100"), 90) == 100
assert run(parse("acc = acc + 10 if acc < 100"), 100) == 100
EXAMPLE = read_input(__file__, example=True)
assert run(parse(EXAMPLE), 2026) == 3545

# Questo blocco gira solo quando lo script viene eseguito direttamente
# (uv run python 2026/src/day11/pt1.py), non quando pt2.py fa `from pt1 import ...`.
if __name__ == "__main__":
    print(run(parse(read_input(__file__)), 2026))
