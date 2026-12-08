# Giorno 8 – Word Pass

## Il problema

L'input dà un seme (una breve stringa di lettere), una posizione di inizio (contata da 1) e una lunghezza. Il seme viene esteso passo dopo passo: al passo `n` si prendono le `n` lettere che partono dalla `n`-esima e si aggiungono in fondo **al contrario**. La password sono le lettere della stringa estesa nell'intervallo richiesto.

- **Parte 1:** inizio `1529`, lunghezza 16.
- **Parte 2:** stesso input, ma all'inizio si aggiunge `100000000000000` (10¹⁴).

## Parte 1: costruire la stringa

`parse` legge le tre righe con delle espressioni regolari. `extend` applica i passi finché la stringa non è abbastanza lunga:

```python
while len(s) < size:
    s.extend(reversed(s[n - 1 : 2 * n - 1]))
    n += 1
```

`s[n - 1 : 2 * n - 1]` sono le `n` lettere a partire dalla `n`-esima (indici da 0). La password è `extend(...)[start - 1 : start - 1 + length]`: il `- 1` serve perché il testo conta le posizioni da 1.

Qui la stringa deve arrivare a 1544 lettere, quindi bastano poco più di 50 passi.

## Parte 2: risalire alla sorgente

Con l'inizio a circa 10¹⁴ la stringa non si può costruire. La struttura però è regolare, e ogni lettera si può trovare da sola.

### Dove finisce ogni passo

Con `L` lettere nel seme, il passo `n` aggiunge un blocco di `n` lettere che inizia in

```
off(n) = L + 1 + 2 + … + (n - 1) = L + n(n-1)/2
```

Il blocco copia al contrario le posizioni `n-1 … 2n-2`, quindi la lettera `j` del blocco (`0 ≤ j < n`) è la copia della posizione `2n - 2 - j`.

### Il salto all'indietro

Per una posizione `p` fuori dal seme:

1. con `q = p - L` si cerca il più grande `n` con `n(n-1)/2 ≤ q`, risolvendo l'equazione di secondo grado con la radice intera: `n = (1 + isqrt(1 + 8q)) // 2`;
2. `j = q - n(n-1)/2` è la posizione dentro il blocco;
3. la lettera in `p` è uguale a quella in `2n - 2 - j`.

```python
while p >= size:
    q = p - size
    n = (1 + isqrt(1 + 8 * q)) // 2
    j = q - n * (n - 1) // 2
    p = 2 * n - 2 - j
return seed[p]
```

La nuova posizione è circa `2·√(2p)`, quindi si accorcia moltissimo a ogni salto. Per la prima lettera della password vera bastano 6 salti:

```
100000000001528 → 26532930 → 13616 → 250 → 31 → 10 → 1
```

`isqrt` lavora su interi esatti, quindi non ci sono problemi di arrotondamento nemmeno con numeri così grandi. Le 16 lettere si calcolano una per una e lo script gira in pochi centesimi di secondo.

`pt2.py` importa `parse`, `extend` ed `EXAMPLE` da `pt1.py`, la cui stampa è protetta da `if __name__ == "__main__"`.

## Verifica

- Parte 1: `assert` sulla stringa dell'esempio dopo 11 passi (71 lettere) e sulla password `dceacbed`.
- Parte 2: `letter_at` coincide con la stringa costruita da `extend` su tutte le prime 5000 posizioni dell'esempio (`assert` nello script) e sulle prime 20.000 del seme vero (controllo a mano).
- Parte 2: `assert` sulle password dell'esempio, `dceacbed` (inizio 60) e `edebcaac` (inizio 60 + 10¹⁴).

## Risultati

- Parte 1: `gvcnrpvcfwrngvcn`
- Parte 2: `gnfwrrncvgnfrpvg`
