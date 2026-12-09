# Giorno 5, parte 1: il microonde di lusso.
#
# L'input è una riga con i pulsanti tra parentesi quadre, separati da spazi:
#   [9] [*9] [/2] [1->9] [oct] [bksp]
# Lo schermo parte da 0. Ogni pulsante trasforma il valore mostrato:
#   [A]     accoda A (se il valore è 0, lo sostituisce)    [*A] moltiplica per A
#   [/A]    divide per A arrotondando per difetto          [A->B] sostituisce le cifre A con B
#   [oct]   scrive il valore in base 8                     [bksp] cancella l'ultima cifra
# Si cercano tutti i valori ottenibili con al massimo tre pressioni e se ne stampa la somma.

# read_input(__file__) legge input.txt dalla stessa cartella di questo script
# (con example=True legge input_example.txt). Sta in 2026/src/aoc_2026/reader.py.
from aoc_2026.reader import read_input


def press(button: str, value: int) -> int:
    """Applica un pulsante (senza parentesi quadre) al valore mostrato sullo schermo."""
    # Ogni if gestisce un tipo di pulsante e fa subito return,
    # quindi i controlli successivi vengono raggiunti solo se i precedenti non valgono.
    if button == "oct":
        # oct(n) restituisce la stringa ottale con il prefisso "0o";
        # [2:] toglie i primi due caratteri e int(...) rilegge le cifre come numero decimale.
        return int(oct(value)[2:])  # oct(123) -> "0o173" -> 173
    if button == "bksp":
        # // è la divisione intera (arrotonda per difetto): 26 // 10 = 2, 7 // 10 = 0.
        return value // 10  # toglie l'ultima cifra; una cifra sola diventa 0
    # button[0] è il primo carattere, button[1:] tutto il resto: "*11" -> "*" e "11".
    if button[0] == "*":
        return value * int(button[1:])
    if button[0] == "/":
        return value // int(button[1:])
    # "x in stringa" controlla se "x" compare nella stringa.
    if "->" in button:
        # "1->9".split("->") -> ["1", "9"]; i due elementi finiscono in a e b (spacchettamento).
        a, b = button.split("->")
        # Converto il numero in stringa per sostituire le cifre, poi torno a intero:
        # 101 -> "101" -> "909" -> 909. Con 0 e "0->8": "0" -> "8" -> 8.
        return int(str(value).replace(a, b))
    # [A]: accoda A, ma uno 0 iniziale viene sostituito
    # Espressione condizionale "x if condizione else y".
    # f"{value}{button}" è una f-string: inserisce i valori tra graffe nel testo,
    # quindi con value=9 e button="9" ottengo "99" e poi il numero 99.
    return int(button) if value == 0 else int(f"{value}{button}")


def reachable(buttons: list[str], presses: int = 3) -> set[int]:
    """Tutti i valori ottenibili da 0 con al massimo `presses` pressioni (BFS a livelli)."""
    # seen: tutti i valori trovati finora; frontier: i valori ottenuti all'ultimo livello.
    # Assegnamento multiplo: entrambi partono dall'insieme {0}. È sicuro perché sotto
    # non li modifico mai "sul posto", ma ci assegno sempre un insieme nuovo.
    seen = frontier = {0}
    # "_" è il nome convenzionale per una variabile del ciclo che non viene usata.
    for _ in range(presses):
        # Comprensione di insieme con due for: per ogni valore v della frontiera e per ogni
        # pulsante b calcolo press(b, v). L'insieme elimina da solo i duplicati.
        # Esempio con l'input di esempio, primo livello da {0}: {9, 0, 0, 0, 0, 0} = {0, 9}.
        frontier = {press(b, v) for v in frontier for b in buttons}
        # "|" è l'unione di insiemi: aggiungo i nuovi valori a quelli già visti.
        seen = seen | frontier
    return seen


def parse(text: str) -> list[str]:
    # .strip("[]") toglie i caratteri "[" e "]" all'inizio e alla fine di ogni pezzo.
    # "[9] [*9] [1->9]" -> ["9", "*9", "1->9"]
    return [token.strip("[]") for token in text.split()]


# Controlli sugli esempi del testo: vengono eseguiti ogni volta che il file viene
# caricato, anche quando pt2.py lo importa.
EXAMPLE = "[9] [*9] [/2] [1->9] [oct] [bksp]"
# Ogni pulsante, provato sui valori mostrati nel testo del puzzle.
assert press("*11", 123) == 1353 and press("/7", 118) == 16 and press("1->8", 101) == 808
assert press("0->8", 0) == 8 and press("oct", 173) == 255 and press("bksp", 26) == 2
# La somma dei valori raggiungibili nell'esempio è 4268.
assert sum(reachable(parse(EXAMPLE))) == 4268

# Questo blocco gira solo quando lo script viene eseguito direttamente
# (uv run python 2026/src/day5/pt1.py), non quando pt2.py fa `from pt1 import ...`.
if __name__ == "__main__":
    print(sum(reachable(parse(read_input(__file__)))))
