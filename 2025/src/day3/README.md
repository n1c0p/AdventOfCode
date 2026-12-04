# Spiegazione dello Script

Ogni riga dell'input è un "banco" di batterie, una cifra per batteria. Da ogni banco si accendono alcune batterie e il numero formato dalle loro cifre, nell'ordine originale, è lo "shock" del banco. La risposta è la somma degli shock massimi di tutti i banchi.

## Lettura dei Dati

`utils.read_input(3, map_fn, False)` restituisce una stringa di cifre per ogni riga.

### Parte 1: Due Batterie

Si scelgono **2** batterie. Per ogni posizione `i`, la cifra in `i` fa da decina e la cifra massima alla sua destra fa da unità; `max_shock` tiene il massimo:

```python
for i in range(len(line) - 1):
    first = int(line[i])
    second = max(int(c) for c in line[i + 1:])
    shock = first * 10 + second
```

Complessità O(n²) per riga, sufficiente per righe brevi.

### Parte 2: Dodici Batterie

Si scelgono **12** batterie. Provare tutte le combinazioni è impossibile, quindi `best_subsequence_of_length` usa un algoritmo **greedy**: a ogni passo prende la cifra più grande possibile lasciando abbastanza cifre a destra per completare la sequenza.

```python
while take > 0:
    end = line_length - take
    best_digit = max(line[start:end+1])
    pos = line.index(best_digit, start, end + 1)
    result.append(best_digit)
    take -= 1
    start = pos + 1
```

- La finestra `line[start:end+1]` contiene solo le posizioni da cui si può ancora completare la sequenza.
- `line.index(...)` prende la **prima** occorrenza della cifra massima, così restano più cifre disponibili per i passi successivi.

Il greedy è corretto perché, a parità di lunghezza, un numero è più grande se lo è la sua cifra più a sinistra. Lo stesso algoritmo con `number_to_take = 2` risolverebbe anche la parte 1.
