# Giorno 4, parte 2: tutto l'input è un unico codice a barre.
#
# Si tolgono tutti gli a capo e si incollano le righe in un'unica stringa lunghissima:
#   rro??
#   ?g        ->  "rro???g..."
# poi si cerca il numero minimo di istruzioni come nella parte 1.

# read_input(__file__) legge input.txt dalla stessa cartella di questo script
# (con example=True legge input_example.txt). Sta in 2026/src/aoc_2026/reader.py.
from aoc_2026.reader import read_input
# Quando si esegue "python 2026/src/day4/pt2.py", Python aggiunge la cartella dello script
# ai percorsi di ricerca dei moduli, quindi pt1.py (che sta accanto) si importa come "pt1".
# L'import esegue anche gli assert di pt1, ma non il suo blocco if __name__ == "__main__".
from pt1 import min_period  # stesso algoritmo della parte 1, su un'unica stringa

# Le tre virgolette """...""" creano una stringa; qui l'esempio del testo è scritto
# su una riga sola con gli spazi al posto degli a capo.
EXAMPLE = """rro?? ?g ?g??? ??r????? ??g? ?? yy?v?o ???v b?g?? ?y??v?or ????r?o ?? ????? ?r??v?r"""
# .split() divide su spazi e a capo: ["rro??", "?g", ...].
# "".join(lista) incolla i pezzi senza separatore: "rro???g?g???...".
assert min_period("".join(EXAMPLE.split())) == 16

# Qui non c'è if __name__ == "__main__": nessun altro file importa pt2,
# quindi il calcolo può stare direttamente al livello del modulo.
print(min_period("".join(read_input(__file__).split())))
