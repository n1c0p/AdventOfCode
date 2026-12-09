# Giorno 9 – Peaceful Parlor

## Il problema

L'input è una griglia che rappresenta una scheda madre danneggiata. Ogni casella è un ostacolo (`#`), una pista intatta (`|`, `-`, `F`, `7`, `L`, `J`) o una pista danneggiata di forma sconosciuta (`.`). Ogni pista si collega in **esattamente due** direzioni.

Il tempo di stampa di una pista è il costo base della forma (`|` 2, `-` 3, `F` 5, `7` 7, `L` 11, `J` 13) moltiplicato per il fattore di posizione `1 + riga + 1000 × colonna` (indici da 0).

- **Parte 1:** dedurre le forme che si possono ricavare con certezza e sommare i tempi delle piste note.
- **Parte 2:** completare **tutte** le piste in modo che formino un unico anello chiuso, e sommare i tempi.

L'input vero è 140 × 140: 608 ostacoli, 5767 piste intatte e 13.225 danneggiate.

## Il modello: lati tra caselle

Invece di ragionare sulle forme, conviene ragionare sui **lati** tra caselle vicine: ogni lato è collegato (`True`) o no (`False`). Una forma è solo l'elenco delle sue due direzioni collegate (`F` = giù + destra).

Lo stesso lato è visto da due caselle, quindi deve avere un nome unico:

- parte 1: `edge_key` lo chiama `("h", r, c)` (tra `(r, c)` e `(r, c+1)`) o `("v", r, c)` (tra `(r, c)` e `(r+1, c)`);
- parte 2: la coppia delle due caselle, con la minore per prima.

Lati sicuramente `False`: quelli verso il bordo della scheda e quelli verso un ostacolo.

## Parte 1: escludere le forme impossibili

1. Le piste intatte e gli ostacoli fissano i loro 4 lati.
2. Ogni casella danneggiata parte con tutte e 6 le forme possibili.
3. Si ripete finché un giro non cambia nulla:
   - si scartano le forme che contraddicono un lato già noto;
   - se tutte le forme rimaste concordano su una direzione, quel lato diventa noto. Es. restano `{F, 7}`: entrambe vanno giù e nessuna va su, quindi giù = `True` e su = `False` anche senza sapere quale delle due sia.
4. Le caselle rimaste con una sola forma sono dedotte.

Sull'input vero si deducono 11.139 caselle danneggiate su 13.225. Lo script si ferma con un `assert` se due regole danno valori diversi allo stesso lato.

## Parte 2: un unico anello

Ora ogni casella non ostacolo è una pista. Partendo dalle forme della parte 1 (ne mancano 2086), si applicano due regole:

1. **Esattamente due collegamenti.** Per ogni casella:
   - se ha già 2 lati `True`, gli altri lati sconosciuti sono `False`;
   - se lati `True` + lati sconosciuti = 2, quelli sconosciuti sono tutti `True`.
2. **Niente anelli prematuri.** Per ogni tratto di pista si tengono le due estremità in `other_end` (`other_end[A] = C` per il tratto `A-B-C`). Quando si aggiunge un lato `True` si uniscono i due tratti; se le nuove estremità sono vicine, il lato tra loro chiuderebbe un anello che non passa per tutte le caselle, quindi è `False`. Chiudere l'anello è permesso solo con l'ultimo lato, quando i lati `True` sono tanti quante le caselle.

```python
end_a = other_end.pop(a, a)
end_b = other_end.pop(b, b)
if end_a == b:            # a e b erano le estremità dello stesso tratto
    assert true_edges == n
...
other_end[end_a] = end_b
other_end[end_b] = end_a
```

Le caselle da ricontrollare finiscono in una coda: ogni volta che un lato viene deciso, le sue due caselle ci tornano.

Sull'input vero queste due regole **decidono ogni lato senza tentativi**. Prima di scrivere `pt2.py` l'ho verificato con un prototipo che sapeva anche provare un lato e tornare indietro (backtracking): non ne ha mai avuto bisogno. Lo script quindi fa solo la deduzione e alla fine controlla con un `assert` che ogni casella abbia 2 collegamenti e che i lati `True` siano esattamente quante le caselle.

Infine dai lati si ricavano le forme (direzioni `True` → forma) e si sommano i tempi come nella parte 1. Ognuna delle due parti gira in circa un secondo.

`pt2.py` importa `deduce`, `parse`, `SHAPES`, `COST` e `STEP` da `pt1.py`, la cui stampa è protetta da `if __name__ == "__main__"`.

## Verifica

- Parte 1: `assert` sui tre esempi del testo (`290521`, `50104`, `1853455`).
- Parte 2: `assert` sui due esempi del testo (`662985`, `2663193`).
- Sull'input vero, seguendo le piste dalla prima casella si torna al punto di partenza dopo 18.992 caselle, cioè tutte quelle non ostacolo; le piste intatte dell'input sono tutte rispettate.

## Risultati

- Parte 1: `7937823281`
- Parte 2: `8778441737`
