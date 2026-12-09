# Giorno 7 (2025): il collettore di tachioni.
#
# L'input è una griglia di caratteri:
#   .......S.......    S = punto in cui entra il raggio (nella prima riga)
#   ...............    . = spazio vuoto: il raggio prosegue verso il basso
#   .......^.......    ^ = splitter: il raggio si ferma e ne nascono due,
#   ...............        uno nella colonna a sinistra e uno a destra
#   ......^.^......
#
# Il raggio si muove sempre verso il basso, una riga alla volta.
# Parte 1: quante volte un raggio viene diviso da uno splitter? Due raggi che
#   finiscono nella stessa cella diventano uno solo (nell'esempio: 21).
# Parte 2: versione "quantistica": a ogni splitter la linea temporale si
#   sdoppia (una va a sinistra, una a destra) e le linee NON si fondono.
#   Quante linee temporali arrivano in fondo? (nell'esempio: 40)

# utils (in 2025/src/aoc_2025/utils.py) contiene le funzioni che leggono
# src/dayN/input.txt dato il numero del giorno; se l'ultimo argomento è True
# leggono invece input_example.txt.
from aoc_2025 import utils

def count_beam_splits(grid):
    """Conta quante volte un raggio viene diviso da splitter ('^') nella griglia."""
    # grid è una lista di stringhe, una per riga: grid[riga][colonna] è un carattere.
    # Ottiene le dimensioni della griglia.
    # "A if condizione else B" è l'espressione condizionale: se la griglia è
    # vuota non si può leggere grid[0], quindi le colonne sono 0.
    rows = len(grid)
    cols = len(grid[0]) if rows > 0 else 0

    # Cerca la posizione iniziale 'S' nella prima riga
    # (-1 significa "non ancora trovata").
    start_col = -1
    for col in range(cols):
        if grid[0][col] == 'S':
            start_col = col
            # break esce subito dal ciclo: non serve cercare oltre.
            break

    # Se non trova 'S', restituisce 0
    if start_col == -1:
        return 0

    # Lista dei raggi attualmente attivi, rappresentati come tuple (riga, colonna).
    # Nell'esempio si parte da [(0, 7)].
    active_beams = [(0, start_col)]
    # Set per tracciare le posizioni già visitate ed evitare duplicati:
    # se due raggi arrivano nella stessa cella diventano un raggio solo.
    # Cercare in un set ("x in visited") è immediato, anche con molti elementi.
    visited = set()
    # Contatore del numero di split
    split_count = 0

    # Continua finché ci sono raggi attivi (una lista vuota vale False).
    # Ogni giro del while fa scendere tutti i raggi di una riga.
    while active_beams:
        new_beams = []

        # Processa ogni raggio attivo, spacchettando la tupla in row e col
        for row, col in active_beams:
            # Muove il raggio verso il basso di una riga
            row += 1

            # Se il raggio esce dal manifold (oltre l'ultima riga), lo ignora:
            # continue passa subito al prossimo raggio.
            if row >= rows:
                continue

            # Controlla cosa c'è nella posizione corrente
            if grid[row][col] == '^':
                # Trovato uno splitter: incrementa il contatore
                split_count += 1

                # Crea due nuovi raggi: uno a sinistra e uno a destra.
                #   splitter in (2, 7) -> nuovi raggi in (2, 6) e (2, 8)
                # I controlli col > 0 e col < cols - 1 evitano di uscire dai bordi.
                if col > 0:
                    beam_left = (row, col - 1)
                    if beam_left not in visited:
                        new_beams.append(beam_left)
                        visited.add(beam_left)

                if col < cols - 1:
                    beam_right = (row, col + 1)
                    if beam_right not in visited:
                        new_beams.append(beam_right)
                        visited.add(beam_right)
            else:
                # Spazio vuoto: il raggio continua dritto
                beam = (row, col)
                if beam not in visited:
                    new_beams.append(beam)
                    visited.add(beam)

        # Aggiorna i raggi attivi per la prossima iterazione
        active_beams = new_beams

    return split_count

