# Giorno 8 (2025): il parco giochi e le scatole di derivazione.
#
# L'input ha una scatola di derivazione per riga, con le sue coordinate X,Y,Z:
#   162,817,812
#   57,618,57
#   906,360,560
#
# Si collegano le scatole a coppie, partendo dalle due più vicine (distanza in
# linea retta nello spazio 3D), poi la seconda coppia più vicina, e così via.
# Scatole collegate, anche indirettamente, formano un "circuito".
# Parte 1: dopo i 1000 collegamenti più corti (10 nell'esempio), moltiplica le
#   dimensioni dei tre circuiti più grandi (esempio: 5 * 4 * 2 = 40).
# Parte 2: continua a collegare finché tutte le scatole sono in un unico
#   circuito; moltiplica le coordinate X delle due scatole dell'ultimo
#   collegamento (esempio: 216 * 117 = 25272).

# heapq: funzioni della libreria standard per le code a priorità; qui si usa
# heapq.nsmallest per prendere le N coppie con distanza minore.
import heapq
# math: funzioni matematiche (math.comb per i coefficienti binomiali,
# math.prod per il prodotto di più numeri).
import math
# re: espressioni regolari, usate per estrarre i numeri da una riga.
import re
# dataclass: decoratore che genera in automatico __init__, __eq__, __repr__
# di una classe a partire dai campi dichiarati.
from dataclasses import dataclass
# Counter: un dizionario specializzato nel contare (chiave -> numero), con
# metodi comodi come most_common. Iterable: tipo usato solo nelle annotazioni.
# (typing.Counter è un alias di collections.Counter.)
from typing import Counter, Iterable
# cKDTree (libreria scipy): struttura dati "albero k-dimensionale" che
# trova velocemente i punti più vicini a un punto dato, senza confrontare
# ogni punto con tutti gli altri a mano.
from scipy.spatial import cKDTree
# utils (in 2025/src/aoc_2025/utils.py) contiene le funzioni che leggono
# src/dayN/input.txt dato il numero del giorno; se l'ultimo argomento è True
# leggono invece input_example.txt.
from aoc_2025 import utils

# Classe "segnaposto": dentro la vera classe JBox, il metodo from_string
# dichiara di restituire "-> JBox", ma mentre la classe è ancora in costruzione
# il nome JBox non esiste. Questa definizione vuota lo rende disponibile;
# subito dopo viene sostituita dalla classe vera con lo stesso nome.
class JBox:
    pass

