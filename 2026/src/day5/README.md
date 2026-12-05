# Giorno 5 – Rhythmic Factory

## Il problema

Un microonde "di lusso" parte con lo schermo a `0` e ha pulsanti insoliti: accodare cifre, moltiplicare, dividere, sostituire cifre, convertire in ottale, cancellare l'ultima cifra. L'input è la lista dei pulsanti disponibili. Bisogna sommare tutti i numeri **distinti** che si possono ottenere.

- **Parte 1:** con al massimo 3 pressioni.
- **Parte 2:** con un numero qualsiasi di pressioni, ma lo schermo mostra al massimo 4 cifre: un pulsante che supererebbe `9999` non fa nulla.

## Un pulsante alla volta

`parse` toglie le parentesi quadre (`"[1->9]"` → `"1->9"`). `press(button, value)` applica un pulsante al valore corrente:

| Pulsante | Operazione | Esempio |
|----------|------------|---------|
| `[A]` | `int(f"{value}{A}")`, ma `0` diventa `A` | `33` → `[3]` → `333` |
| `[*A]` | `value * A` | `123` → `[*11]` → `1353` |
| `[/A]` | `value // A` (arrotonda per difetto) | `118` → `[/7]` → `16` |
| `[A->B]` | `int(str(value).replace(A, B))` | `101` → `[1->8]` → `808` |
| `[oct]` | `int(oct(value)[2:])` | `123` → `[oct]` → `173` |
| `[bksp]` | `value // 10` | `26` → `[bksp]` → `2` |

Due dettagli:

- `[bksp]` con `// 10` copre anche il caso di una cifra sola, che diventa `0`.
- `[oct]` usa le cifre ottali come se fossero decimali: `oct(123)` è `"0o173"` e diventa il numero `173`.

## Parte 1: BFS a livelli

Si parte dall'insieme `{0}`. A ogni pressione si applicano tutti i pulsanti a tutti i valori del livello precedente:

```python
seen = frontier = {0}
for _ in range(presses):
    frontier = {press(b, v) for v in frontier for b in buttons}
    seen = seen | frontier
```

`seen` accumula i valori di tutti i livelli, perché vale qualsiasi numero raggiunto con **al massimo** tre pressioni (anche `0`, senza pressioni). Essendo un `set`, ogni numero viene contato una volta sola. Con 9 pulsanti e 3 livelli i valori da calcolare sono al massimo 9 + 81 + 729.

## Parte 2: punto fisso

Senza limite di pressioni si continua finché non compaiono valori nuovi. Il limite delle quattro cifre rende lo spazio finito: al massimo 10.000 valori (`0`…`9999`), quindi la ricerca termina sempre.

```python
frontier = {n for v in frontier for b in buttons if (n := press(b, v)) <= LIMIT} - seen
```

- Un pulsante che supererebbe `9999` lascia il valore invariato. Quel valore è già in `seen`, quindi basta **scartare** il risultato.
- `- seen` toglie i valori già visti: nel livello successivo si espandono solo i nuovi, e quando non ce ne sono più il ciclo finisce.

Ogni valore viene espanso una volta sola, quindi il costo è al massimo 10.000 × numero di pulsanti. Gira in pochi centesimi di secondo.

`pt2.py` importa `press`, `parse` ed `EXAMPLE` da `pt1.py`, la cui stampa è protetta da `if __name__ == "__main__"`.

## Verifica

- Parte 1: `assert` sugli esempi di ogni pulsante dal testo e sulla somma dell'esempio (`4268`). I 22 numeri raggiungibili coincidono con l'elenco del puzzle.
- Parte 2: `assert` sulla somma dell'esempio (`35332647`).

## Risultati

- Parte 1: `27059`
- Parte 2: `41879145`
