# Giorno 1 (2025): l'entrata segreta, la manopola della cassaforte.
#
# La manopola ha i numeri da 0 a 99 disposti in cerchio e parte da 50.
# Ogni riga dell'input è una rotazione: una lettera (L = sinistra, verso i numeri
# più bassi; R = destra, verso i numeri più alti) seguita da quanti clic girare.
# Esempio di input:
#   L68      -> 68 clic a sinistra
#   R48      -> 48 clic a destra
#   L5       -> 5 clic a sinistra
#
# Parte 1: conta quante volte la manopola si FERMA su 0 alla fine di una rotazione.
# Parte 2: conta quante volte la manopola PASSA o si ferma su 0, clic per clic,
#          anche a metà di una rotazione.

# utils contiene le funzioni di supporto che leggono src/dayN/input.txt dato il
# numero del giorno (con example=True leggono input_example.txt).
# Sta in 2025/src/aoc_2025/utils.py.
from aoc_2025 import utils

# Funzione applicata da utils.read_input a ogni riga letta: qui non serve
# trasformare nulla, quindi restituisce la riga così com'è ("L68" resta "L68").
def map_fn(line):
    return line

def part_1(rotations):
    # Contatore delle volte in cui la manopola si ferma su 0.
    zeros = 0
    # La manopola parte da 50.
    dial = 50
    for line in rotations:
        # line[0] è il primo carattere ("L" o "R").
        # Espressione condizionale (operatore ternario): A if condizione else B.
        # Sinistra = -1 (verso i numeri più bassi), destra = +1.
        step = -1 if line[0] == "L" else 1
        # line[1:] è lo slice dal secondo carattere alla fine: "L68" -> "68" -> 68.
        amount = int(line[1:])
        start = dial  # memorizzo la posizione di partenza della manopola
        # Il modulo % 100 fa "girare in tondo" i numeri, come la manopola.
        # In Python il risultato di % ha lo stesso segno del divisore,
        # quindi è sempre tra 0 e 99 anche se il numero è negativo:
        #   50 - 68 = -18   ->  -18 % 100 = 82
        #   99 + 1  = 100   ->  100 % 100 = 0
        dial = (start + step * amount) % 100

        # La manopola si è fermata su 0: conto una volta.
        if dial == 0:
            zeros += 1
    print("Password part_1:", zeros)

def part_2(rotations):
    zeros = 0
    dial = 50
    for line in rotations:
        # Stessa lettura della parte 1: direzione (+1/-1) e numero di clic.
        step = -1 if line[0] == "L" else 1
        amount = int(line[1:])
        start = dial  # memorizzo la posizione di partenza della manopola
        dial = (start + step * amount) % 100

        # Invece di simulare i clic uno per uno, calcolo con l'aritmetica modulare
        # quanti clic della rotazione fanno arrivare la manopola su 0.
        #
        # Dopo il clic numero k la manopola è in posizione p = (start + step*k) % 100.
        # Voglio contare tutti i k (da 1 ad amount) per cui p = 0.
        # Sono le soluzioni di:
        #   start + step*k ≡ 0 (mod 100)
        # e risolvendo per k:
        #   k ≡ -start * step^-1 (mod 100)
        #
        # pow(step, -1, 100) calcola l'inverso modulare di step, cioè il numero x
        # tale che (step * x) % 100 == 1. Con step = 1 vale 1, con step = -1 vale 99
        # (perché -1 * 99 = -99, e -99 % 100 = 1). In pratica "dividere per step".
        #
        # Esempi:
        #   start=50, R (step=1):  k = -50 * 1  % 100 = 50  -> dopo 50 clic a destra sono su 0
        #   start=5,  L (step=-1): k = -5 * 99  % 100 = 5   -> dopo 5 clic a sinistra sono su 0
        # Quindi il primo clic k che tocca lo 0 è:
        k_first = (-start * pow(step, -1, 100)) % 100

        # k=0 non è un clic valido: conto le posizioni solo DOPO un clic (k>=1).
        # Succede quando si parte già da 0: in quel caso il primo ritorno su 0
        # avviene dopo un giro completo, cioè al clic k=100.
        if k_first == 0:
            k_first = 100

        # Dopo k_first, la manopola ripassa su 0 ogni 100 clic (k_first, k_first+100, ...).
        # - se k_first > amount la rotazione finisce prima di toccare lo 0: 0 volte;
        # - altrimenti 1 volta (al clic k_first) più un passaggio per ogni giro
        #   completo nei clic che restano. // è la divisione intera (arrotonda per difetto).
        # Esempio: k_first=50, amount=268 -> 1 + (268-50)//100 = 1 + 2 = 3 (clic 50, 150, 250).
        zeros += 0 if k_first > amount else 1 + (amount - k_first) // 100
    print("Password part_2:", zeros)

# Questo blocco gira solo quando lo script viene eseguito direttamente
# (uv run python 2025/src/day1/solution.py), non quando viene importato.
if __name__ == "__main__":
    # Legge src/day1/input.txt (False = non l'esempio) applicando map_fn a ogni
    # riga: si ottiene una lista di stringhe come ["L68", "L30", "R48", ...].
    input_rotations = utils.read_input(1, map_fn, False)
    part_1(input_rotations)
    part_2(input_rotations)