# @dataclass(frozen=True): genera il costruttore JBox(x, y, z) e rende
# l'oggetto immutabile (non si può fare box.x = 5 dopo la creazione).
# Gli oggetti immutabili sono "hashable": possono stare in un set o fare da
# chiave in un dizionario.
@dataclass(frozen=True)
class JBox:
    """
    Rappresenta una Junction Box (scatola di giunzione) nello spazio 3D.

    Questa classe immutabile memorizza le coordinate tridimensionali di una
    junction box e fornisce metodi per crearla da una stringa e accedere
    alle sue coordinate.

    Attributes:
        x (int): Coordinata X della junction box
        y (int): Coordinata Y della junction box
        z (int): Coordinata Z della junction box

    Note:
        La classe è frozen (immutabile), il che la rende hashable e utilizzabile
        in set e come chiave di dizionari.
    """
    # I campi della dataclass: nome e tipo. Da queste tre righe @dataclass
    # crea il costruttore, es. JBox(162, 817, 812).
    x: int
    y: int
    z: int

    # @staticmethod: metodo che non riceve self (non lavora su un oggetto già
    # esistente); si chiama sulla classe: JBox.from_string("162,817,812").
    # Qui fa da "costruttore alternativo" a partire da una stringa.
    @staticmethod
    def from_string(string: str) -> JBox:
        """
        Crea un'istanza di JBox da una stringa contenente coordinate.

        Estrae tutti i numeri dalla stringa usando un'espressione regolare
        e li utilizza come coordinate x, y, z della junction box.

        Args:
            string (str): Stringa contenente almeno 3 numeri che rappresentano
                         le coordinate (es. "10,20,30" o "x=10 y=20 z=30")

        Returns:
            JBox: Nuova istanza di JBox con le coordinate estratte

        Raises:
            AssertionError: Se la stringa non contiene esattamente 3 numeri
        """
        # Compila un pattern regex per trovare tutti i numeri nella stringa
        # (\d+ = una o più cifre consecutive)
        pattern = re.compile(r"\d+")
        # Estrae tutti i numeri trovati, come stringhe:
        #   "162,817,812" -> ["162", "817", "812"]
        coords = re.findall(pattern, string)
        # Verifica che siano state trovate esattamente 3 coordinate.
        # assert interrompe il programma con il messaggio se la condizione è falsa;
        # nell'f-string, {string=} stampa sia il nome sia il valore della variabile.
        assert len(coords) == 3, f"Not enough coordinates from {string=}"
        # Crea e restituisce una nuova istanza JBox convertendo le stringhe in interi.
        # L'asterisco "spacchetta" la lista negli argomenti separati:
        #   JBox(*[162, 817, 812]) equivale a JBox(162, 817, 812)
        return JBox(*[int(coord) for coord in coords])

    # @property: permette di chiamare il metodo come se fosse un attributo,
    # cioè box.cords (senza parentesi) invece di box.cords().
    @property
    def cords(self) -> tuple[int, int, int]:
        """
        Restituisce le coordinate della junction box come tupla.

        Returns:
            tuple[int, int, int]: Tupla contenente le coordinate (x, y, z)
        """
        # self è l'oggetto su cui si sta lavorando: JBox(162, 817, 812).cords
        # restituisce la tupla (162, 817, 812).
        return self.x, self.y, self.z


# Come sono rappresentati i circuiti nelle funzioni seguenti:
# ogni scatola è identificata dal suo indice nella lista (0, 1, 2, ...);
# un circuito è un frozenset di indici (un insieme immutabile, quindi usabile
# come chiave di dizionario); circuits è un Counter circuito -> dimensione.
#   Es.: Counter({frozenset({0, 19, 7}): 3, frozenset({2, 13}): 2})
# Le scatole non ancora collegate non compaiono in circuits (circuiti da 1).
# connected è il set di tutti gli indici che stanno già in qualche circuito.
def add_new_pair(
        circuits: Counter[frozenset[int]],
        connected: set[int],
        left: int,
        right: int,
) -> None:
    """
    Aggiunge una nuova coppia di nodi ai circuiti esistenti.

    Se uno dei due nodi è già presente in un circuito esistente, la coppia viene
    unita a quel circuito. Altrimenti, viene creato un nuovo circuito contenente
    solo la coppia.

    Args:
        circuits: Counter che mappa circuiti (frozenset di indici) alla loro dimensione
        connected: Set di tutti gli indici di nodi già connessi
        left: Indice del primo nodo della coppia
        right: Indice del secondo nodo della coppia

    Returns:
        None: Modifica circuits e connected in-place
    """
    # Crea un frozenset con i due nodi da connettere: es. frozenset({0, 19})
    pair = frozenset([left, right])
    # Aggiunge entrambi i nodi all'insieme dei nodi connessi
    # (update aggiunge al set tutti gli elementi di un altro insieme)
    connected.update(pair)

    key_to_delete = None
    # Cerca se uno dei due nodi è già presente in un circuito esistente.
    # Nota: questa funzione viene chiamata solo quando nessuno dei due nodi è
    # già collegato, quindi in pratica il ciclo non trova mai nulla.
    for key in circuits.keys():
        if left in key or right in key:
            # Se trovato, segna il circuito per la rimozione
            key_to_delete = key
            # Crea un nuovo circuito che unisce quello esistente con la nuova coppia.
            # {*key, *pair} spacchetta i due insiemi in un unico set:
            #   key = {0, 19}, pair = {19, 7} -> {0, 19, 7}
            new_key = frozenset({*key, *pair})
            circuits[new_key] = len(new_key)
    # for ... else: il blocco else viene eseguito quando il ciclo finisce
    # senza essere interrotto da un break. Qui non c'è nessun break, quindi
    # l'else viene eseguito sempre, alla fine del ciclo.
    else:
        # Se nessun nodo è presente in circuiti esistenti, crea un nuovo circuito
        # di dimensione 2: circuits[frozenset({0, 19})] = 2
        connected.update(pair)
        circuits[pair] = 2

    # Rimuove il vecchio circuito se è stato sostituito
    if key_to_delete is not None:
        del circuits[key_to_delete]


