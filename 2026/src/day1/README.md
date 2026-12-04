# Giorno 1 – Dusty Shed

## Il problema

L'input è una lista di ID numerici, uno per riga. Ogni ID compare più volte.

- **Parte 1:** trovare i 3 ID **più** frequenti e moltiplicarli.
- **Parte 2:** trovare i 3 ID **meno** frequenti e moltiplicarli.

## Approccio

Entrambe le parti si riducono a un conteggio delle occorrenze, ordinato per frequenza.

1. **Lettura:** `read_input(__file__).split()` divide il file su spazi e a capo, così le righe vuote finali vengono ignorate. Ogni token diventa un `int`.
2. **Conteggio:** `collections.Counter(ids)` crea il dizionario `{ID: occorrenze}` in un solo passaggio (O(n)).
3. **Ordinamento:** `Counter.most_common()` restituisce le coppie `(ID, conteggio)` dalla più alla meno frequente.
4. **Prodotto:** `math.prod` moltiplica gli ID selezionati.

| Parte | Selezione | Esempio |
|-------|-----------|---------|
| 1 | `most_common(3)`, cioè i primi 3 | 57 · 43 · 76 = **186276** |
| 2 | `most_common()[-3:]`, cioè gli ultimi 3 | 78 · 45 · 55 = **193050** |

Conteggi dell'esempio: 57→6, 43→5, 76→4, 78→3, 45→2, 55→1.

## Attenzione: pareggi

Se due ID hanno lo stesso conteggio proprio al confine (il 3° e il 4° in classifica), la scelta è ambigua: `most_common` li ordina per primo inserimento, non per valore. `pt2.py` controlla questo caso e stampa un avviso. Con l'input reale il caso non si presenta.

## Complessità

- Tempo: O(n + k log k), con n = numero di righe e k = numero di ID distinti.
- Memoria: O(k).

## Risultati

- Parte 1: `289762200`
- Parte 2: `67156852`
