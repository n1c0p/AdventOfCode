# Spiegazione dello Script

Lo script simula una manopola numerata da `0` a `99` che parte da `50` e ruota secondo una lista di istruzioni come `L68` o `R48` (direzione + numero di scatti). La password è il numero di volte in cui la manopola passa per `0`.

## Lettura dei Dati

`utils.read_input(1, map_fn, False)` restituisce una riga per rotazione. Per ogni riga:

- `line[0]` è la direzione: `L` diventa `step = -1`, `R` diventa `step = 1`;
- `int(line[1:])` è il numero di scatti.

### Parte 1: Fine della Rotazione

Conta solo le volte in cui la manopola **si ferma** su `0` alla fine di una rotazione. La nuova posizione si ottiene con l'aritmetica modulare:

```python
dial = (start + step * amount) % 100
if dial == 0:
    zeros += 1
```

### Parte 2: Ogni Scatto

Ora conta ogni scatto che porta la manopola su `0`, anche a metà rotazione. Invece di simulare uno scatto alla volta (lento con rotazioni come `R1000`), si calcola il primo scatto `k` che tocca lo zero risolvendo:

```
start + step * k ≡ 0  (mod 100)   =>   k = -start * step⁻¹ (mod 100)
```

```python
k_first = (-start * pow(step, -1, 100)) % 100
if k_first == 0:
    k_first = 100
```

- `pow(step, -1, 100)` è l'inverso modulare di `step` (con `±1` vale `±1`).
- Se `k_first` è `0` la manopola è già su zero: il prossimo passaggio valido è dopo 100 scatti.

Da lì la manopola ripassa su zero ogni 100 scatti, quindi i passaggi in una rotazione sono:

```python
zeros += 0 if k_first > amount else 1 + (amount - k_first) // 100
```

Costo O(1) per rotazione, indipendente dal numero di scatti.
