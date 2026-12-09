# Giorno 2 (2025): il negozio di souvenir, gli ID prodotto non validi.
#
# L'input è un'unica lunga riga di intervalli di ID separati da virgole;
# ogni intervallo è "primo-ultimo" (estremi inclusi). Esempio:
#   11-22,95-115,998-1012
#   -> gli intervalli 11..22, 95..115 e 998..1012
#
# Parte 1: un ID non è valido se è una sequenza di cifre ripetuta esattamente
#          due volte (55, 6464, 123123). Si sommano gli ID non validi negli intervalli.
# Parte 2: un ID non è valido se è una sequenza ripetuta ALMENO due volte
#          (anche 111, 121212, 123123123). Si sommano di nuovo.
#
# Nota: le stringhe tra tripli apici fuori dalle funzioni qui sotto
# sono usate come commenti: Python le valuta e le scarta senza fare nulla.

# utils contiene le funzioni di supporto che leggono src/dayN/input.txt dato il
# numero del giorno (con example=True leggono input_example.txt).
from aoc_2025 import utils

"""
1. Converto l’intero in stringa.
2. Verifico che abbia lunghezza pari (un numero formato da due copie identiche deve avere lunghezza 2×k).
3. Divido il numero in due metà.
4. Controllo se prima metà == seconda metà.

Controlla se un intero `n` è formato da due metà identiche.
Nota: questa funzione verifica solo la condizione "abbastanza semplice"
di due metà identiche (es.: 1212 -> True), non tutte le ripetizioni
(es.: 111 è una ripetizione di '1' tre volte ma qui non verrebbe catturata).
"""


# `n: int` e `-> bool` sono annotazioni di tipo: documentano che la funzione
# riceve un intero e restituisce True/False. Python non le controlla a runtime.
def is_invalid_id(n: int) -> bool:
    # Lavoro sulla stringa per poter confrontare le cifre: 6464 -> "6464".
    s = str(n)
    # La lunghezza deve essere pari per poter dividere in due parti uguali
    # (% 2 è il resto della divisione per 2: 0 se pari, 1 se dispari).
    if len(s) % 2 != 0:
        return False
    # // è la divisione intera: "6464" ha lunghezza 4 -> mid = 2.
    mid = len(s) // 2
    # Restituisce True se la prima metà è uguale alla seconda.
    # Slice: s[:mid] dall'inizio fino a mid escluso, s[mid:] da mid alla fine.
    #   "6464"[:2] -> "64",  "6464"[2:] -> "64"  -> uguali -> True
    #   "1012"[:2] -> "10",  "1012"[2:] -> "12"  -> diversi -> False
    return s[:mid] == s[mid:]


"""
Genera tutti gli interi che sono ottenuti ripetendo una sequenza
di cifre almeno 2 volte (es.: 11, 1212, 123123).
max_digits: lunghezza massima totale dell'ID da considerare.
"""


