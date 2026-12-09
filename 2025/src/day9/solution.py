# Giorno 9 (2025): rettangoli tra piastrelle rosse.
#
# Parte 1: scegliendo due piastrelle rosse come angoli opposti, trovare il
#          rettangolo con l'area più grande.
# Parte 2: le piastrelle rosse, nell'ordine dell'input, sono i vertici di un
#          poligono chiuso (i lati sono di piastrelle verdi); il rettangolo deve
#          stare tutto dentro il poligono. Trovare di nuovo l'area massima.
#
# L'input ha una piastrella per riga, nel formato "x,y":
#   7,1
#   11,1
#   11,7
#   ...
# Con l'esempio: parte 1 -> 50, parte 2 -> 24.

# utils.read_input(9, map_fn, False) legge src/day9/input.txt e applica map_fn
# a ogni riga; con il terzo argomento True legge input_example.txt.
from aoc_2025 import utils
"""
Converte una stringa nel formato "x,y" in una tupla di interi (x, y)
"""
def map_fn(input_file) -> tuple[int, int]:
    # "7,1".split(',') -> ["7", "1"]; map(int, ...) converte ogni pezzo in intero.
    # L'assegnazione multipla "spacchetta" i due valori: x = 7, y = 1.
    x, y = map(int, input_file.split(','))
    return x, y

"""
Crea coppie consecutive di elementi dalla lista (ultimo elemento si collega al primo)
Utile per rappresentare i bordi di un poligono chiuso
"""
def pairs(tiles: list[tuple[int,int]], size:int) -> list[tuple[tuple[int, int], tuple[int, int]]]:
    # List comprehension: per ogni indice i costruisce la coppia (punto i, punto successivo).
    # (i+1) % size è il resto della divisione: per l'ultimo indice (size-1) vale 0,
    # così l'ultimo punto si collega al primo e il poligono si chiude.
    # Esempio con 3 punti A, B, C: [(A, B), (B, C), (C, A)].
    return [(tiles[i], tiles[(i+1) % size]) for i in range(size)]

"""
Calcola l'area massima del rettangolo tra due punti qualsiasi della lista
Aggiunge 1 alle dimensioni (probabilmente per inclusione dei bordi)
"""
def largest(tiles: list[tuple[int,int]]) -> int:
    best = 0
    # Provo tutte le coppie di punti senza ripetizioni:
    # enumerate restituisce (indice, elemento); tiles[:-1] esclude l'ultimo punto
    # (non ha nessuno dopo di sé con cui fare coppia).
    for n, xy1 in enumerate(tiles[:-1]):
        # tiles[n + 1:] contiene solo i punti successivi a xy1: così ogni coppia
        # viene considerata una volta sola (A-B, ma non anche B-A).
        for xy2 in tiles[n + 1:]:
            # Il +1 c'è perché contiamo piastrelle, non distanze: da x=2 a x=11
            # ci sono 11-2+1 = 10 piastrelle, bordi compresi.
            # Esempio: (2,5) e (11,1) -> larghezza 10, altezza 5 -> area 50.
            # abs() rende la differenza positiva qualunque sia l'ordine dei punti.
            best = max(best, (abs(xy1[0] - xy2[0]) + 1) * (abs(xy1[1] - xy2[1]) + 1))
    return best

"""
Verifica se un rettangolo definito da (x1,y1,x2,y2) interseca uno dei bordi/edge forniti
"""
def intersect(edges: list[tuple[int, int, int, int]], x1:int, y1:int, x2:int, y2:int) -> bool:
    # Ogni edge è un lato del poligono, salvato come (x_min, y_min, x_max, y_max).
    # Un lato è una linea orizzontale o verticale, quindi o x_min == x_max o y_min == y_max.
    for edge in edges:
        # Classico test di sovrapposizione tra due rettangoli, con < e > stretti:
        # è vero solo se il lato entra nella parte INTERNA del rettangolo.
        # Un lato che corre esattamente sul bordo del rettangolo (es. x_min == x_max == x1)
        # non conta, perché x1 < x1 è falso.
        # Se un lato del poligono attraversa l'interno del rettangolo, una parte
        # del rettangolo sta fuori dal poligono: il rettangolo non è valido.
        if x1 < edge[2] and x2 > edge[0] and y1 < edge[3] and y2 > edge[1]:
            return True
    return False

"""
Trova l'area massima di un rettangolo tra due punti che NON interseca nessun bordo
"""
def largest_inside(edges: list[tuple[int, int, int, int]], tiles: list[tuple[int,int]]) -> int:
    best = 0
    # Stesso doppio ciclo su tutte le coppie di punti della parte 1.
    for n, xy1 in enumerate(tiles[:-1]):
        for xy2 in tiles[n + 1:]:
            # Normalizzo il rettangolo: x1/y1 diventano le coordinate minori, x2/y2 le maggiori.
            # "A if condizione else B" è l'operatore ternario di Python.
            # Esempio: xy1 = (11,1), xy2 = (2,5) -> x1=2, x2=11, y1=1, y2=5.
            x1, x2 = (xy1[0], xy2[0]) if xy1[0] < xy2[0] else (xy2[0], xy1[0])
            y1, y2 = (xy1[1], xy2[1]) if xy1[1] < xy2[1] else (xy2[1], xy1[1])
            area = (x2 - x1 + 1) * (y2 - y1 + 1)
            # Controllo prima "area > best" (veloce) e solo se serve chiamo intersect
            # (lento: scorre tutti i lati). L'and si ferma al primo termine falso.
            # Nota: il test non verifica esplicitamente che il rettangolo sia dentro e non
            # fuori dal poligono; con gli input del puzzle i rettangoli grandi senza
            # intersezioni sono comunque interni.
            if area > best and not intersect(edges, x1, y1, x2, y2):
                best = area
    return best

"""
Parte 1: trova l'area massima tra due punti qualsiasi
"""
def part_1(tiles: list[tuple[int,int]]) -> None:
    result = largest(tiles)
    # print con due argomenti li separa con uno spazio: "Result part 1 50".
    # (La f davanti alla stringa qui non serve: non ci sono {} da sostituire.)
    print(f"Result part 1", result)

"""
Parte 2: crea i bordi del poligono, quindi trova l'area massima che non li interseca
"""
def part_2(tiles: list[tuple[int,int]]) -> None:
    size = len(tiles)
    # Per ogni lato del poligono (coppia di vertici consecutivi) costruisco la tupla
    # (x_min, y_min, x_max, y_max), così intersect può confrontarla con il rettangolo
    # senza preoccuparsi del verso del lato.
    # Esempio: lato da (11,7) a (9,7) -> (9, 7, 11, 7).
    edges: list[tuple[int, int, int, int]] = [((xy1[0] if xy1[0] < xy2[0] else xy2[0]),
                                               (xy1[1] if xy1[1] < xy2[1] else xy2[1]),
                                               (xy2[0] if xy1[0] < xy2[0] else xy1[0]),
                                               (xy2[1] if xy1[1] < xy2[1] else xy1[1]))
                                              for xy1, xy2 in pairs(tiles, size)]

    result = largest_inside(edges, tiles)
    print(f"Result part 2", result)

# Questo blocco gira solo quando lo script viene eseguito direttamente
# (uv run python 2025/src/day9/solution.py), non quando viene importato.
if __name__ == "__main__":
    # data è la lista di tuple: [(7, 1), (11, 1), (11, 7), ...]
    data = utils.read_input(9, map_fn, False)
    # Esegue entrambe le parti
    part_1(data)
    part_2(data)