def extend_one_circuit(
        circuits: Counter[frozenset[int]],
        present_element: int,
        missing_element: int
) -> None:
    """
    Estende un circuito esistente aggiungendo un nuovo nodo.

    Trova il circuito che contiene present_element e aggiunge missing_element
    a quel circuito, sostituendo il vecchio circuito con uno nuovo più grande.

    Args:
        circuits: Counter che mappa circuiti (frozenset di indici) alla loro dimensione
        present_element: Indice del nodo già presente nel circuito
        missing_element: Indice del nodo da aggiungere al circuito

    Returns:
        None: Modifica circuits in-place
    """
    key_to_delete = None
    # Cerca il circuito che contiene il nodo già collegato
    for keyset in circuits.keys():
        if present_element in keyset:
            # Ricorda il vecchio circuito per cancellarlo dopo
            key_to_delete = keyset
            # Nuovo circuito = vecchio + nodo mancante:
            #   keyset = {0, 19, 7}, missing_element = 14 -> {0, 19, 7, 14}
            crowd = frozenset({*keyset, missing_element})
            circuits[crowd] = len(crowd)
            # break esce subito: si è appena aggiunta una chiave al dizionario e
            # continuare a scorrerlo darebbe errore. Un nodo sta in un solo circuito.
            break
    # Il frozenset non si può modificare, quindi il circuito "allargato" è una
    # nuova chiave e la vecchia va tolta (del cancella una chiave dal dizionario).
    del circuits[key_to_delete]


def merge_two_circuits(
        circuits: Counter[frozenset[int]],
        left: int,
        right: int,
) -> None:
    """
    Fonde due circuiti distinti in uno solo.

    Trova i due circuiti che contengono rispettivamente left e right, e li
    unisce in un unico circuito più grande. Se i due nodi sono già nello
    stesso circuito, non fa nulla.

    Args:
        circuits: Counter che mappa circuiti (frozenset di indici) alla loro dimensione
        left: Indice del nodo nel primo circuito
        right: Indice del nodo nel secondo circuito

    Returns:
        None: Modifica circuits in-place. Ritorna None se i nodi sono già nello stesso circuito.
    """
    # Assegnazione multipla: left_key = None e right_key = None
    left_key, right_key = None, None
    # Trova il circuito di ciascuno dei due nodi
    for keyset in circuits.keys():
        if left in keyset:
            left_key = keyset
        if right in keyset:
            right_key = keyset
    # Stesso circuito: il collegamento non cambia nulla (la corrente passava già)
    if left_key == right_key:
        return None
    # Circuiti diversi: si fondono in uno solo
    #   {0, 19, 7} e {2, 13} -> {0, 19, 7, 2, 13}, dimensione 5
    new_key = frozenset({*left_key, *right_key})
    circuits[new_key] = len(new_key)
    # e i due vecchi circuiti spariscono
    del circuits[left_key]
    del circuits[right_key]
    return None


