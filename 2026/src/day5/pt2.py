# Giorno 5, parte 2: stessi pulsanti, ma con un numero qualsiasi di pressioni.
#
# Lo schermo mostra al massimo quattro cifre: un pulsante che porterebbe il valore
# oltre 9999 non fa nulla. Si stampa la somma di tutti i valori ottenibili partendo da 0.
# Input come nella parte 1, per esempio:
#   [9] [*9] [/2] [1->9] [oct] [bksp]

# read_input(__file__) legge input.txt dalla stessa cartella di questo script
# (con example=True legge input_example.txt). Sta in 2026/src/aoc_2026/reader.py.
from aoc_2026.reader import read_input
# Quando si esegue "python 2026/src/day5/pt2.py", Python aggiunge la cartella dello script
# ai percorsi di ricerca dei moduli, quindi pt1.py (che sta accanto) si importa come "pt1".
# L'import esegue anche gli assert di pt1, ma non il suo blocco if __name__ == "__main__".
from pt1 import EXAMPLE, parse, press  # stessi pulsanti della parte 1

LIMIT = 9999  # lo schermo mostra al massimo quattro cifre


def reachable_all(buttons: list[str]) -> set[int]:
    """Tutti i valori ottenibili da 0 con un numero qualsiasi di pressioni.

    I valori possibili sono al massimo 10000 (0..9999), quindi una BFS
    fino a punto fisso termina sempre.
    """
    # seen: valori già trovati; frontier: valori nuovi trovati all'ultimo giro.
    seen = frontier = {0}
    # Un insieme vuoto vale False: il ciclo continua finché l'ultimo giro ha trovato
    # almeno un valore nuovo, e si ferma quando non c'è più niente da scoprire.
    while frontier:
        # un pulsante che supererebbe le quattro cifre non fa nulla: il valore resta lo stesso
        # (già visto), quindi basta scartare i risultati oltre il limite
        #
        # (n := press(b, v)) è l'operatore "walrus" (tricheco): calcola press(b, v),
        # lo assegna a n e restituisce lo stesso valore. Così il risultato si usa sia nel
        # filtro "<= LIMIT" sia come elemento dell'insieme, senza chiamare press due volte.
        # "- seen" è la differenza fra insiemi: tolgo i valori già visti, così nella
        # frontiera restano solo quelli davvero nuovi (es. {8, 9, 81} - {0, 9} = {8, 81}).
        frontier = {n for v in frontier for b in buttons if (n := press(b, v)) <= LIMIT} - seen
        # "|" è l'unione: aggiungo i nuovi valori a quelli già visti.
        seen = seen | frontier
    return seen


# Controllo sull'esempio del testo: viene eseguito anche a ogni avvio dello script.
assert sum(reachable_all(parse(EXAMPLE))) == 35332647

# Questo blocco gira solo quando lo script viene eseguito direttamente.
if __name__ == "__main__":
    print(sum(reachable_all(parse(read_input(__file__)))))
