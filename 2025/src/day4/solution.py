# Giorno 4 (2025): il reparto stampa, i rotoli di carta.
#
# L'input è una griglia: '@' è un rotolo di carta, '.' è uno spazio vuoto. Esempio:
#   ..@@.@@@@.
#   @@@.@.@.@@
#   @@@@@.@.@@
#
# Un muletto può raggiungere un rotolo se nelle 8 caselle vicine (anche in
# diagonale) ci sono meno di 4 rotoli.
# Parte 1: quanti rotoli sono raggiungibili.
# Parte 2: si rimuovono i rotoli raggiungibili, poi si ripete (altri rotoli
#          possono diventare raggiungibili) finché non se ne può togliere nessuno:
#          quanti rotoli si rimuovono in totale.

# utils contiene le funzioni di supporto che leggono src/dayN/input.txt dato il
# numero del giorno (con example=True leggono input_example.txt).
from aoc_2025 import utils

# utils.read_input chiama questa funzione su OGNI riga (già ripulita con strip),
# quindi input_file qui è una stringa come "..@@.@@@@.", non il file.
# Iterare su una stringa dà un carattere alla volta: la comprehension tiene i
# caratteri '@' e '.' e restituisce la riga come lista di caratteri:
#   "..@@" -> ['.', '.', '@', '@']
# Serve una lista (e non una stringa) perché le stringhe non si possono
# modificare, mentre nella parte 2 bisogna cambiare singole caselle.
# La griglia finale è quindi una lista di liste: grid[riga][colonna].
def map_fn(input_file):
    lines = [line.strip() for line in input_file if '@' in line or '.' in line]
    return lines

def count_adjacent_rolls(grid, row, col):
    """Conta quanti rotoli di carta sono adiacenti a una posizione"""
    # Gli spostamenti (riga, colonna) verso le 8 caselle vicine:
    #   (-1,-1) (-1,0) (-1,1)      in alto a sinistra, in alto, in alto a destra
    #   ( 0,-1)   X    ( 0,1)      a sinistra,                  a destra
    #   ( 1,-1) ( 1,0) ( 1,1)      in basso a sinistra, in basso, in basso a destra
    directions = [(-1, -1), (-1, 0), (-1, 1), (0, -1), (0, 1), (1, -1), (1, 0), (1, 1)]
    count = 0

    # `for dr, dc in directions` spacchetta ogni tupla nelle due variabili.
    for dr, dc in directions:
        # Assegnazione multipla: calcola entrambe le coordinate della casella vicina.
        new_row, new_col = row + dr, col + dc
        # Controllo di non uscire dalla griglia (le caselle sul bordo hanno meno vicini).
        # `0 <= x < n` è un confronto concatenato: (0 <= x and x < n).
        # len(grid) è il numero di righe, len(grid[0]) il numero di colonne.
        if 0 <= new_row < len(grid) and 0 <= new_col < len(grid[0]):
            if grid[new_row][new_col] == '@':
                count += 1

    return count


def find_accessible_rolls(grid):
    """Trova tutti i rotoli accessibili (con meno di 4 adiacenti)"""
    # Lista di coordinate (riga, colonna) dei rotoli raggiungibili.
    accessible = []

    # Scorro tutte le caselle della griglia, riga per riga.
    for row in range(len(grid)):
        for col in range(len(grid[0])):
            if grid[row][col] == '@':
                if count_adjacent_rolls(grid, row, col) < 4:
                    accessible.append((row, col))

    return accessible

def remove_accessible_rolls(grid):
    """Rimuove iterativamente i rotoli accessibili"""
    total_removed = 0

    # Ciclo "infinito": si esce solo con il `break` qui sotto.
    while True:
        # Trovo i rotoli accessibili nella griglia attuale.
        accessible = find_accessible_rolls(grid)

        # Se non ci sono rotoli da rimuovere, mi fermo.
        # Una lista vuota vale False, quindi `not accessible` è True se è vuota.
        if not accessible:
            break

        # Rimuovo i rotoli accessibili sostituendoli con '.'.
        # Li cerco tutti prima e li tolgo dopo, così la rimozione di uno non
        # cambia il conteggio dei vicini degli altri durante lo stesso giro.
        # Attenzione: la griglia viene modificata "sul posto", cioè cambia anche
        # la lista originale passata dal chiamante.
        for row, col in accessible:
            grid[row][col] = '.'

        total_removed += len(accessible)

    return total_removed

# Annotazione di tipo: data è una lista di liste di stringhe (la griglia).
def part_1(data:list[list[str]]) -> None:
    # Parte 1: basta contare i rotoli raggiungibili nella griglia iniziale.
    accessible = find_accessible_rolls(data)
    # f-string: le espressioni tra graffe vengono calcolate e inserite nel testo.
    print(f"Parte 1: {len(accessible)}")

def part_2(data:list[list[str]]) -> None:
    # Parte 2 modifica la griglia: va chiamata dopo part_1, che la legge soltanto.
    total = remove_accessible_rolls(data)
    print(f"Parte 2: {total}")

# Questo blocco gira solo quando lo script viene eseguito direttamente
# (uv run python 2025/src/day4/solution.py), non quando viene importato.
if __name__ == "__main__":
    # Legge src/day4/input.txt: ogni riga diventa una lista di caratteri (vedi map_fn).
    data_input = utils.read_input(4, map_fn, False)
    part_1(data_input)
    part_2(data_input)