def count_quantum_timelines(grid):
    """Conta il numero totale di timeline quantistiche che raggiungono l'uscita."""
    # Le linee temporali raddoppiano a ogni splitter, quindi possono diventare
    # miliardi: seguirle una per una sarebbe impossibile. Si tiene invece, per
    # ogni cella, QUANTE linee ci passano, e si sommano quando arrivano nella
    # stessa cella (programmazione dinamica riga per riga).
    # Ottiene le dimensioni della griglia
    rows = len(grid)
    cols = len(grid[0]) if rows > 0 else 0

    # Cerca la posizione iniziale 'S' nella prima riga
    start_col = -1
    for col in range(cols):
        if grid[0][col] == 'S':
            start_col = col
            break

    if start_col == -1:
        return 0

    # Dizionario che mappa ogni posizione al numero di timeline che la attraversano.
    # Inizialmente: 1 timeline parte dalla posizione 'S' -> {(0, 7): 1}
    current_states = {(0, start_col): 1}

    # Processa ogni riga della griglia
    for row in range(rows):
        next_states = {}

        # Per ogni posizione con le sue timeline.
        # .items() restituisce coppie (chiave, valore); qui la chiave è a sua
        # volta una tupla, spacchettata direttamente in (r, c).
        for (r, c), count in current_states.items():
            # Considera solo le posizioni nella riga corrente
            if r != row:
                continue

            # Calcola la prossima riga
            next_row = row + 1

            # Se la prossima riga esce dal manifold
            if next_row >= rows:
                # Conta queste timeline come uscite, sotto la chiave speciale 'exit'
                if 'exit' not in next_states:
                    next_states['exit'] = 0
                next_states['exit'] += count
                continue

            # Controlla il contenuto della cella successiva
            if grid[next_row][c] == '^':
                # Splitter: ogni timeline si divide in due.
                # dict.get(key, 0) restituisce il valore se la chiave esiste,
                # altrimenti 0: così si somma senza controllare prima.
                # Es.: 1 linea in (1, 7) e splitter in (2, 7)
                #   -> next_states = {(2, 6): 1, (2, 8): 1}
                # Una va a sinistra
                if c > 0:
                    key = (next_row, c - 1)
                    next_states[key] = next_states.get(key, 0) + count

                # Una va a destra
                if c < cols - 1:
                    key = (next_row, c + 1)
                    next_states[key] = next_states.get(key, 0) + count
            else:
                # Spazio vuoto: le timeline continuano nella stessa colonna.
                # Se due gruppi arrivano nella stessa cella i conteggi si sommano:
                # (riga 4) 1 linea da sinistra + 1 da destra in (4, 7) -> 2
                key = (next_row, c)
                next_states[key] = next_states.get(key, 0) + count

        # Aggiorna gli stati per la prossima iterazione
        current_states = next_states

    # Restituisce il numero totale di timeline che hanno raggiunto l'uscita
    # (0 se la chiave 'exit' non c'è)
    return current_states.get('exit', 0)

def create_grid(lines: list[str]):
    """Estrae la griglia dall'input, iniziando dalla riga che contiene 'S'."""
    grid = []
    # Interruttore: diventa True alla prima riga con 'S' e da lì resta True,
    # così le righe che precedono la griglia vengono saltate.
    reading_grid = False
    for line in lines:
        # Rimuove il newline finale
        line = line.rstrip('\n')
        # Inizia a leggere quando trova 'S' o se ha già iniziato
        if 'S' in line or reading_grid:
            reading_grid = True
            # Aggiunge la riga se non è vuota e non è un separatore ("---...")
            if line and not line.startswith('---'):
                grid.append(line)
    return grid

def part_1(data_input: list[str]) -> None:
    """Risolve la parte 1: conta gli split del raggio."""
    grid = create_grid(data_input)
    result = count_beam_splits(grid)
    # f-string: il testo tra { } viene sostituito con il valore della variabile.
    print(f"Il raggio viene diviso {result} volte")

def part_2(data_input: list[str]) -> None:
    """Risolve la parte 2: conta le timeline quantistiche totali."""
    grid = create_grid(data_input)
    result_p2 = count_quantum_timelines(grid)
    print(f"Numero totale di timeline: {result_p2}")

# Questo blocco viene eseguito solo quando il file è lanciato direttamente
# (python solution.py), non quando viene importato da un altro modulo.
if __name__ == "__main__":
    # Legge l'input del giorno 7: read_input_str restituisce le righe grezze
    # del file (ognuna con il suo "\n"). False = file vero, non l'esempio.
    data = utils.read_input_str(7, str, False)
    # Esegue entrambe le parti
    part_1(data)
    part_2(data)
