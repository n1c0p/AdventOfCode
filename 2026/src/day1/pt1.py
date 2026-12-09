# Giorno 1, parte 1: trovare i tre ID più comuni nella lista e moltiplicarli.
#
# L'input è una lista di numeri interi, uno per riga (gli ID dei contenitori):
#   57
#   57
#   55
#   ...
# Nell'esempio i tre ID più frequenti sono 76, 57 e 43 -> 76 * 57 * 43 = 186276.

# Counter: dizionario speciale della libreria standard che conta quante volte
# compare ogni elemento. Serve per sapere quante volte compare ogni ID.
from collections import Counter
# prod: moltiplica tra loro tutti gli elementi di una sequenza (come sum, ma con *).
from math import prod

# read_input(__file__) legge input.txt dalla stessa cartella di questo script
# (con example=True legge input_example.txt). Sta in 2026/src/aoc_2026/reader.py.
from aoc_2026.reader import read_input

# Legge tutto il file e lo divide su qualunque spazio/a capo: righe vuote finali ignorate
#   "57\n57\n55\n" .split()  -> ["57", "57", "55"]
# List comprehension: [espressione for variabile in sequenza] crea una nuova lista
# applicando int(...) a ogni pezzo, quindi da stringhe a numeri -> [57, 57, 55].
ids = [int(l) for l in read_input(__file__).split()]

# Counter(ids)         -> dizionario {ID: occorrenze}
# .most_common(3)      -> lista dei 3 elementi più frequenti come tuple (ID, conteggio)
# k for k, _ in ...    -> tengo solo gli ID, scarto il conteggio
# prod(...)            -> moltiplica tutti gli elementi
#
# Esempio con l'input di esempio:
#   Counter(ids)              -> {57: 6, 43: 5, 76: 4, 78: 3, 45: 2, 55: 1}
#   .most_common(3)           -> [(57, 6), (43, 5), (76, 4)]
#   k for k, _ in ...         -> 57, 43, 76
#   prod(...)                 -> 57 * 43 * 76 = 186276
# "for k, _ in ..." spacchetta ogni tupla (ID, conteggio) in due variabili;
# il nome "_" si usa per convenzione per un valore che non serve.
# Senza parentesi quadre, "k for k, _ in ..." è un'espressione generatrice: produce
# i valori uno alla volta senza creare una lista; dentro prod(...) basta una sola
# coppia di parentesi.
print(prod(k for k, _ in Counter(ids).most_common(3)))
