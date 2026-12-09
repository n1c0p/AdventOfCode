# Giorno 3 (2025): l'atrio, le batterie per la scala mobile.
#
# Ogni riga dell'input è un "banco" di batterie: una stringa di cifre da 1 a 9,
# ognuna è il joltaggio di una batteria. Esempio:
#   987654321111111
#   811111111111119
#
# Parte 1: in ogni banco si accendono esattamente 2 batterie (senza riordinarle);
#          il banco produce il numero formato dalle due cifre (in 811111111111119
#          il massimo è 89). Si somma il massimo di ogni banco.
# Parte 2: come sopra, ma si accendono 12 batterie: il numero di 12 cifre più
#          grande ottenibile tenendo le cifre nell'ordine originale.

# utils contiene le funzioni di supporto che leggono src/dayN/input.txt dato il
# numero del giorno (con example=True leggono input_example.txt).
from aoc_2025 import utils

# Funzione applicata da utils.read_input a ogni riga: la lascia così com'è.
def map_fn(line):
    return line

# `line: list[int]` e `-> int` sono annotazioni di tipo (solo documentazione):
# la funzione riceve una lista di cifre e restituisce un intero.
def max_shock(line:list[int]) -> int:
    """
    Calcola il massimo 'shock' in una riga di cifre.
    Per ogni posizione i prende la cifra in posizione i come decina
    e la cifra massima alla sua destra come unità, formando first*10+second.
    Restituisce il massimo di questi valori.
    """
    best = 0
    # Scorro tutte le posizioni per la prima cifra (decina).
    # len(line) - 1 esclude l'ultima posizione: alla sua destra non c'è nessuna cifra.
    for i in range(len(line) - 1):
        first = int(line[i])
        # Trovo il valore massimo alla destra di i.
        # line[i + 1:] è lo slice da i+1 alla fine; max(... for c in ...) è
        # un'espressione generatrice che passa a max una cifra alla volta.
        # Esempio: line = [8,1,1,9], i = 0 -> line[1:] = [1,1,9] -> second = 9.
        second = max(int(c) for c in line[i + 1:])
        # Formo il numero di due cifre: 8 * 10 + 9 = 89.
        shock = first * 10 + second
        # Aggiorno il migliore se questo è più grande.
        if shock > best:
            best = shock
    return best

def best_subsequence_of_length(line:str, number_to_take:int) -> str:
    """
    Restituisce la sotto sequenza lessicograficamente massima
    di lunghezza number_to_take mantenendo l'ordine originale.
    Algoritmo greedy: per ogni posizione scelta prende la cifra massima
    possibile nella finestra rimanente che consente di completare la
    sotto sequenza della lunghezza richiesta.
    """
    # Quante cifre restano da scegliere.
    take = number_to_take
    line_length = len(line)
    # Le cifre scelte, nell'ordine (lista di caratteri).
    result = []

    # Prima posizione da cui posso scegliere la prossima cifra.
    start = 0
    while take > 0:
        # Finestra in cui è possibile scegliere la prossima cifra: devo lasciare
        # alla sua destra almeno take-1 cifre per completare la sequenza, quindi
        # l'ultima posizione utilizzabile è line_length - take.
        # Esempio: line = "811111111111119" (15 cifre), take = 12
        #   -> end = 3: la prima cifra si sceglie tra le posizioni 0..3 ("8111").
        end = line_length - take

        # Trovo la cifra più grande nella finestra line[start:end+1]
        # (+1 perché lo slice esclude l'estremo destro).
        # max funziona direttamente sui caratteri: '9' > '8' > ... > '1'.
        best_digit = max(line[start:end+1])
        # line.index(car, inizio, fine) restituisce la PRIMA posizione di car
        # tra inizio e fine (escluso). Prendere la più a sinistra lascia
        # più cifre disponibili per le scelte successive.
        pos = line.index(best_digit, start, end + 1)

        result.append(best_digit)
        take -= 1
        # La prossima cifra va cercata subito dopo quella appena scelta,
        # così l'ordine originale è rispettato.
        start = pos + 1

    # "".join(lista) incolla i caratteri: ['9', '8', '7'] -> "987".
    return "".join(result)

def part_1(data:list[str]) -> None:
    """
    Converte ogni token numerico in una lista di cifre (int) e somma
    i valori max_shock per ogni riga, stampando il totale.
    """
    # Comprehension con due `for` (si leggono come cicli annidati):
    #   for item in data:              # ogni riga, es. "8111"
    #       for num in item.split():   # split() senza argomenti divide sugli spazi;
    #                                  # la riga non ne ha, quindi -> ["8111"]
    #           list(map(int, num))    # map applica int a ogni carattere -> [8, 1, 1, 1]
    lista = [list(map(int, num)) for item in data for num in item.split()]
    # sum con un'espressione generatrice: somma max_shock di ogni riga.
    total_shock = sum(max_shock(line) for line in lista)
    print("Shock totali:", total_shock)

def part_2(data:list[str]) -> None:
    """
    Per ogni riga interpreta la linea come una stringa di cifre e prende
    la sotto sequenza massima di lunghezza 12, la converte in intero e somma.
    """
    # Per ogni riga: stringa di 12 cifre -> int(...) -> somma di tutti i valori.
    # Confrontare stringhe della stessa lunghezza fatte di cifre equivale a
    # confrontare i numeri, per questo la sequenza "lessicograficamente massima"
    # è anche il numero più grande.
    total_big_shock = sum(int(best_subsequence_of_length(line, 12)) for line in data)
    print("Big shock totali:", total_big_shock)

# Questo blocco gira solo quando lo script viene eseguito direttamente
# (uv run python 2025/src/day3/solution.py), non quando viene importato.
if __name__ == "__main__":
    # Legge src/day3/input.txt: lista di stringhe, una per banco.
    data_input = utils.read_input(3, map_fn, False)
    part_1(data_input)
    part_2(data_input)
