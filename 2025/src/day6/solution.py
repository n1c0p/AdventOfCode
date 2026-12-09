# Giorno 6 (2025): il foglio di matematica dei cefalopodi.
#
# L'input è un foglio con numeri disposti in colonne; l'ultima riga contiene
# gli operatori (+ o *), uno per ogni "problema":
#   123 328  51 64
#    45 64  387 23
#     6 98  215 314
#   *   +   *   +
#
# Parte 1: ogni problema è una colonna di numeri letti per riga.
#   123 * 45 * 6 = 33210, 328 + 64 + 98 = 490, 51 * 387 * 215 = 4243455,
#   64 + 23 + 314 = 401 -> risposta = somma di tutti i risultati.
# Parte 2: i numeri si leggono in verticale, una colonna di caratteri alla volta,
#   da destra a sinistra (cifra più significativa in alto). I problemi sono
#   separati da colonne fatte solo di spazi. Per il problema più a destra:
#   colonne "4", "431", "623" -> 4 + 431 + 623 = 1058.

# utils (in 2025/src/aoc_2025/utils.py) contiene le funzioni che leggono
# src/dayN/input.txt dato il numero del giorno; se l'ultimo argomento è True
# leggono invece input_example.txt.
from aoc_2025 import utils


def map_fn(input_file) -> list[list[str]]:
    """Funzione di mapping per parsare l'input della parte 1."""
    # utils.read_input chiama questa funzione una volta per ogni riga del file,
    # quindi input_file qui è una singola riga, ad esempio "123 328  51 64".
    # Divide l'input in parole/token separati da spazi e rimuove gli spazi extra:
    # split() senza argomenti divide su qualsiasi quantità di spazi.
    #   "123 328  51 64" -> ["123", "328", "51", "64"]
    #   "*   +   *   +"  -> ["*", "+", "*", "+"]
    problems = [line.strip() for line in input_file.split()]
    return problems


def part_1(problems: list[list[str]]) -> None:
    """Risolve la parte 1: calcola operazioni su colonne di numeri."""
    # problems è una lista di righe, ogni riga è una lista di token:
    #   [["123","328","51","64"], ["45","64","387","23"], ["6","98","215","314"], ["*","+","*","+"]]
    # Separa i numeri (tutte le righe tranne l'ultima) dagli operatori (ultima riga).
    # [:-1] = tutto tranne l'ultimo elemento, [-1] = l'ultimo elemento.
    list_of_number = problems[:-1]
    list_of_operator = problems[-1]

    results = []
    # Itera su ogni operatore (che corrisponde a una colonna).
    # enumerate restituisce coppie (indice, valore): (0, "*"), (1, "+"), ...
    for i, operator in enumerate(list_of_operator):
        if operator == '+':
            # Somma tutti i numeri della colonna i-esima.
            # Tra le parentesi di sum c'è un'espressione generatrice: produce
            # int(row[i]) per ogni riga, uno alla volta, senza creare una lista.
            #   i = 1: 328 + 64 + 98 = 490
            result = sum(int(row[i]) for row in list_of_number)
        else:  # operator == '*'
            # Moltiplica tutti i numeri della colonna i-esima.
            # Si parte da 1, l'elemento neutro della moltiplicazione.
            #   i = 0: 1 * 123 * 45 * 6 = 33210
            result = 1
            for row in list_of_number:
                result *= int(row[i])
        # Aggiunge il risultato della colonna alla lista
        results.append(result)

    # Somma tutti i risultati parziali e stampa
    print("Result:", sum(results))


def parse_worksheet(lines):
    """Prepara il foglio di lavoro rimuovendo righe vuote e normalizzando la larghezza."""
    # Rimuove gli spazi finali (e il "\n" a fine riga) e scarta le righe
    # completamente vuote: line.strip() di una riga vuota è "", che vale False.
    lines = [line.rstrip() for line in lines if line.strip()]

    # Trova la lunghezza della riga più lunga
    max_width = max(len(line) for line in lines)

    # Aggiunge spazi a destra per portare tutte le righe alla stessa lunghezza,
    # così ogni colonna esiste in ogni riga e lines[row][col] non va mai fuori dai limiti.
    #   "ab".ljust(4) -> "ab  "
    lines = [line.ljust(max_width) for line in lines]

    return lines


