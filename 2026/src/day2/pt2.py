# Giorno 2, parte 2: riordinare il programma in modo che ogni passo sia il più lungo possibile.
#
# Stesso input della parte 1: una riga con il programma, una lettera per istruzione
# tra i sei colori "roygbv" (il robot parte da r). Ora a ogni passo si sceglie,
# tra le istruzioni non ancora usate, quella che fa spostare il robot più lontano.
#   rybryb -> riordinato in rrbbyy -> 6 + 6 + 4 + 6 + 4 + 6 = 32

# Counter: dizionario che conta quante istruzioni di ogni colore restano da usare.
from collections import Counter

# read_input(__file__) legge input.txt dalla stessa cartella di questo script
# (con example=True legge input_example.txt). Sta in 2026/src/aoc_2026/reader.py.
from aoc_2026.reader import read_input

# I sei colori in ordine di ciclo: r=0, o=1, y=2, g=3, b=4, v=5.
COLORS = "roygbv"


def greedy_distance(program: str) -> int:
    # COLORS.index(c) for c in program è un'espressione generatrice che trasforma
    # ogni lettera nel numero del suo colore; Counter le conta.
    # Esempio: "rybryb" -> 0, 2, 4, 0, 2, 4 -> Counter({0: 2, 2: 2, 4: 2})
    left = Counter(COLORS.index(c) for c in program)  # colore -> istruzioni rimaste
    pos, total = 0, 0
    # Faccio tanti passi quante sono le istruzioni. La lettera in sé non serve
    # (scelgo io quale istruzione usare), quindi la variabile si chiama "_".
    for _ in program:
        # step(target) = (target - pos - 1) % 6 + 1: scelgo il colore rimasto con il passo massimo
        # (t for t in left if left[t]) -> solo i colori con almeno un'istruzione rimasta
        #                                 (un conteggio 0 vale come falso).
        # max(..., key=...) confronta gli elementi usando il valore restituito da key
        # invece dell'elemento stesso, e restituisce l'elemento (il colore), non il valore.
        # lambda t: ... è una piccola funzione anonima: equivale a
        #   def chiave(t): return (t - pos - 1) % 6
        # Il "+1" qui si può omettere: non cambia quale passo è il più lungo.
        # Esempio: pos=0 (r), rimasti r, y, b -> chiavi r:5, y:1, b:3 -> sceglie r.
        # Due colori diversi danno sempre passi diversi, quindi non ci sono pareggi.
        target = max((t for t in left if left[t]), key=lambda t: (t - pos - 1) % 6)
        # Stessa formula della parte 1 per la lunghezza del passo (da 1 a 6).
        total += (target - pos - 1) % 6 + 1
        # Ho usato un'istruzione di quel colore: una in meno da scegliere.
        left[target] -= 1
        pos = target
    return total


# Controlli sugli esempi del testo: se la logica si rompe, assert ferma subito lo
# script con un AssertionError.
assert greedy_distance("rybryb") == 32
assert greedy_distance("vrvbvg") == 33
assert greedy_distance("groovyyoyo") == 55
assert greedy_distance("roygbvroygbvroygbv") == 103

# .strip() toglie l'a capo finale, che non è un colore valido.
print(greedy_distance(read_input(__file__).strip()))