# `max_digits: int = 12` è un parametro con valore predefinito: se non viene
# passato vale 12. `-> set[int]` indica che restituisce un insieme di interi.
def generate_repeated_ids(max_digits: int = 12) -> set[int]:
    """
    Genera tutti gli ID composti da una sequenza ripetuta >=2 volte.
    Esempi validi: 11, 111, 1212, 999, 123123123, ecc.
    """
    # Uso un set (insieme) e non una lista perché lo stesso numero può essere
    # generato in più modi (1111 = "1" x 4 oppure "11" x 2): il set tiene
    # automaticamente una sola copia di ogni valore.
    invalid = set()

    # Scorro tutte le lunghezze totali possibili da 2 fino a max_digits.
    # range(a, b) esclude b, per questo serve max_digits + 1.
    for total_len in range(2, max_digits + 1):
        # seq_len è la lunghezza della sequenza ripetuta:
        # deve essere un divisore della lunghezza totale e permettere >=2 ripetizioni,
        # quindi al massimo metà della lunghezza totale.
        # Esempio total_len=6: seq_len prova 1, 2, 3 (tutti divisori di 6).
        for seq_len in range(1, total_len // 2 + 1):
            # Se seq_len non divide total_len (es. 4 con 6) salto al prossimo:
            # `continue` passa subito all'iterazione successiva del ciclo.
            if total_len % seq_len != 0:
                continue

            # Quante volte va ripetuta la sequenza: 6 // 2 = 3 ripetizioni.
            repeats = total_len // seq_len
            if repeats < 2:
                continue

            # Evito sequenze con zeri iniziali: la prima cifra deve essere diversa da zero.
            # Con seq_len=3: start = 10**2 = 100, end = 10**3 = 1000,
            # quindi le sequenze vanno da 100 a 999 (** è l'elevamento a potenza).
            start = 10 ** (seq_len - 1)  # senza zeri iniziali
            end = 10 ** seq_len

            # Per ogni possibile sequenza di lunghezza seq_len genero il valore ripetuto.
            for seq in range(start, end):
                s = str(seq)
                # Moltiplicare una stringa per un intero la ripete:
                #   "12" * 3 -> "121212" -> int(...) -> 121212
                val = int(s * repeats)
                invalid.add(val)

    return invalid


"""
PARTE 1:
ids_input: lista con la prima riga dell'input (es.: "100-200,300-400")
Per ogni intervallo genera gli ID e somma quelli che soddisfano is_invalid_id.
"""


# `-> None` indica che la funzione non restituisce nulla (stampa soltanto).
def part_1(ids_input) -> None:
    # ids_input[0] è l'unica riga dell'input. List comprehension:
    #   "11-22,95-115".split(",")    -> ["11-22", "95-115"]
    #   ogni pezzo .split('-')       -> ["11", "22"]
    # risultato: [["11", "22"], ["95", "115"]] (ancora stringhe).
    ids = [item.split('-') for item in ids_input[0].split(",")]
    # Lista di ID considerati "invalidi" secondo is_invalid_id.
    # È una comprehension con due `for`, che si leggono da sinistra a destra
    # come due cicli annidati:
    #   for item in ids:                                     # ogni intervallo ["11", "22"]
    #       for id in range(int(item[0]), int(item[1]) + 1): # ogni ID da 11 a 22 compreso
    #           if is_invalid_id(id):                        # tengo solo quelli non validi
    # Per 11-22 restituisce [11, 22].
    # Attenzione: `id` è anche il nome di una funzione predefinita di Python;
    # qui viene "oscurata" localmente, funziona ma è meglio evitarlo.
    invalid_ids = [id for item in ids for id in range(int(item[0]), int(item[1]) + 1) if is_invalid_id(id)]
    somma_totale = sum(invalid_ids)
    print("Somma id invalidi part_1:", somma_totale)


"""
PARTE 2:
Calcola la somma degli ID invalidi usando l'insieme generato da generate_repeated_ids.
Questo approccio è più efficiente quando gli intervalli sono ampi perché si filtra
solo l'insieme già noto di numeri ripetuti.
"""


def part_2(ids_input) -> None:
    """
    Tramite list comprehension genero la lista di tuple (a, b) dagli intervalli forniti in input.

        - ids_input[0] è una stringa che contiene intervalli separati da virgole, es: "10-50,100-200".
        - split(",") divide la stringa in pezzi: ["10-50", "100-200"]
        - Ogni pezzo viene poi suddiviso con split("-") → ["10", "50"]
        - map(int, ...) converto le due parti in numeri
        - tuple(...) li mette in una tupla (a, b)

    Risultato:
    intervals = [(10, 50), (100, 200)] (esempio)
    """
    # (Vedi il testo qui sopra.) map(int, lista) applica int a ogni elemento:
    # map(int, ["10", "50"]) -> 10, 50 ; tuple(...) -> (10, 50).
    intervals = [tuple(map(int, item.split("-"))) for item in ids_input[0].split(",")]

    """
    Trovo il valore massimo tra le estremità degli intervalli
    
        - Estrae tutti i valori b dalle tuple (a, b)
        - Calcola il massimo
        
    Es: da [(10,50),(100,200)] ottiene max_val = 200.
    """
    # `for _, b in intervals` spacchetta ogni tupla (a, b) in due variabili;
    # `_` è il nome convenzionale per un valore che non serve (qui a).
    # Senza parentesi quadre è un'espressione generatrice: max legge i valori
    # uno alla volta senza costruire una lista intermedia.
    max_val = max(b for _, b in intervals)

    """ 
    Calcolo il numero di cifre del valore massimo 
    
    Se max_val = 200 → str(200) = "200" → len(...) = 3
 🔎 Serve per generare numeri fino a quella lunghezza (1 cifra, 2 cifre, 3 cifre, ecc.)
    """
    max_digits = len(str(max_val))

    """
    Genero tutti i numeri ripetuti fino al numero di cifre massimo richiesto
    Es. con n = 3 potrebbe generare 11, 22, 33, ..., 111, 222, 333, ...
    """
    # Sono relativamente pochi (con 10 cifre circa 100 mila), molti meno di
    # tutti i numeri contenuti negli intervalli: per questo è più veloce.
    all_invalid = generate_repeated_ids(max_digits)

    """
    Seleziono solo quelli che ricadono negli intervalli forniti e tramite una list comprehension li metto in una lista.
    Questa è una list comprehension doppia:
    Per ogni intervallo (a, b) e per ogni numero id nella lista di numeri “ripetuti”, prendo solo gli id che sono compresi tra a <= id <= b.

🔎  Risultato: una lista di invalid IDs che cadono nei range.
    """
    # `a <= id <= b` è un confronto concatenato: equivale a (a <= id and id <= b).
    res = [id for a, b in intervals for id in all_invalid if a <= id <= b]

    """
    Calcolo la somma totale degli ID invalidi trovati e la stampo.
    """
    somma_totale = sum(res)
    print("Somma id invalidi part_2:", somma_totale)


# Questo blocco gira solo quando lo script viene eseguito direttamente
# (uv run python 2025/src/day2/solution.py), non quando viene importato.
if __name__ == "__main__":
    # Legge src/day2/input.txt applicando str a ogni riga (cioè lasciandola così
    # com'è): si ottiene una lista con una sola stringa, ["11-22,95-115,..."].
    # Nota: `input` oscura la funzione predefinita input() di Python in questo blocco.
    input = utils.read_input(2, str, False)
    part_1(input)
    part_2(input)
