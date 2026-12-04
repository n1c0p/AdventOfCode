from collections import Counter
from math import prod

from aoc_2026.reader import read_input

# Legge tutto il file e lo divide su qualunque spazio/a capo: righe vuote finali ignorate
ids = [int(l) for l in read_input(__file__).split()]

# Counter(ids)         -> dizionario {ID: occorrenze}
# .most_common(3)      -> lista dei 3 elementi più frequenti come tuple (ID, conteggio)
# k for k, _ in ...    -> tengo solo gli ID, scarto il conteggio
# prod(...)            -> moltiplica tutti gli elementi
print(prod(k for k, _ in Counter(ids).most_common(3)))
