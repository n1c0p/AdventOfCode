# Giorno 3, parte 2: contare i quadrati con un albero su ogni vertice, anche ruotati.
#
# Stesso input della parte 1: una mappa con "#" = albero e "." = terreno.
#   ..#..
#   .....
#   #...#      -> 1 quadrato, ruotato di 45 gradi: vertici (0,2), (2,0), (2,4), (4,2)
#   .....
#   ..#..
# Le coordinate sono (riga, colonna), contate da 0; le righe crescono verso il basso.

# read_input(__file__) legge input.txt dalla stessa cartella di questo script
# (con example=True legge input_example.txt). Sta in 2026/src/aoc_2026/reader.py.
from aoc_2026.reader import read_input


def count_squares(grid: str) -> int:
    # split() divide su a capo e spazi (vedi parte 1): ["..#..", ".....", ...]
    rows = grid.split()
    # Stessa costruzione della parte 1, ma qui serve una lista ordinata.
    # sorted(...) su tuple ordina prima per riga, poi per colonna:
    #   [(0, 2), (2, 0), (2, 4), (4, 2)]
    trees = sorted((r, c) for r, row in enumerate(rows) for c, ch in enumerate(row) if ch == "#")
    # Lo stesso insieme come set, per controllare velocemente se in un punto c'è un albero.
    tree_set = set(trees)
    total = 0
    # Provo ogni coppia di alberi (p1, p2) come possibile lato del quadrato.
    # "(r1, c1)" spacchetta la tupla ricevuta da enumerate: i è l'indice, (r1, c1) l'albero.
    for i, (r1, c1) in enumerate(trees):
        # trees[i + 1:] = solo gli alberi dopo p1: ogni coppia viene considerata una volta.
        for r2, c2 in trees[i + 1:]:  # ordinati per riga: dr >= 0
            # Vettore del lato da p1 a p2. Esempio: p1=(0, 2), p2=(2, 4) -> dr=2, dc=2.
            dr, dc = r2 - r1, c2 - c1
            # dei 4 lati di un quadrato (v, ruotato 90°, 180°, 270°) solo uno ha dr >= 0 e dc > 0:
            # contando solo quello, ogni quadrato viene contato una volta sola
            # continue salta subito al prossimo giro del ciclo interno.
            if dc <= 0:
                continue
            # lato perpendicolare: v = (dr, dc) ruotato di 90° -> (dc, -dr)
            # Gli altri due vertici si ottengono spostando p1 e p2 di questo vettore.
            # Esempio: p1=(0, 2), p2=(2, 4), v=(2, 2) -> spostamento (2, -2)
            #   p1 + (2, -2) = (2, 0)   e   p2 + (2, -2) = (4, 2)   -> entrambi alberi: +1
            # Con un quadrato allineato, p1=(0, 0), p2=(0, 4), v=(0, 4) -> spostamento (4, 0):
            #   servono (4, 0) e (4, 4), come nella parte 1.
            if (r1 + dc, c1 - dr) in tree_set and (r2 + dc, c2 - dr) in tree_set:
                total += 1
    return total


# Esempi del testo: chiave = mappa (righe separate da spazi), valore = quadrati attesi.
EXAMPLES = {
    "#...# ..... ..... ..... #...#": 1,
    ".#... ....# ..... #.... ...#.": 1,
    "..#.. ..... #...# ..... ..#..": 1,
    "....#.. ....... #...... ....... ......# ....... ..#....": 1,
    "#..#..# ....... ....... #..#..# ....... ....... #..#..#": 6,
    "..#.... ....#.. .#....# ...#... #....#. ..#.... ....#..": 6,
    "#.### .##.# ##.## .#.#. .##.#": 5,
    "####### ####### ####### ####### ####### ####### #######": 196,
}
for grid, expected in EXAMPLES.items():
    # Se un esempio fallisce, l'AssertionError mostra (mappa, risultato ottenuto).
    assert count_squares(grid) == expected, (grid, count_squares(grid))

print(count_squares(read_input(__file__)))
