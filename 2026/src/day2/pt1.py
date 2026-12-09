# Giorno 2, parte 1: quanta strada percorre il robot seguendo il suo programma.
#
# I punti di passaggio ripetono all'infinito i sei colori "roygbvroygbv...".
# Il robot parte da un punto rosso (r) e ogni istruzione lo manda al prossimo
# punto del colore indicato (mai a quello su cui si trova già).
# L'input è una sola riga con il programma, una lettera per istruzione:
#   obbvb     -> distanze 1 + 3 + 6 + 1 + 5 = 16

# read_input(__file__) legge input.txt dalla stessa cartella di questo script
# (con example=True legge input_example.txt). Sta in 2026/src/aoc_2026/reader.py.
from aoc_2026.reader import read_input

# I sei colori nell'ordine del ciclo: la posizione di una lettera nella stringa
# (contata da 0) è il "numero" del colore: r=0, o=1, y=2, g=3, b=4, v=5.
COLORS = "roygbv"


def distance(program: str) -> int:
    # Assegnazione multipla: equivale a pos = 0 e total = 0.
    pos, total = 0, 0  # pos = indice del colore corrente nel ciclo (parte da r)
    # Iterare su una stringa restituisce un carattere alla volta: "obb" -> "o", "b", "b".
    for c in program:
        # .index(c) restituisce la posizione di c nella stringa: COLORS.index("b") -> 4.
        target = COLORS.index(c)
        # passi in avanti fino al prossimo target; 0 diventa 6 (stesso colore = giro completo)
        # In Python % con un numero negativo dà sempre un risultato tra 0 e 5,
        # quindi "torna indietro" nel ciclo in modo corretto. Esempi:
        #   da r (0) a o (1): (1 - 0 - 1) % 6 + 1 = 0 + 1 = 1
        #   da o (1) a b (4): (4 - 1 - 1) % 6 + 1 = 2 + 1 = 3
        #   da b (4) a b (4): (4 - 4 - 1) % 6 + 1 = (-1) % 6 + 1 = 5 + 1 = 6
        #   da v (5) a b (4): (4 - 5 - 1) % 6 + 1 = (-2) % 6 + 1 = 4 + 1 = 5
        # Il "-1 ... +1" serve a ottenere un passo da 1 a 6 invece che da 0 a 5:
        # senza, andare sullo stesso colore darebbe 0 invece del giro completo.
        step = (target - pos - 1) % 6 + 1
        total += step
        # Ora il robot si trova sul colore appena raggiunto.
        pos = target
    return total


# Controlli sugli esempi del testo: se la logica si rompe, assert ferma subito lo
# script con un AssertionError invece di stampare una risposta sbagliata.
assert distance("obbvb") == 16
assert distance("roygbv") == 11
assert distance("vbgyor") == 30
assert distance("vvvvvv") == 35

# .strip() toglie l'a capo finale del file: altrimenti "\n" finirebbe nel programma
# e COLORS.index("\n") darebbe un ValueError.
print(distance(read_input(__file__).strip()))
