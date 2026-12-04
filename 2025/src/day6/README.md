# Spiegazione dello Script

L'input è un foglio di esercizi scritto in colonne: ogni problema è una colonna di numeri con l'operatore (`+` o `*`) nell'ultima riga. La risposta è la somma dei risultati di tutti i problemi. Le due parti leggono lo stesso foglio in modo diverso.

### Parte 1: Lettura per Righe

`map_fn` divide ogni riga sugli spazi, quindi ogni riga diventa una lista di token e l'i-esimo token di ogni riga appartiene all'i-esimo problema.

- Tutte le righe tranne l'ultima sono i numeri (`problems[:-1]`).
- L'ultima riga contiene gli operatori (`problems[-1]`).

Per ogni operatore si somma o si moltiplica la colonna corrispondente:

```python
if operator == '+':
    result = sum(int(row[i]) for row in list_of_number)
else:
    result = 1
    for row in list_of_number:
        result *= int(row[i])
```

### Parte 2: Lettura per Colonne

Ora i numeri vanno letti **in verticale**, una colonna di caratteri alla volta, da destra a sinistra. Gli spazi contano, quindi l'input si legge grezzo con `utils.read_input_str` invece di `read_input` (che toglierebbe gli spazi).

1. `parse_worksheet` toglie le righe vuote e allunga tutte le righe alla stessa larghezza con `ljust`, così ogni colonna ha un carattere per riga.
2. Si scorrono le colonne da destra a sinistra. Una colonna di soli spazi separa due problemi.
3. Per ogni colonna di un problema si uniscono i caratteri dall'alto in basso: il risultato è un numero (più l'eventuale operatore in fondo, che viene rimosso).
4. L'operatore è l'ultimo carattere dell'ultima colonna letta, `problem[-1][-1]`.

```python
num_str = ''.join(col).strip()
app = num_str.replace('+', '').replace('*', '')
numbers.append(int(app))
```

Infine si applica l'operatore a tutti i numeri del problema e si somma al totale.
