# Giorno 1, parte 2: trovare i tre ID meno comuni nella lista e moltiplicarli.
#
# L'input è lo stesso della parte 1: un numero intero (ID) per riga, per esempio
#   57
#   57
#   55
#   ...
# Nell'esempio i tre ID meno frequenti sono 45, 78 e 55 -> 45 * 78 * 55 = 193050.

# Counter: conta quante volte compare ogni ID.
from collections import Counter
# prod: moltiplica tra loro tutti gli elementi di una sequenza.
from math import prod

# read_input(__file__) legge input.txt dalla stessa cartella di questo script
# (con example=True legge input_example.txt). Sta in 2026/src/aoc_2026/reader.py.
from aoc_2026.reader import read_input

# Come nella parte 1: divido il testo su spazi/a capo e converto ogni pezzo in intero.
#   "57\n57\n55\n" -> ["57", "57", "55"] -> [57, 57, 55]
ids = [int(x) for x in read_input(__file__).split()]

# most_common() senza argomento restituisce TUTTE le coppie (ID, conteggio),
# ordinate dal conteggio più alto al più basso.
# Esempio: [(57, 6), (43, 5), (76, 4), (78, 3), (45, 2), (55, 1)]
ranked = Counter(ids).most_common()    # tutti gli ID, dal più al meno frequente

# Parte 2: gli ultimi 3
# Gli indici negativi contano dalla fine: ranked[-1] è l'ultimo elemento.
# Lo slice ranked[-3:] prende dal terzultimo fino alla fine:
#   -> [(78, 3), (45, 2), (55, 1)]
least = ranked[-3:]
# Tengo solo gli ID (scarto il conteggio con "_") e li moltiplico: 78 * 45 * 55 = 193050.
print(prod(k for k, _ in least))

# Controllo pareggi al confine
# Se il quartultimo ID (ranked[-4]) compare tante volte quanto il primo dei tre
# scelti (least[0]), la scelta dei "tre meno comuni" non è unica e il risultato
# dipenderebbe dall'ordine in cui Counter ha messo gli ID a pari merito.
#   ranked[-4][1] -> il conteggio (indice 1 della tupla) del quartultimo
#   least[0][1]   -> il conteggio del primo dei tre meno comuni
# len(ranked) > 3 evita un IndexError se ci sono solo 3 ID diversi (ranked[-4] non esisterebbe);
# "and" valuta la seconda condizione solo se la prima è vera.
if len(ranked) > 3 and ranked[-4][1] == least[0][1]:
    print("ATTENZIONE: pareggio al confine, risultato ambiguo")
