# Giorno 7 – Lava Flows

## Il problema

L'input è un elenco di istruzioni che descrivono posizioni 2D con nomi in maiuscolo, in tre forme:

| Istruzione | Significato |
|------------|-------------|
| `X is at 123,456` | `X` è in `(123, 456)` |
| `Y is -2,+8 from X` | `Y` è `X` spostata di `(-2, +8)` |
| `Z is between X and Y` | `Z` è esattamente a metà tra `X` e `Y` |

- **Parte 1:** trovare le coordinate di `SHOVEL`.
- **Parte 2:** trovare le coordinate di `X` (il barile è sepolto "sotto una gigantesca X").

## L'input

781 righe, 577 nomi definiti, con due particolarità:

- **Definizioni multiple:** 178 nomi compaiono 2 volte e 13 ne compaiono 3 (es. `BBC is +351,-269 from WFD` e `BBC is +351,-269 from DTFSQM`). Le definizioni calcolabili sono tutte coerenti tra loro.
- **Istruzioni "rumore":** molte dipendono da nomi mai definiti (come `G is +0,-0 from H` nell'esempio) o si richiamano a vicenda in ciclo.

`parse` usa tre espressioni regolari e trasforma ogni riga in `(nome, tipo, argomenti)`; una riga in un formato diverso fa fermare lo script.

## Parte 1: propagazione

`locate` parte da un dizionario vuoto di posizioni note e ripassa tutte le regole:

- `at` dà subito la posizione;
- `from` si calcola quando la posizione di partenza è nota;
- `between` si calcola quando sono note entrambe le estremità.

Si ripete finché un giro non aggiunge posizioni nuove (punto fisso). Le regole che non si possono risolvere restano senza risultato e vengono ignorate. Si risolvono 240 posizioni, tra cui `SHOVEL`.

Due controlli:

- se due definizioni dello stesso nome danno posizioni diverse, `assert`;
- il punto medio deve essere intero (somme pari), altrimenti `assert`.

## Parte 2: sistema lineare

Nell'input c'è proprio una posizione chiamata `X`:

```
X is -206,-57 from QGKM
QGKM is between JWJGRS and GQ
```

La propagazione della parte 1 non la trova: per calcolare `QGKM` servono posizioni che non si ricavano andando avanti dalle coordinate note. Le stesse istruzioni, però, sono **equazioni lineari**, e risolte tutte insieme determinano molte più posizioni:

| Istruzione | Equazione |
|------------|-----------|
| `P is at x,y` | `P = (x, y)` |
| `P is dx,dy from Q` | `P - Q = (dx, dy)` |
| `P is between A and B` | `2P - A - B = 0` |

x e y hanno gli stessi coefficienti, quindi si risolvono insieme: ogni equazione porta una coppia di costanti.

### Eliminazione esatta

`solve` fa un'eliminazione di Gauss-Jordan su un sistema **sparso** (ogni equazione ha al massimo 3 variabili), con `Fraction` per avere risultati esatti:

1. Per ogni equazione si sostituiscono le variabili già risolte (i pivot).
2. Se non resta nessuna variabile, l'equazione deve ridursi a `0 = 0`: altrimenti le istruzioni sono incoerenti (`assert`).
3. Altrimenti si sceglie come pivot la variabile **meno usata** nelle equazioni già ridotte, per limitare il riempimento, e si normalizza il suo coefficiente a 1.
4. Il nuovo pivot viene eliminato dalle equazioni ridotte che lo contengono; il dizionario `uses` (variabile → pivot che la usano) evita di scorrerle tutte.

Alla fine una variabile è **determinata** se la sua equazione contiene solo lei: il suo valore è la costante. Se l'equazione contiene ancora altre variabili libere, la posizione non è fissata dalle istruzioni.

Il sistema ha 877 nomi (compresi quelli citati ma mai definiti) e 781 equazioni, tutte indipendenti. Le posizioni determinate sono 620, contro le 240 della parte 1. Gira in circa 0,05 s.

`pt2.py` importa `parse` ed `EXAMPLE` da `pt1.py`, la cui stampa è protetta da `if __name__ == "__main__"`.

## Verifica

- Parte 1: `assert` sull'esempio (`SHOVEL` in `10185,13797`).
- Parte 2: `assert` sull'esempio (il sistema completo ritrova la stessa `SHOVEL`).
- Sull'input vero le 240 posizioni della parte 1 coincidono con quelle del sistema lineare.
- Controllo incrociato fatto in esplorazione con `numpy.linalg.lstsq`: stessa `X`, e la `X` è ortogonale allo spazio nullo, quindi determinata in modo univoco.

## Risultati

- Parte 1: `14770,18422`
- Parte 2: `10783,16349`
