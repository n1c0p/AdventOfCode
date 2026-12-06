# Giorno 6 – Obscured Airfield

## Il problema

Le luci della pista formano una griglia quadrata, ma l'input le descrive solo come collegamenti: `5-7,6,2` dice che la luce `5` è collegata con cavi a `7`, `6` e `2`. I collegamenti valgono in entrambe le direzioni e ogni luce è collegata solo alle vicine in orizzontale e in verticale.

- **Parte 1:** trovare l'ID della luce esattamente al centro della griglia.
- **Parte 2:** orientare la griglia in modo che le luci `1`, `2` e `3` cadano su coordinate date, e trovare le coordinate della luce `2026`.

## Il grafo

`parse` costruisce un dizionario `{luce: set di luci collegate}`, aggiungendo ogni collegamento in **entrambe** le direzioni. Così compaiono anche le luci che non hanno una riga propria: nell'esempio `4` e `2` compaiono solo a destra del trattino.

L'input vero ha 1681 luci (griglia 41×41) e 3280 collegamenti (2 × 41 × 40), e si riconoscono le posizioni dal numero di collegamenti:

| Collegamenti | Posizione | Quante |
|--------------|-----------|--------|
| 2 | angolo | 4 |
| 3 | bordo | 156 |
| 4 | interno | 1521 |

`distances` è una BFS: restituisce quanti cavi separano una luce da tutte le altre. In una griglia questa è la **distanza di Manhattan** tra le due posizioni.

## Parte 1: il centro

In una griglia di lato `n` (dispari) il centro dista esattamente `n - 1` passi da **tutti e quattro** gli angoli. Qualsiasi altra luce è più vicina ad almeno un angolo e più lontana da quello opposto.

1. Gli angoli sono le luci con 2 soli collegamenti.
2. Una BFS da ciascun angolo.
3. Il centro è l'unica luce con distanza `n - 1` (qui `40`) da tutti e quattro.

```python
(middle,) = [node for node in graph if all(d[node] == half for d in from_corners)]
```

L'unpacking `(middle,) = ...` fallisce se le luci trovate non sono esattamente una, quindi fa anche da controllo. Prima ci sono altri `assert`: la griglia deve essere quadrata con lato dispari e gli angoli devono essere 4.

## Parte 2: orientare la griglia

### Coordinate locali

`grid_coords` assegna a ogni luce una posizione `(x, y)` in un sistema di riferimento qualsiasi. Si mette un angolo A in `(0, 0)` e un angolo adiacente B in `(s, 0)`, con `s = n - 1`. Per una luce in `(x, y)`:

```
dA = x + y
dB = (s - x) + y
```

Risolvendo il sistema:

```
x = (dA - dB + s) / 2
y = (dA + dB - s) / 2
```

Bastano due BFS, una da A e una da B. B si trova come l'angolo a distanza `s` da A (quello opposto è a `2s`).

### Le 8 simmetrie

La griglia vera è quella locale ruotata, eventualmente ribaltata e poi spostata. Le combinazioni di rotazione e ribaltamento sono 8 (le simmetrie del quadrato) e `place` le prova tutte:

1. applica la simmetria alla posizione locale della luce `1`;
2. ricava lo spostamento che la porta sulle coordinate richieste;
3. verifica che, con la stessa simmetria e lo stesso spostamento, anche le luci `2` e `3` finiscano al posto giusto.

```python
if all(moved(node) == point for node, point in anchors.items()):
    solutions.add(moved(target))
(result,) = solutions
```

Con tre luci di riferimento non allineate esiste un solo orientamento valido; anche qui l'unpacking lo verifica.

`pt2.py` importa `parse`, `distances` ed `EXAMPLE` da `pt1.py`, la cui stampa è protetta da `if __name__ == "__main__"`.

## Verifica

- Parte 1: `assert` sull'esempio (centro `6`).
- Parte 2: `assert` sull'esempio (luce `7` in `12,22`).
- Sull'input vero le coordinate locali sono tutte distinte e ogni cavo collega luci a distanza 1, quindi formano davvero una griglia.

## Risultati

- Parte 1: `1552`
- Parte 2: `28,53`
