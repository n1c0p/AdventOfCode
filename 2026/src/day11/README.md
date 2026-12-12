# Giorno 11 – Sprawling Warehouse

## Il problema

L'input è un programma per un computer con un solo registro, l'accumulatore `acc`. Ci sono due istruzioni, ognuna con una condizione facoltativa:

| Istruzione | Effetto |
|------------|---------|
| `acc = acc + X` | aggiunge `X` all'accumulatore |
| `acc = X - acc` | sostituisce l'accumulatore con `X - acc` |
| `... if acc < Y` / `... if acc > Y` | l'istruzione si esegue solo se la condizione è vera |

Le istruzioni si eseguono una volta sola, dall'alto verso il basso.

- **Parte 1:** partendo da `acc = 2026`, qual è il valore finale?
- **Parte 2:** il programma va letto al contrario: quanti valori iniziali (interi qualsiasi, anche negativi) portano al valore finale `2026`?

L'input vero ha 172 istruzioni, 89 delle quali con condizione; alcuni numeri superano 10¹⁴.

## Parte 1: interprete

`parse` scompone ogni riga con un'espressione regolare:

```
acc = (?:acc \+ (-?\d+)|(-?\d+) - acc)(?: if acc ([<>]) (-?\d+))?
```

- `(?:A|B)` sceglie tra le due forme di istruzione; il numero finisce nel gruppo 1 (`acc + X`) o nel gruppo 2 (`X - acc`);
- `(?: if ...)?` è la condizione facoltativa: operatore nel gruppo 3, `Y` nel gruppo 4;
- `\+` è il `+` letterale: senza `\` vorrebbe dire "una o più volte".

`m.groups()` restituisce i 4 gruppi, con `None` per quelli assenti. Una riga in un formato diverso fa fermare lo script con un errore.

`run` esegue le istruzioni in ordine e salta quelle con la condizione falsa. Gli interi di Python non hanno limiti di grandezza, quindi i numeri enormi dell'input non danno problemi.

## Parte 2: contare invece di elencare

### Perché non si possono elencare le soluzioni

Il primo tentativo ripercorreva il programma all'indietro da `2026`, tenendo l'insieme di tutti i valori possibili prima di ogni istruzione. Una condizione può raddoppiare i candidati (il valore può venire sia dalla parte eseguita sia da quella saltata), e le soluzioni sono circa 2·10¹⁴: il processo ha esaurito la memoria.

### Funzione conteggio a gradini

Si va invece **in avanti** e si tiene, dopo ogni istruzione:

```
count(v) = quanti valori iniziali portano l'accumulatore a v
```

All'inizio `count(v) = 1` per ogni intero. Ogni istruzione sposta (`acc + X`) o ribalta (`X - acc`) i valori, sempre con pendenza ±1, quindi `count` resta **costante a tratti**. Si rappresenta come lista di intervalli `(inizio, fine, conteggio)`, partendo da `(-inf, inf, 1)`:

1. `split` taglia ogni intervallo nella parte dove la condizione è vera e in quella dove è falsa. Es. `[90, 120]` con `if acc < 100` → `[90, 99]` eseguita, `[100, 120]` saltata.
2. La parte eseguita si sposta (`[90, 99] + 10 → [100, 109]`) o si ribalta, scambiando gli estremi (`93 - [10, 20] → [73, 83]`); quella saltata resta dov'è.
3. `normalize` somma i conteggi dove gli intervalli si sovrappongono, con la tecnica degli eventi: `+c` all'inizio di un intervallo, `-c` subito dopo la fine; scorrendo i punti in ordine, la somma corrente è il conteggio del tratto. I tratti vicini con lo stesso conteggio vengono uniti.

```
(0, 9, 1) e (5, 14, 2)  ->  (0, 4, 1), (5, 9, 3), (10, 14, 2)
```

`math.inf` funziona negli estremi perché `-inf < qualsiasi intero < inf` e `inf + 1 == inf`.

Alla fine la risposta è il conteggio dell'intervallo che contiene `2026`. Gli intervalli restano al massimo 123 anche se i conteggi diventano enormi, e lo script gira in meno di un decimo di secondo.

`pt2.py` importa `parse`, `run` ed `EXAMPLE` da `pt1.py`, la cui stampa è protetta da `if __name__ == "__main__"`.

## Verifica

- Parte 1: `assert` sugli esempi del testo (`11 → 85`, `90 → 100`, `100 → 100`) e sul programma d'esempio (`2026 → 3545`).
- Parte 2: `assert` sull'esempio (`40` posizioni) e confronto con la forza bruta: il programma d'esempio eseguito su tutti gli ID da −20.000 a 20.000 dà gli stessi conteggi su circa 190 valori finali diversi.

## Risultati

- Parte 1: `7647170`
- Parte 2: `210288458120528`
