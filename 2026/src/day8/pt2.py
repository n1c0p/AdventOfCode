# Giorno 8, parte 2: la password parte 100 000 000 000 000 posizioni più avanti.
#
# L'input è lo stesso della parte 1:
#   Seed: abcde              -> il seme
#   Password start: 60       -> posizione della prima lettera (contata da 1)
#   Password length: 8       -> quante lettere leggere
# ma all'inizio va aggiunto 100000000000000. Una stringa così lunga non si può
# costruire in memoria: invece, per ogni lettera richiesta, si risale all'indietro
# alla posizione da cui è stata copiata, finché non si arriva dentro il seme.

# isqrt(n): radice quadrata intera (arrotondata per difetto), esatta anche su numeri
# enormi, a differenza di math.sqrt che usa i float e perde precisione.
from math import isqrt

# read_input(__file__) legge input.txt dalla stessa cartella di questo script.
# Sta in 2026/src/aoc_2026/reader.py.
from aoc_2026.reader import read_input
# Riuso della parte 1: l'import non stampa niente perché in pt1.py il print è dentro
# `if __name__ == "__main__"`. Gli assert di pt1 invece vengono eseguiti anche qui.
from pt1 import EXAMPLE, extend, parse  # stesso input e stesso algoritmo della parte 1

# I trattini bassi nei numeri servono solo a leggerli meglio: 100_000_000_000_000 == 100000000000000.
OFFSET = 100_000_000_000_000


def letter_at(seed: str, p: int) -> str:
    """Lettera in posizione p (contata da 0) della stringa estesa, senza costruirla.

    Il passo n aggiunge un blocco di n lettere che inizia in off(n) = L + n(n-1)/2,
    con L = len(seed). La lettera j del blocco (0 <= j < n) è la copia della lettera
    in posizione 2n - 2 - j: il blocco copia al contrario le posizioni n-1 .. 2n-2.
    Si risale quindi da p alla sua sorgente, molto più piccola (circa 2·sqrt(2p)),
    finché non si cade nel seme.
    """
    size = len(seed)
    # Con seed "abcde" (size=5) i blocchi aggiunti sono:
    #   passo 1: 1 lettera,  indici 5
    #   passo 2: 2 lettere,  indici 6..7
    #   passo 3: 3 lettere,  indici 8..10
    #   passo 4: 4 lettere,  indici 11..14   ...
    # Finché p cade fuori dal seme, è la copia di una lettera precedente.
    while p >= size:
        # q = distanza di p dalla fine del seme (posizione dentro la parte aggiunta).
        q = p - size
        # Il blocco n inizia a q = 1+2+...+(n-1) = n(n-1)/2. Cerco il blocco che contiene q,
        # cioè il più grande n con n(n-1)/2 <= q. Risolvendo n² - n - 2q = 0 con la
        # formula delle equazioni di secondo grado: n = (1 + sqrt(1 + 8q)) / 2.
        # isqrt e // tengono tutto in interi e arrotondano per difetto, come serve.
        # Esempio: p=9 -> q=4 -> isqrt(33)=5 -> n=(1+5)//2=3 (blocco del passo 3).
        n = (1 + isqrt(1 + 8 * q)) // 2  # il più grande n con n(n-1)/2 <= q
        # j = posizione di p dentro il suo blocco. Esempio: q=4, n=3 -> 4 - 3 = 1.
        j = q - n * (n - 1) // 2
        # Il passo n copia al contrario le posizioni n-1 .. 2n-2: la lettera j del blocco
        # viene da 2n-2-j. Esempio: n=3, j=1 -> p diventa 3 (la "d" di "abcde").
        p = 2 * n - 2 - j
    # Ora p è dentro il seme: la lettera è lì.
    return seed[p]


def password(seed: str, start: int, length: int) -> str:
    # range(start-1, start-1+length) elenca gli indici (da 0) delle lettere della password.
    # letter_at(...) for p in range(...) è un'espressione generatrice: produce una lettera
    # per volta, e "".join le incolla in un'unica stringa.
    return "".join(letter_at(seed, p) for p in range(start - 1, start - 1 + length))


# letter_at deve coincidere con la stringa costruita davvero dalla parte 1
# (anche questi assert girano a ogni caricamento del file).
built = extend("abcde", 5000)
# enumerate(built) dà le coppie (indice, lettera): (0, 'a'), (1, 'b'), ...
# all(...) è vero solo se il confronto è vero per tutte le 5000 posizioni.
assert all(letter_at("abcde", p) == c for p, c in enumerate(built))

# Spacchettamento di tupla: parse restituisce ("abcde", 60, 8).
seed, start, length = parse(EXAMPLE)
# Senza offset si ritrova la password della parte 1...
assert password(seed, start, length) == "dceacbed"
# ...con l'offset quella attesa dal testo della parte 2.
assert password(seed, start + OFFSET, length) == "edebcaac"

# Questo blocco gira solo quando lo script viene eseguito direttamente
# (uv run python 2026/src/day8/pt2.py).
if __name__ == "__main__":
    seed, start, length = parse(read_input(__file__))
    print(password(seed, start + OFFSET, length))