def part_2(data: list[str]) -> None:
    """Risolve la parte 2: legge problemi separati da colonne vuote, da destra a sinistra."""
    # Prepara il foglio di lavoro normalizzando le righe.
    # Qui serve il testo grezzo (con gli spazi originali), perché la posizione
    # delle cifre in colonna conta.
    lines = parse_worksheet(data)
    height = len(lines)
    width = len(lines[0])

    # problems: lista di problemi; ogni problema è una lista di colonne;
    # ogni colonna è una lista di caratteri dall'alto in basso.
    problems = []
    current_problem = []

    # Legge le colonne da destra a sinistra:
    # range(width - 1, -1, -1) conta all'indietro, es. width = 4 -> 3, 2, 1, 0
    # (il -1 centrale è il limite escluso, l'ultimo -1 è il passo).
    for col in range(width - 1, -1, -1):
        # Estrae tutti i caratteri della colonna corrente, dall'alto in basso.
        #   Nell'esempio, colonna 13 -> ['4', '3', '1', ' ']
        column = [lines[row][col] for row in range(height)]

        # Se la colonna è completamente vuota, è un separatore tra problemi.
        # all(...) è True solo se la condizione vale per tutti i caratteri.
        if all(c == ' ' for c in column):
            if current_problem:
                # Salva il problema corrente e inizia uno nuovo
                problems.append(current_problem)
                current_problem = []
        else:
            # Aggiunge la colonna al problema corrente
            current_problem.append(column)

    # Aggiunge l'ultimo problema se presente (quello più a sinistra, dopo il
    # quale non c'è una colonna vuota che lo chiuda)
    if current_problem:
        problems.append(current_problem)

    total = 0
    # Processa ogni problema trovato
    for problem in problems:
        # L'operatore è l'ultimo carattere dell'ultima colonna del problema:
        # l'operatore sta sotto la colonna più a sinistra, che leggendo da destra
        # è l'ultima aggiunta (problem[-1]); il suo ultimo carattere ([-1]) è
        # quello della riga degli operatori.
        #   problem[-1] = ['6', '2', '3', '+'] -> operator = '+'
        operator = problem[-1][-1]
        numbers = []

        # Estrae i numeri da ogni colonna
        for col in problem:
            # Unisce i caratteri della colonna in una stringa e toglie gli spazi:
            #   ['6', '2', '3', '+'] -> "623+"
            #   [' ', ' ', '4', ' '] -> "4"
            num_str = ''.join(col).strip()
            if num_str:
                # Rimuove gli operatori e converte in intero: "623+" -> "623" -> 623
                app = num_str.replace('+', '').replace('*', '')
                numbers.append(int(app))

        # Calcola il risultato del problema: parte dal primo numero e applica
        # l'operatore con tutti gli altri ([1:] = dal secondo in poi).
        #   numbers = [4, 431, 623], '+' -> 4 + 431 + 623 = 1058
        result = numbers[0]
        for num in numbers[1:]:
            if operator == '+':
                result += num
            elif operator == '*':
                result *= num

        # Somma al totale
        total += result

    print("Result part 2:", total)


# Questo blocco viene eseguito solo quando il file è lanciato direttamente
# (python solution.py), non quando viene importato da un altro modulo.
if __name__ == "__main__":
    # Legge l'input per la parte 1 usando una funzione di mapping personalizzata:
    # read_input toglie gli spazi a inizio/fine di ogni riga e la passa a map_fn,
    # ottenendo una lista di liste di token. False = file vero, non l'esempio.
    data_part_1 = utils.read_input(6, map_fn, False)
    # Legge l'input per la parte 2 come lista di stringhe grezze: read_input_str
    # restituisce le righe così come sono (con spazi e "\n"), senza applicare
    # la funzione passata (qui str, che comunque non cambierebbe nulla).
    data_part_2 = utils.read_input_str(6, str, False)
    # Esegue entrambe le parti
    part_1(data_part_1)
    part_2(data_part_2)
