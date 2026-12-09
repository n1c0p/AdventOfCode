# Funzioni di supporto comuni a tutti i giorni dell'Advent of Code 2025.
#
# Il modulo offre:
#   - read_input(day, map_fn, example)      -> lista di righe, ognuna trasformata da map_fn
#   - read_input_str(day, map_fn, example)  -> lista di righe grezze (con "\n" finale)
#   - read_input_entire_str(day, example)   -> tutto il file come un'unica stringa
#   - read_multisection_input(day, map_fns, example)
#                                           -> il file diviso in sezioni separate da una riga vuota
#   - create_grid(inputs, map_fn, predicate)-> griglia come dizionario {Coordinate(x, y): valore}
#
# Come trova il file: questo modulo sta in 2025/src/aoc_2025/utils.py, quindi la
# cartella "due livelli sopra" è 2025/src/. Da lì il percorso è
#   src/day{day}/input.txt           (input vero)
#   src/day{day}/input_example.txt   (se example=True, l'esempio del testo)
# Esempio: read_input(4) legge 2025/src/day4/input.txt.
#
# Eseguendo direttamente questo file (uv run python 2025/src/aoc_2025/utils.py)
# vengono lanciati i doctest, cioè gli esempi scritti nelle docstring (vedi in fondo).

# Path (libreria standard pathlib) rappresenta un percorso di file e permette di
# comporlo con l'operatore /, indipendentemente dal sistema operativo.
from pathlib import Path
# sys serve per sys.exit, che termina il programma con un codice di errore.
import sys
# cycle ripete all'infinito gli elementi di una sequenza: cycle([f, g]) -> f, g, f, g, ...
from itertools import cycle
# namedtuple crea una tupla i cui elementi hanno anche un nome (p.x invece di p[0]).
from collections import namedtuple
# Tipi usati nelle annotazioni: List[T] è una lista di T, Callable[[str], T] è
# una funzione che riceve una stringa e restituisce un T.
from typing import List, Callable

# Coordinate è un nuovo tipo di tupla con due campi, x e y:
#   c = Coordinate(3, 5)  ->  c.x == 3, c.y == 5, ma anche c[0] == 3
# Essendo una tupla è immutabile e quindi può fare da chiave in un dizionario.
Coordinate = namedtuple("Coordinate", ["x", "y"])


# `def read_input[T](...)` usa i generici della PEP 695 (Python 3.12+):
# T è un "segnaposto" di tipo. Se map_fn restituisce int, T è int e la funzione
# restituisce List[int]; se map_fn è str, restituisce List[str].
# Le annotazioni servono a editor e type checker, Python non le controlla.
# map_fn ha come valore predefinito str (lascia la riga com'è) ed example False.
def read_input[T](
    day: int, map_fn: Callable[[str], T] = str, example: bool = False
) -> List[T]:
    # try/except: se il blocco try solleva FileNotFoundError (file mancante),
    # invece di bloccarsi con un traceback si esegue il blocco except.
    try:
        # f-string con espressione condizionale: con day=4 ed example=False
        # filename = "day4/input.txt".
        filename = f"day{day}/input_example.txt" if example else f"day{day}/input.txt"

        # Path(__file__)       -> percorso di questo file (__file__ è una variabile automatica)
        # .resolve()           -> lo rende assoluto: /.../2025/src/aoc_2025/utils.py
        # .parents[1]          -> la cartella due livelli sopra: parents[0] = .../aoc_2025,
        #                         parents[1] = .../2025/src
        # / filename           -> .../2025/src/day4/input.txt
        # `with open(...) as f:` apre il file e lo chiude automaticamente all'uscita
        # dal blocco, anche in caso di errore o di return.
        with open(Path(__file__).resolve().parents[1] / filename) as input_file:
            # Iterare su un file dà una riga alla volta, compreso il "\n" finale.
            # strip() toglie spazi e a capo all'inizio e alla fine della riga:
            #   "L68\n".strip() -> "L68"
            # Poi map_fn trasforma la riga pulita (es. int per avere numeri).
            return [map_fn(line.strip()) for line in input_file]
    # `as e` salva l'errore in e; print(e) mostra il messaggio con il percorso cercato.
    except FileNotFoundError as e:
        print(e)
        # Termina il programma con codice 1 (convenzione: diverso da 0 = errore).
        sys.exit(1)

# Come read_input, ma restituisce le righe grezze con readlines(): ogni riga
# conserva il "\n" finale e map_fn non viene usata.
def read_input_str[T](
    day: int, map_fn: Callable[[str], T] = str, example: bool = False
) -> List[T]:
    try:
        filename = f"day{day}/input_example.txt" if example else f"day{day}/input.txt"

        with open(Path(__file__).resolve().parents[1] / filename) as input_file:
            # readlines() -> ["riga1\n", "riga2\n", ...]
            return input_file.readlines()
    except FileNotFoundError as e:
        print(e)
        sys.exit(1)

