# Giorno 5 (2025): ingredienti freschi.
#
# L'input ha due sezioni separate da una riga vuota:
#   3-5        -> prima sezione: intervalli (inclusivi) di ID "freschi"
#   10-14         (3-5 significa 3, 4 e 5)
#   16-20
#   12-18
#
#   1          -> seconda sezione: ID degli ingredienti disponibili, uno per riga
#   5
#   8
#
# Parte 1: quanti ID della seconda sezione cadono in almeno un intervallo?
#   (nell'esempio 5 è in 3-5, 11 in 10-14, 17 in 16-20 e 12-18 -> 3)
# Parte 2: quanti ID diversi coprono in totale gli intervalli?
#   (3-5 -> 3 ID, 10-20 dopo la fusione -> 11 ID, totale 14)

# utils (in 2025/src/aoc_2025/utils.py) contiene le funzioni che leggono
# src/dayN/input.txt dato il numero del giorno; se l'ultimo argomento è True
# leggono invece input_example.txt.
from aoc_2025 import utils
# bisect_right: ricerca binaria in una lista ordinata (libreria standard).
# Restituisce la posizione in cui il valore andrebbe inserito per mantenere
# l'ordine, mettendolo DOPO eventuali valori uguali.
#   bisect_right([3, 10, 16], 11) -> 2   (11 starebbe tra 10 e 16)
#   bisect_right([3, 10, 16], 10) -> 2   (dopo il 10 già presente)
#   bisect_right([3, 10, 16], 1)  -> 0   (prima di tutti)
from bisect import bisect_right

# Trasforma la prima sezione (un'unica stringa "3-5\n10-14\n...") in una lista
# di tuple: [(3, 5), (10, 14), ...]. La "-> list[tuple[int,int]]" è solo
# un'annotazione di tipo: documenta cosa restituisce, Python non la controlla.
def map_ingredient_ids(lines) -> list[tuple[int,int]]:
    # List comprehension con due "for" annidati, letti da sinistra a destra:
    #   for line in lines.split("\n")             -> ogni riga, es. "10-14"
    #   for before, after in [line.split("-")]    -> trucco: la lista con un solo
    #       elemento ["10", "14"] fa un unico giro e serve solo a "spacchettare"
    #       la coppia nelle variabili before="10" e after="14"
    # Il risultato di ogni giro è (int(before), int(after)) -> (10, 14).
    return [(int(before), int(after)) for line in lines.split("\n") for before, after in [line.split("-")]]

# Trasforma la seconda sezione ("1\n5\n8...") in una lista di interi: [1, 5, 8, ...].
def map_fresh_ingredient(lines) -> list[int]:
    return [int(line) for line in lines.split("\n")]

def merge_ranges(ranges):
    """Unisce le gamme sovrapposte o adiacenti."""
    # Lista vuota: non c'è niente da unire.
    if not ranges:
        return []

    # Ordina per inizio gamma: sorted() ordina le tuple confrontando prima il
    # primo elemento, poi il secondo.
    #   [(3,5), (10,14), (16,20), (12,18)] -> [(3,5), (10,14), (12,18), (16,20)]
    ranges = sorted(ranges)
    # La prima gamma è il punto di partenza. La convertiamo in lista perché le
    # tuple non si possono modificare, mentre qui dovremo allungarne la fine.
    merged = [list(ranges[0])]

    # ranges[1:] è una "slice": tutte le gamme tranne la prima.
    # "for start, end in ..." spacchetta ogni tupla nei due valori.
    for start, end in ranges[1:]:
        # merged[-1] è l'ultima gamma unita finora (indice -1 = ultimo elemento).
        last_start, last_end = merged[-1]
        # Se le gamme si sovrappongono o sono adiacenti (es. 10-14 e 15-18:
        # 15 <= 14 + 1, quindi formano un'unica gamma 10-18 senza buchi)
        if start <= last_end + 1:
            # Allunga l'ultima gamma: la nuova fine è la maggiore delle due.
            #   [10, 14] + (12, 18) -> [10, 18]
            #   [10, 18] + (16, 20) -> [10, 20]
            # max serve perché una gamma potrebbe essere tutta contenuta
            # nell'altra: [10, 20] + (12, 15) deve restare [10, 20].
            merged[-1][1] = max(last_end, end)
        else:
            # C'è un buco tra le due gamme: si apre una nuova gamma separata.
            merged.append([start, end])

    # Riconverte le liste [s, e] in tuple (s, e): [(3, 5), (10, 20)].
    return [(s, e) for s, e in merged]