# PlayGround raccoglie tutte le scatole e le operazioni per collegarle.
class PlayGround:
    # __init__ è il costruttore: viene eseguito con PlayGround(lines).
    # self è il nuovo oggetto; self.qualcosa = ... gli assegna un attributo.
    def __init__(self, lines: list[str]):
        # Il KD-tree verrà creato più avanti, in find_n_closest_pair_indices
        self.neighbors = None
        # Una JBox per ogni riga: ["162,817,812", ...] -> [JBox(162, 817, 812), ...]
        # La posizione nella lista è l'indice che identifica la scatola nei circuiti.
        self.jboxes:list[JBox] = [JBox.from_string(line) for line in lines]

    def find_n_closest_pair_indices(self, number_of_pairs: int) -> Iterable[tuple[int, int]]:
        # Le coordinate di tutte le scatole come lista di tuple: [(162, 817, 812), ...]
        vectors = [jbox.cords for jbox in self.jboxes]
        # Numero di scatole (20 nell'esempio)
        max_rank = len(vectors)
        # Costruisce il KD-tree su tutti i punti
        self.neighbors = cKDTree(vectors)

        # query trova, per ogni punto, i suoi k vicini più prossimi in ordine di
        # distanza (euclidea). Restituisce due tabelle (array numpy) con una riga
        # per punto: distances[i, rank] è la distanza del rank-esimo vicino di i,
        # indices[i, rank] è il suo indice.
        # Il vicino di rank 0 è il punto stesso (distanza 0), per questo si
        # parte da rank 1. Chiedendo k = numero di punti + 1, l'ultima colonna
        # non ha un vicino vero: scipy ci mette distanza infinita e indice
        # max_rank, una coppia che finisce in fondo alla classifica.
        distances, indices = self.neighbors.query(vectors, k=max_rank+1)
        # Dizionario coppia -> distanza
        paired_distance = {}
        for i in range(max_rank):
            for rank in range(1, max_rank+1):
                # int(...) converte l'intero numpy in un int Python normale
                j = int(indices[i, rank])
                # La coppia 3-7 e la coppia 7-3 sono lo stesso collegamento:
                # mettendo sempre prima l'indice minore diventano entrambe (3, 7).
                key = (min(i,j), max(i,j))
                distance = distances[i, rank]
                # Ogni coppia viene trovata due volte (da i e da j): la si salva una volta sola
                if key not in paired_distance:
                    paired_distance[key] = distance
        # Le number_of_pairs coppie con distanza minore, dalla più vicina:
        # key=paired_distance.get dice a nsmallest di confrontare le coppie
        # usando la loro distanza (paired_distance.get((3, 7)) -> distanza).
        #   es. [(0, 19), (0, 7), (2, 13), ...]
        return heapq.nsmallest(number_of_pairs, paired_distance.keys(), key=paired_distance.get)


    # Parte 1: collega le `connections` coppie più vicine e restituisce i circuiti.
    def circuit_counter(self, connections: int) -> Counter[frozenset[int]]:
        # Annotazioni di tipo sulle variabili: set() vuoto di interi,
        # Counter() vuoto con chiavi frozenset di interi.
        connected: set[int] = set()
        circuits: Counter[frozenset[int]] = Counter()
        # Per ogni coppia (i, j), dalla più vicina, si guarda quali dei due
        # nodi sono già in un circuito e si sceglie l'operazione giusta.
        for i, j in self.find_n_closest_pair_indices(connections):
            # Nessun collegamento ancora fatto: primo circuito
            if len(connected) == 0:
                add_new_pair(circuits, connected, i, j)
            # Nessuno dei due è collegato: nasce un nuovo circuito di 2 scatole
            elif i not in connected and j not in connected:
                add_new_pair(circuits, connected, i, j)
            # Solo i è collegato: j entra nel circuito di i
            elif i in connected and j not in connected:
                extend_one_circuit(circuits, i, j)
                connected.add(j)
            # Solo j è collegato: i entra nel circuito di j
            elif i not in connected and j in connected:
                extend_one_circuit(circuits, j, i)
                connected.add(i)
            # Entrambi collegati: si fondono i due circuiti (se sono diversi)
            else:
                merge_two_circuits(circuits, i, j)
        return circuits

    # Parte 2: collega coppie finché esiste un unico circuito con tutte le
    # scatole e restituisce il prodotto delle X delle ultime due scatole collegate.
    def last_two_junctions_xes(self):
        # Quante coppie preparare: non si sa in anticipo quante ne serviranno,
        # quindi si stima la metà di tutte le coppie possibili.
        # math.comb(n, 2) = numero di coppie tra n elementi (20 -> 190);
        # // è la divisione intera (190 // 2 = 95).
        # Se la stima non basta, alla fine viene sollevato un RuntimeError.
        estimated_connections = math.comb(len(self.jboxes), 2) // 2
        connected: set[int] = set()
        circuits: Counter[frozenset[int]] = Counter()
        # Stessa logica di circuit_counter (vedi i commenti lì)
        for i, j in self.find_n_closest_pair_indices(estimated_connections):
            if len(connected) == 0:
                add_new_pair(circuits, connected, i, j)
            elif i not in connected and j not in connected:
                add_new_pair(circuits, connected, i, j)
            elif i in connected and j not in connected:
                extend_one_circuit(circuits, i, j)
                connected.add(j)
            elif i not in connected and j in connected:
                extend_one_circuit(circuits, j, i)
                connected.add(i)
            else:
                merge_two_circuits(circuits, i, j)
            # Tutte le scatole sono collegate e c'è un solo circuito: la coppia
            # appena collegata è l'ultima necessaria.
            #   esempio: (216,146,977) e (117,168,530) -> 216 * 117 = 25272
            if len(connected) == len(self.jboxes) and len(circuits.keys()) == 1:
                return self.jboxes[i].x * self.jboxes[j].x
        # Coppie finite senza arrivare a un unico circuito: la stima era troppo bassa
        raise RuntimeError("Raise the estimated_connections")