# Restituisce l'intero contenuto del file come un'unica stringa (con i "\n").
def read_input_entire_str(
    day: int, example: bool = False
) -> str:
    try:
        filename = f"day{day}/input_example.txt" if example else f"day{day}/input.txt"

        with open(Path(__file__).resolve().parents[1] / filename) as input_file:
            # read() legge tutto il file: "riga1\nriga2\n..."
            return input_file.read()
    except FileNotFoundError as e:
        print(e)
        sys.exit(1)



def read_multisection_input[T](
    day: int, map_fns: List[Callable[[str], T]] = None, example: bool = False
) -> List[T]:
    """
    Read multisection puzzle input for file `src/day{day}/input.txt`
    and apply transformer function to each section.

    If `example` is set to True, read file `src/day{day}/input_example.txt`
    instead

    :param day Which day's puzzle input to read
    :param map_fns Map function per section (cycled)
    :param example Read example input?
    """

    try:
        filename = f"day{day}/input_example.txt" if example else f"day{day}/input.txt"
        with open(Path(__file__).resolve().parents[1] / filename) as input_file:
            # Le sezioni sono separate da una riga vuota, cioè da due "\n" di fila:
            #   "1\n2\n\n3\n4" -> ["1\n2", "3\n4"]
            sections = input_file.read().split("\n\n")
            # zip accoppia elemento per elemento due sequenze e si ferma alla più corta.
            # cycle(map_fns) ripete le funzioni all'infinito, quindi zip si ferma
            # quando finiscono le sezioni. Con map_fns = [f, g] e 3 sezioni:
            #   (sezione0, f), (sezione1, g), (sezione2, f)
            # e il risultato è [f(sezione0), g(sezione1), f(sezione2)].
            return [
                transformer(section)
                for section, transformer in zip(sections, cycle(map_fns))
            ]
    except FileNotFoundError as e:
        print(e)
        sys.exit(1)

# `lambda x: x` è una funzione anonima scritta su una riga: restituisce il suo
# argomento invariato. `lambda x: True` accetta qualunque valore.
# Sono i valori predefiniti: senza map_fn i valori restano uguali, senza
# predicate si tengono tutte le celle.
def create_grid(
    inputs: List[List[str]],
    map_fn: Callable[[str], any] = lambda x: x,
    predicate: Callable[[str], bool] = lambda x: True,
):
    """
    Turns a 2D list of lists into a dictionary with (x, y)
    coordinates as keys.

    :param map_fn Maps input value into a new value.
    :param predicate Filter function for which values to keep

    :returns Dictionary with coordinate tuples as keys and converted values as values

    >>> create_grid([['1','2'], ['4','5']])
    {Coordinate(x=0, y=0): '1', Coordinate(x=1, y=0): '2', Coordinate(x=0, y=1): '4', Coordinate(x=1, y=1): '5'}
    >>> create_grid([['10', '20'], ['30', '40']], map_fn=int)
    {Coordinate(x=0, y=0): 10, Coordinate(x=1, y=0): 20, Coordinate(x=0, y=1): 30, Coordinate(x=1, y=1): 40}
    >>> create_grid([['.', '20'], ['30', '.']], map_fn=int, predicate=lambda x: x != '.')
    {Coordinate(x=1, y=0): 20, Coordinate(x=0, y=1): 30}

    """
    grid = {}
    # enumerate restituisce coppie (indice, elemento):
    #   enumerate(["ab", "cd"]) -> (0, "ab"), (1, "cd")
    # L'indice della riga è y (verticale), quello della colonna è x (orizzontale).
    for y, row in enumerate(inputs):
        for x, cell in enumerate(row):
            # Tengo la cella solo se predicate la accetta (es. scarto i '.'),
            # e salvo il valore trasformato da map_fn con chiave Coordinate(x, y).
            if predicate(cell):
                grid[Coordinate(x, y)] = map_fn(cell)
    return grid


# Eseguendo direttamente questo file si lanciano i doctest: il modulo doctest
# cerca nelle docstring le righe che iniziano con ">>>", le esegue e confronta
# il risultato con la riga sotto. Se tutto coincide non stampa nulla.
# NORMALIZE_WHITESPACE ignora le differenze di spazi/a capo nel confronto.
if __name__ == "__main__":
    import doctest

    doctest.testmod(optionflags=doctest.NORMALIZE_WHITESPACE)