def count_fresh_ids(ranges, ids):
    """Conta quanti ID sono freschi."""
    # Dopo la fusione le gamme sono ordinate e non si sovrappongono,
    # quindi ogni ID può stare al massimo in una gamma.
    merged = merge_ranges(ranges)
    # Solo gli inizi delle gamme, in ordine: [(3, 5), (10, 20)] -> [3, 10].
    # "_" è il nome convenzionale per un valore che non ci interessa (la fine).
    starts = [s for s, _ in merged]
    count = 0

    for id_val in ids:
        # Trova la gamma che potrebbe contenere questo ID.
        # bisect_right dice quante gamme iniziano a un valore <= id_val:
        # l'unica candidata è l'ultima di queste, cioè quella in posizione idx - 1.
        #   id_val = 11: bisect_right([3, 10], 11) = 2 -> candidata merged[1] = (10, 20)
        #   id_val = 1:  bisect_right([3, 10], 1)  = 0 -> nessuna gamma inizia prima di 1
        # La ricerca binaria è molto più veloce che controllare tutte le gamme.
        idx = bisect_right(starts, id_val)
        if idx > 0:
            start, end = merged[idx - 1]
            # Confronto "concatenato": equivale a start <= id_val and id_val <= end.
            #   id_val = 8 con (3, 5): 3 <= 8 ma 8 > 5 -> non fresco
            if start <= id_val <= end:
                count += 1

    return count


def count_total_fresh_ids(ranges):
    """
    Conta il numero totale di ID freschi nei range uniti.
    """
    # Unendo prima le gamme, un ID coperto da più gamme viene contato una sola volta.
    merged = merge_ranges(ranges)
    total = 0

    for start, end in merged:
        # Esempio: (3, 5) contiene 3, 4, 5 -> 5 - 3 + 1 = 3 ID
        total += end - start + 1  # +1 perché i range sono inclusivi

    return total

def part_1(ingredient_ids:list[tuple[int,int]], fresh_ingredient:list[int]) -> None:
    # Parte 1: quanti ID disponibili sono freschi
    result = count_fresh_ids(ingredient_ids, fresh_ingredient)
    # f-string: il testo tra { } viene sostituito con il valore della variabile.
    print(f"Numero di ID freschi: {result}")


# Parte 2: quanti ID in totale sono considerati freschi dalle gamme
def part_2(ingredient_ids:list[tuple[int, int]]) -> None:
    result = count_total_fresh_ids(ingredient_ids)
    print(f"Numero di ID freschi: {result}")

# Questo blocco viene eseguito solo quando il file è lanciato direttamente
# (python solution.py), non quando viene importato da un altro modulo.
if __name__ == "__main__":
    # read_multisection_input legge src/day5/input.txt, lo divide in sezioni
    # dove ci sono righe vuote e applica a ogni sezione la funzione corrispondente
    # della lista: la prima sezione a map_ingredient_ids, la seconda a
    # map_fresh_ingredient. False = file vero (True leggerebbe input_example.txt).
    # Restituisce una lista di due elementi che viene spacchettata nelle due variabili.
    list_ingredient_ids, list_fresh_ingredient = utils.read_multisection_input(5, [map_ingredient_ids, map_fresh_ingredient], False)
    part_1(list_ingredient_ids, list_fresh_ingredient)
    part_2(list_ingredient_ids)