# Classe che legge l'input e risolve le due parti.
class Solution:
    def __init__(self):
        # Legge src/day8/input.txt: una stringa per riga, passata così com'è
        # da map_fn_str. False = file vero, non input_example.txt.
        self.lines = utils.read_input(8, self.map_fn_str, False)

    # connections=10 è un valore predefinito (quello dell'esempio):
    # se l'argomento non viene passato vale 10; per l'input vero si passa 1000.
    def first_task(self, connections=10) -> int:
        playground = PlayGround(self.lines)
        circuits = playground.circuit_counter(connections)
        # most_common(3) restituisce le 3 coppie (circuito, dimensione) con la
        # dimensione maggiore: [(frozenset(...), 5), (frozenset(...), 4), (..., 2)].
        # Il generatore prende solo le dimensioni (5, 4, 2) e math.prod le
        # moltiplica: 5 * 4 * 2 = 40.
        return math.prod(length for _, length in circuits.most_common(3))


    def second_task(self) -> int:
        playground = PlayGround(self.lines)
        return playground.last_two_junctions_xes()

    # Converte una riga "162,817,812" in (162, 817, 812).
    # map(int, ...) applica int a ogni pezzo della lista ["162", "817", "812"]
    # e x, y, z = ... spacchetta i tre risultati. (Non usata in questo file.)
    @staticmethod
    def map_fn(input_file) -> tuple[int, int, int]:
        x, y, z = map(int, input_file.split(','))
        return x, y, z

    # Restituisce la riga senza modificarla (le coordinate le estrae poi JBox.from_string).
    @staticmethod
    def map_fn_str(input_file) -> str:
        return input_file

# Questo blocco viene eseguito solo quando il file è lanciato direttamente
# (python solution.py), non quando viene importato da un altro modulo.
if __name__ == "__main__":
    # Crea l'oggetto Solution: il suo __init__ legge subito l'input.
    solution = Solution()
    # Parte 1 con 1000 collegamenti; print separa gli argomenti con uno spazio.
    print("The first answer is", solution.first_task(1000))
    # Parte 2
    print("The second answer is", solution.second_task())