# Giorno 8, parte 1: estendere il seme e leggere la password.
#
# L'input ha tre righe:
#   Seed: abcde              -> il seme, la stringa di partenza
#   Password start: 60       -> posizione della prima lettera della password (contata da 1)
#   Password length: 8       -> quante lettere leggere

# re: modulo della libreria standard per le espressioni regolari,
# usato per estrarre i valori dalle tre righe dell'input.
import re

# read_input(__file__) legge input.txt dalla stessa cartella di questo script
# (con example=True legge input_example.txt). Sta in 2026/src/aoc_2026/reader.py.
from aoc_2026.reader import read_input


def parse(text: str) -> tuple[str, int, int]:
    """Restituisce (seme, inizio della password contato da 1, lunghezza della password)."""
    # re.search cerca il modello nel testo e restituisce un oggetto "match".
    # Le parentesi tonde nel modello formano un gruppo: [1] estrae il testo del primo gruppo.
    #   \w+  -> una o più lettere/cifre (il seme)
    #   \d+  -> una o più cifre (i numeri)
    seed = re.search(r"Seed: (\w+)", text)[1]
    # Il gruppo è una stringa ("60"): int(...) la converte in numero.
    start = int(re.search(r"Password start: (\d+)", text)[1])
    length = int(re.search(r"Password length: (\d+)", text)[1])
    # Restituire più valori separati da virgola crea una tupla: ("abcde", 60, 8).
    return seed, start, length


def extend(seed: str, size: int) -> str:
    """Applica i passi dell'algoritmo finché la stringa non ha almeno `size` lettere."""
    # Le stringhe Python non si possono modificare: ogni concatenazione ne creerebbe
    # una nuova. Una lista di caratteri invece si allunga in fondo in modo efficiente.
    s = list(seed)  # "abcde" -> ['a', 'b', 'c', 'd', 'e']
    n = 1  # numero del passo corrente; il primo passo è il passo 1
    while len(s) < size:
        # Passo n: prendo le n lettere a partire dalla n-esima.
        # Il testo conta da 1, Python da 0, quindi la n-esima lettera ha indice n-1
        # e le n lettere vanno dall'indice n-1 all'indice 2n-2 compreso.
        # Lo slice s[a:b] esclude b, per questo il limite è 2n-1.
        #
        # Esempio con s = "abcdeacb" al passo 3:
        #   s[2:5]          -> ['c', 'd', 'e']   (3 lettere dalla 3ª)
        #   reversed(...)   -> 'e', 'd', 'c'     (al contrario)
        #   s.extend(...)   -> "abcdeacb" + "edc" = "abcdeacbedc"
        s.extend(reversed(s[n - 1 : 2 * n - 1]))
        n += 1
    # "".join(lista) incolla i caratteri della lista in un'unica stringa.
    return "".join(s)


def password(seed: str, start: int, length: int) -> str:
    # La password va dalla posizione `start` (contata da 1) per `length` lettere.
    # In indici Python (da 0) l'intervallo è [start-1, start-1+length).
    end = start - 1 + length  # indice subito dopo l'ultima lettera; è anche la lunghezza minima necessaria
    # Costruisco la stringa solo fino a dove serve, poi ritaglio la password.
    # Esempio: start=60, length=8 -> end=67 -> lettere con indici 59..66.
    return extend(seed, end)[start - 1 : end]


# Controlli sull'esempio del testo: vengono eseguiti ogni volta che il file viene
# caricato, anche quando pt2.py lo importa. Se la logica si rompe, assert ferma
# subito lo script con un AssertionError invece di dare una risposta sbagliata.
EXAMPLE = "Seed: abcde\nPassword start: 60\nPassword length: 8"
# Dopo 11 passi il seme "abcde" diventa la stringa di 71 lettere mostrata nel puzzle.
assert extend("abcde", 71) == "abcdeacbedccaedebcaecdebcaaccdebcdeaccdebbedeaccdeacbedeaccdceacbedeacc"
assert password(*parse(EXAMPLE)) == "dceacbed"

# Questo blocco gira solo quando lo script viene eseguito direttamente
# (uv run python 2026/src/day8/pt1.py), non quando pt2.py fa `from pt1 import ...`.
if __name__ == "__main__":
    # L'asterisco "spacchetta" la tupla restituita da parse e passa i suoi elementi
    # a password come argomenti separati:
    #   parse(...)           -> ("abcde", 60, 8)        una sola tupla
    #   password(parse(...)) =  password(("abcde", 60, 8))   TypeError: mancano start e length
    #   password(*parse(...)) = password("abcde", 60, 8)     ok
    # Equivale a:
    #   seed, start, length = parse(...)
    #   password(seed, start, length)
    # (Il doppio asterisco ** fa lo stesso con un dizionario, passando gli argomenti per nome.)
    print(password(*parse(read_input(__file__))))
