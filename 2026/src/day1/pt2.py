from collections import Counter
from math import prod

from aoc_2026.reader import read_input

ids = [int(x) for x in read_input(__file__).split()]

ranked = Counter(ids).most_common()    # tutti gli ID, dal più al meno frequente

# Parte 2: gli ultimi 3
least = ranked[-3:]
print(prod(k for k, _ in least))

# Controllo pareggi al confine
if len(ranked) > 3 and ranked[-4][1] == least[0][1]:
    print("ATTENZIONE: pareggio al confine, risultato ambiguo")
