# Giorno 4, parte 1: il numero minimo di istruzioni per ristampare ogni codice a barre.
#
# L'input ha un codice a barre per riga; ogni carattere è un colore
# (r, o, y, g, b, v) oppure "?" se il colore è illeggibile:
#   rgbrgbrgbr   -> basta ripetere "rgb": servono 3 istruzioni
#   ?rv          -> basta ripetere "vr" (produce "vrv"): servono 2 istruzioni
#   ???          -> qualsiasi colore va bene: serve 1 istruzione
# La stampante ripete le istruzioni all'infinito e taglia alla lunghezza giusta,
# quindi la risposta per un codice è il suo "periodo" più corto compatibile con i colori noti.
# Il risultato è la somma su tutte le righe.

# read_input(__file__) legge input.txt dalla stessa cartella di questo script
# (con example=True legge input_example.txt). Sta in 2026/src/aoc_2026/reader.py.
from aoc_2026.reader import read_input


def fits(code: str, p: int) -> bool:
    # Un periodo p funziona se la stampante, ripetendo p istruzioni, può riprodurre il codice.
    # Con periodo p, le posizioni i, i+p, i+2p, ... sono stampate dalla stessa istruzione,
    # quindi devono avere tutte lo stesso colore (i "?" vanno bene con qualsiasi colore).
    #
    # code[i::p] è uno slice con passo: parte dall'indice i e prende un carattere ogni p.
    # Esempio con code = "o??v???y" e p = 5:
    #   i=0 -> code[0::5] = "o?"   i=1 -> "?y"   i=2 -> "?"   i=3 -> "v"   i=4 -> "?"
    # set(...) tiene i caratteri distinti: set("o?") = {"o", "?"}.
    # La differenza fra insiemi "- {'?'}" toglie il punto interrogativo: {"o"}.
    # Se restano al massimo 1 colore, quel gruppo di posizioni è compatibile.
    #
    # all(...) restituisce True solo se la condizione vale per OGNI i in range(p);
    # si ferma al primo False senza controllare il resto.
    return all(len(set(code[i::p]) - {"?"}) <= 1 for i in range(p))


def min_period(code: str) -> int:
    # Prova i periodi 1, 2, 3, ... e restituisce il primo che funziona.
    # (p for ... if ...) è un generatore: produce i valori uno alla volta, solo quando servono.
    # next(...) prende il primo valore prodotto e si ferma, quindi i periodi più grandi
    # non vengono nemmeno provati. Il periodo len(code) funziona sempre (ogni posizione
    # ha la sua istruzione), quindi next trova sempre qualcosa.
    # ponytail: prova tutti i periodi, O(n²) nel caso peggiore; regge anche la stringa unica
    # della parte 2 (~20k caratteri, ~0.5 s) perché i periodi sbagliati falliscono presto
    return next(p for p in range(1, len(code) + 1) if fits(code, p))


# Controlli sugli esempi del testo: dizionario {codice: risposta attesa}.
# Vengono eseguiti ogni volta che il file viene caricato, anche quando pt2.py lo importa.
EXAMPLE = {"rgbrgbrgbr": 3, "?rv": 2, "o??v???y": 5, "??bg?v??": 4, "??b?????": 1, "???": 1}
# .items() restituisce le coppie (chiave, valore); il for le spacchetta in code ed expected.
for code, expected in EXAMPLE.items():
    # Se il confronto è falso, assert ferma lo script con un AssertionError e mostra
    # il secondo argomento, la tupla (codice, risultato ottenuto), utile per capire cosa è andato storto.
    assert min_period(code) == expected, (code, min_period(code))

# Questo blocco gira solo quando lo script viene eseguito direttamente
# (uv run python 2026/src/day4/pt1.py), non quando pt2.py fa `from pt1 import ...`.
if __name__ == "__main__":
    # .split() senza argomenti divide il testo su spazi e a capo: ottengo la lista dei codici.
    # sum(... for line in ...) somma il periodo minimo di ogni codice.
    print(sum(min_period(line) for line in read_input(__file__).split()))
