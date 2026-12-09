# Giorno 11 (2025): contare i percorsi in una rete di dispositivi.
#
# Ogni riga dice a quali dispositivi un dispositivo invia i dati:
#   you: bbb ccc     -> da "you" si va a "bbb" e a "ccc"
#   eee: out
# Il grafo è orientato e senza cicli (un DAG): seguendo le frecce non si torna mai indietro.
#
# Parte 1: quanti percorsi diversi vanno da "you" a "out" (nell'esempio: 5).
# Parte 2: quanti percorsi vanno da "svr" a "out" passando sia per "dac" sia per "fft".

# utils.read_input(11, map_fn, False) legge src/day11/input.txt e applica map_fn
# a ogni riga; con il terzo argomento True legge input_example.txt.
from aoc_2025 import utils  # Modulo personalizzato per leggere gli input
# deque ("double-ended queue"): una coda in cui aggiungere in fondo (append) ed estrarre
# dall'inizio (popleft) è veloce. Con una lista normale, pop(0) sposta tutti gli elementi.
from collections import deque

def map_fn(line_devices: str) -> tuple[str, set[str]]:
    # Divide la riga in genitore e figli usando ":" come separatore
    # Esempio: "you: bbb ccc" -> parent = "you", children = " bbb ccc"
    parent, children = line_devices.strip().split(":")
    # Converte i figli in un set, rimuovendo spazi extra
    # " bbb ccc".strip(" ") -> "bbb ccc" -> split(" ") -> ["bbb", "ccc"] -> {"bbb", "ccc"}
    # (un set è una collezione senza ordine e senza duplicati)
    children = set(children.strip(" ").split(" "))
    return parent, children


def create_graph(list_of_devices: list[tuple[str, set[str]]]) -> dict[str, set[str]]:
    # Crea un dizionario, per rappresentare un grafo, dove ogni dispositivo (chiave) punta ai suoi figli (set di nodi)
    # Esempio: {"you": {"bbb", "ccc"}, "bbb": {"ddd", "eee"}, ...}
    circuit = {}
    for device in list_of_devices:
        # device[0] è il genitore, device[1] il set dei figli
        circuit[device[0]] = device[1]
    return circuit


# DFS (Depth-First Search) per tracciare tutti i percorsi possibili.
# In realtà non elenca i percorsi: li CONTA. Il numero di percorsi da start a end è
# la somma dei percorsi da ciascun figlio di start fino a end.
# Esempio: se "a" ha figli "b" e "c", con 2 percorsi da b a end e 3 da c a end,
# da a a end ci sono 2 + 3 = 5 percorsi.
# La funzione chiama sé stessa (ricorsione) finché non arriva al caso base start == end.
def dfs(circuit: dict[str, set[str]], start:str, end:str, cache:dict) -> int:    # Controlla se il risultato è già in cache per evitare ricalcoli
    # Memoizzazione: cache è un dizionario {(start, end): numero di percorsi}.
    # Lo stesso nodo si raggiunge per tantissime strade: senza cache lo ricalcolerei
    # ogni volta e il tempo esploderebbe. La chiave include end perché lo stesso
    # dizionario viene riusato per destinazioni diverse ("fft", "dac", "out").
    # Il dizionario è passato per riferimento: tutte le chiamate condividono lo stesso.
    if (start, end) in cache:
        return cache[(start, end)]

    # Caso base: se siamo arrivati alla destinazione, c'è 1 percorso
    if start == end:
        return 1

    # Somma ricorsivamente tutti i percorsi possibili dai nodi figli
    # circuit.get(start, {}) restituisce i figli di start, oppure un contenitore vuoto
    # se start non ha righe nell'input (es. "out"): in quel caso la somma è 0,
    # cioè da lì non si arriva a end.
    possibilities = sum([dfs(circuit, node, end, cache) for node in circuit.get(start, {})])

    # Memorizza il risultato nella cache
    cache[(start, end)] = possibilities
    return possibilities


def part_1(list_of_devices):
    # Crea il grafo del circuito
    circuit = create_graph(list_of_devices)
    paths = 0

    # BFS usando una coda (deque) partendo da "you"
    # BFS (Breadth-First Search) = visita in ampiezza: prima i vicini, poi i vicini dei vicini.
    # Qui NON si segnano i nodi già visitati: un nodo entra in coda una volta per ogni
    # percorso che lo raggiunge, quindi ogni volta che si estrae "out" è un percorso distinto.
    # Funziona perché il grafo non ha cicli e da "you" i percorsi sono pochi.
    frontier = deque(["you"])

    # Una deque vuota vale False: il ciclo finisce quando la coda si svuota.
    while frontier:
        node = frontier.popleft()  # Estrae il primo nodo dalla coda

        # Se raggiungiamo "out", incrementa contatore
        if node == "out":
            paths += 1

        # Aggiunge tutti i nodi figli alla coda
        # ("out" non ha figli: get restituisce set() vuoto e non si aggiunge nulla)
        for next_node in circuit.get(node, set()):
            frontier.append(next_node)

    # f-string: {paths} viene sostituito dal valore della variabile.
    print(f"Result part 1 -> {paths} paths")


def part_2(list_of_devices):
    circuit = create_graph(list_of_devices)
    # Un'unica cache condivisa da tutte le chiamate a dfs qui sotto.
    cache = {}

    # Calcola i percorsi da "svr" a "fft" e "dac"
    path_from_server_to_fft = dfs(circuit, "svr", "fft", cache)
    path_server_to_dac = dfs(circuit, "svr", "dac", cache)

    # Un percorso che passa per entrambi li incontra in un certo ordine. Siccome il grafo
    # non ha cicli, solo uno dei due ordini è possibile (se fft -> dac esiste, dac -> fft no).
    # Il codice indovina l'ordine così: il nodo con meno percorsi da "svr" è quello che
    # viene prima. Poi i percorsi si contano a tratti e si moltiplicano: ogni modo di fare
    # il primo tratto si combina con ogni modo di fare il secondo e il terzo.
    # Esempio: 3 percorsi svr->fft, 2 fft->dac, 4 dac->out -> 3 * 2 * 4 = 24 percorsi.
    # Sceglie il percorso più breve e calcola il totale moltiplicando i segmenti
    if path_from_server_to_fft < path_server_to_dac:
        # Percorso: svr → fft → dac → out
        path_fft_to_dac = dfs(circuit, "fft", "dac", cache)
        path_dac_to_out = dfs(circuit, "dac", "out", cache)
        total = path_from_server_to_fft * path_fft_to_dac * path_dac_to_out
    else:
        # Percorso: svr → dac → fft → out
        path_dac_to_fft = dfs(circuit, "dac", "fft", cache)
        path_fft_to_out = dfs(circuit, "fft", "out", cache)
        total = path_server_to_dac * path_dac_to_fft * path_fft_to_out

    print(f"Result part 2 -> {total} paths")


# Questo blocco gira solo quando lo script viene eseguito direttamente
# (uv run python 2025/src/day11/solution.py), non quando viene importato.
if __name__ == "__main__":
    # data è una lista di tuple: [("aaa", {"you", "hhh"}), ("you", {"bbb", "ccc"}), ...]
    data = utils.read_input(11, map_fn, False)
    part_1(data)
    part_2(data)
