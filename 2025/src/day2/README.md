# Spiegazione dello Script

L'input è una sola riga di intervalli di ID separati da virgole (es. `11-22,95-115`). Bisogna sommare gli ID "non validi" contenuti negli intervalli.

## Lettura dei Dati

`utils.read_input(2, str, False)` restituisce una lista con una sola stringa. Gli intervalli si ottengono con `split(",")` e poi `split("-")`.

### Parte 1: Due Metà Identiche

Un ID non è valido se è formato da una sequenza di cifre ripetuta **esattamente due volte** (es. `55`, `6464`, `123123`). La funzione `is_invalid_id` controlla:

1. la lunghezza della stringa è pari;
2. la prima metà è uguale alla seconda.

```python
s = str(n)
if len(s) % 2 != 0:
    return False
mid = len(s) // 2
return s[:mid] == s[mid:]
```

`part_1` scorre ogni numero di ogni intervallo e somma quelli non validi. Funziona perché gli intervalli dell'input sono abbastanza piccoli.

### Parte 2: Ripetizioni Multiple

Ora un ID non è valido se è una sequenza ripetuta **almeno due volte** (es. `111`, `1212`, `123123123`). Scorrere tutti i numeri degli intervalli sarebbe lento, quindi lo script ribalta l'approccio: **genera** tutti gli ID ripetuti possibili e tiene solo quelli che cadono negli intervalli.

`generate_repeated_ids(max_digits)`:

- per ogni lunghezza totale da 2 a `max_digits`;
- per ogni lunghezza di sequenza `seq_len` che divide la lunghezza totale (almeno 2 ripetizioni);
- per ogni sequenza senza zeri iniziali, costruisce `int(s * repeats)`.

Il risultato è un `set`, così un numero come `1111` (che è `1`×4 ma anche `11`×2) compare una volta sola.

```python
max_digits = len(str(max(b for _, b in intervals)))
all_invalid = generate_repeated_ids(max_digits)
res = [id for a, b in intervals for id in all_invalid if a <= id <= b]
```

`max_digits` è il numero di cifre dell'estremo più grande, quindi si generano solo i numeri che possono stare negli intervalli.
