# Giorno 12 (2025): sistemare i regali sotto gli alberi.
#
# Unica parte: contare le regioni sotto gli alberi in cui entrano tutti i regali richiesti.
#
# L'input ha due tipi di sezioni separate da righe vuote:
# - le forme dei regali (griglie 3x3, '#' = occupato, '.' = libero):
#     0:
#     ###
#     ##.
#     ##.
# - in fondo, l'elenco delle regioni, una per riga:
#     12x5: 1 0 1 0 2 2   -> regione larga 12 e lunga 5; servono 1 regalo di forma 0,
#                            0 di forma 1, 1 di forma 2, 0 di forma 3, 2 di forma 4, 2 di forma 5

# utils.read_input_entire_str(12, False) legge tutto src/day12/input.txt come un'unica
# stringa (non riga per riga); con True legge input_example.txt.
from aoc_2025 import utils

def part_1(raw_file: str):
    """
    La funzione `split('\n\n')` divide il contenuto del file in base a doppie interruzioni di riga (due newline consecutive).

    Come funziona in questo contesto:

    1. `f.read()` legge l'intero contenuto del file come stringa
    2. `split('\n\n')` divide la stringa in una lista usando `\n\n` come separatore
    3. `*presents, regions` usa l'unpacking per assegnare:
       - Tutti gli elementi tranne l'ultimo alla lista `presents` (grazie all'operatore `*`)
       - L'ultimo elemento alla variabile `regions`

    Questo pattern è utile quando il file ha più sezioni separate da righe vuote e vuoi trattare l'ultima sezione diversamente dalle precedenti.
    """
    # Una riga vuota nel file corrisponde a due "\n" di fila, quindi split('\n\n')
    # spezza il testo in sezioni: ["0:\n###\n##.\n##.", "1:\n...", ..., "4x4: 0 0 0 0 2 0\n12x5: ..."].
    # Con l'asterisco: presents = le prime 6 sezioni (le forme), regions = l'ultima (le regioni).
    *presents, regions = raw_file.split('\n\n')

    # Per ogni forma conto le celle occupate, cioè la sua area in caselle.
    # "0:\n###\n##.\n##.".count('#') -> 3 + 2 + 2 = 7
    shapes = [present.count('#') for present in presents]
    suitable_regions = 0
    # splitlines() divide la sezione in righe: una regione per riga.
    for region in regions.splitlines():
        # "12x5: 1 0 1 0 2 2" -> size = "12x5", shapes_list = " 1 0 1 0 2 2"
        size, shapes_list = region.split(':')
        # "12x5".split('x') -> ["12", "5"] -> width = 12, length = 5
        width, length = map(int, size.split('x'))
        # split() senza argomenti divide sugli spazi e ignora quelli iniziali:
        # " 1 0 1 0 2 2" -> [1, 0, 1, 0, 2, 2]
        quantities = [int(quantity) for quantity in shapes_list.split()]
        # zip accoppia l'area di ogni forma con la quantità richiesta:
        # zip([7, 7, ...], [1, 0, ...]) -> (7, 1), (7, 0), ...
        # La somma di area * quantità è il numero totale di caselle che i regali occupano.
        total_area_required = sum(shape * quantity for shape, quantity in zip(shapes, quantities))
        available_area = width * length
        # Controllo solo le aree, senza provare davvero a incastrare le forme.
        # Se le caselle dei regali sono più di quelle della regione, di sicuro non entrano;
        # con l'input reale vale anche il contrario (se c'è abbastanza spazio, entrano),
        # quindi questo controllo basta. Con l'esempio invece l'incastro conta davvero
        # e questo controllo dà 3 invece del 2 del testo.
        if total_area_required <= available_area:
            suitable_regions += 1

    print(f"Result {suitable_regions}")

# Questo blocco gira solo quando lo script viene eseguito direttamente
# (uv run python 2025/src/day12/solution.py), non quando viene importato.
if __name__ == "__main__":
    data = utils.read_input_entire_str(12, False)
    part_1(data)
