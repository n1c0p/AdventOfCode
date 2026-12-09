# Giorno 3, parte 1: contare i quadrati allineati alla griglia con un albero su ogni vertice.
#
# L'input è una mappa: ogni riga è una stringa in cui "#" è un albero e "." è terreno.
#   #.#.#
#   .....
#   #.#.#      -> 5 quadrati (quattro piccoli di lato 2 e uno grande di lato 4)
#   .....
#   #.#.#

# read_input(__file__) legge input.txt dalla stessa cartella di questo script
# (con example=True legge input_example.txt). Sta in 2026/src/aoc_2026/reader.py.
from aoc_2026.reader import read_input


def count_squares(grid: str) -> int:
    # split() divide su a capo e spazi: funziona sia con il file vero (righe separate
    # da "\n") sia con gli esempi qui sotto (righe separate da spazi).
    #   "#.# ... #.#" -> ["#.#", "...", "#.#"]
    rows = grid.split()
    # Set comprehension con due "for" annidati, letti da sinistra a destra come due cicli:
    #   for r, row in enumerate(rows):      r = numero di riga (da 0), row = la stringa
    #       for c, ch in enumerate(row):    c = numero di colonna (da 0), ch = il carattere
    #           if ch == "#": aggiungo (r, c)
    # enumerate restituisce coppie (indice, elemento): enumerate("#.#") -> (0,"#"), (1,"."), (2,"#").
    # Esempio: ["#.#", "...", "#.#"] -> {(0, 0), (0, 2), (2, 0), (2, 2)}
    # Uso un set perché controllare "(r, c) in trees" è immediato, anche con migliaia di alberi.
    trees = {(r, c) for r, row in enumerate(rows) for c, ch in enumerate(row) if ch == "#"}
    total = 0
    for r, row in enumerate(rows):
        # Colonne degli alberi su questa riga, in ordine crescente: "#.#.#" -> [0, 2, 4]
        cols = [c for c, ch in enumerate(row) if ch == "#"]
        # ogni coppia di alberi sulla stessa riga è il lato superiore di un possibile quadrato
        # Per non contare la stessa coppia due volte, c2 è sempre a destra di c1:
        # cols[i + 1:] sono le colonne dopo la posizione i.
        #   cols = [0, 2, 4] -> coppie (0, 2), (0, 4), (2, 4)
        for i, c1 in enumerate(cols):
            for c2 in cols[i + 1:]:
                # Lunghezza del lato: il quadrato scende di d righe.
                d = c2 - c1
                # I due vertici inferiori sono d righe più in basso, nelle stesse colonne.
                # Esempio: (0, 0)-(0, 2) con d=2 -> servono alberi in (2, 0) e (2, 2).
                # Partendo sempre dal lato superiore, ogni quadrato viene contato una volta.
                if (r + d, c1) in trees and (r + d, c2) in trees:
                    total += 1
    return total


# Esempi del testo: chiave = mappa (righe separate da spazi), valore = quadrati attesi.
EXAMPLES = {
    "#...# ..... ..... ..... #...#": 1,
    ".#..# ..... ..... .#..# .....": 1,
    "..... ..... .##.. .##.. .....": 1,
    "#.### .##.# ##.## .#.#. .##.#": 1,
    "#..# .##. .##. #..#": 2,
    "#...# ..... ..#.# ..... #.#.#": 2,
    "#...#.. ....... ..#...# ....... #...#.. ....... ..#...#": 2,
    ".##.. .##.# ..... #.##. ..##.": 2,
    "#.#.# ..... #.#.# ..... #.#.#": 5,
    "##### ##### ##### ##### #####": 30,
}
# .items() restituisce le coppie (chiave, valore) del dizionario.
for grid, expected in EXAMPLES.items():
    # "assert condizione, messaggio": se la condizione è falsa lo script si ferma
    # con un AssertionError che mostra il messaggio, qui la tupla (mappa, risultato ottenuto),
    # così si vede subito quale esempio è sbagliato.
    assert count_squares(grid) == expected, (grid, count_squares(grid))

print(count_squares(read_input(__file__)))
