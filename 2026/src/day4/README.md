# Giorno 4 – Perilous Pier

## Il problema

Ogni codice a barre è una stringa di colori `roygbv`, con `?` al posto dei colori illeggibili. La stampante ripete in ciclo una sequenza di istruzioni fino a raggiungere la lunghezza richiesta. Bisogna trovare la sequenza più corta che riproduce tutti i colori noti; i `?` vanno bene con qualsiasi colore.

- **Parte 1:** calcolare il minimo per ogni riga e sommare i risultati.
- **Parte 2:** unire tutte le righe in un unico codice lungo (circa 20.000 caratteri) e calcolare il minimo per quello.

## Idea chiave: periodo compatibile

Se le istruzioni sono lunghe `p`, la posizione `i` del codice stampato vale `istruzioni[i % p]`. Quindi `p` è valido se e solo se, per ogni resto `i`, le posizioni `i, i+p, i+2p, …` contengono **al più un colore noto**, ripetuto o mescolato con dei `?`:

```python
def fits(code, p):
    return all(len(set(code[i::p]) - {"?"}) <= 1 for i in range(p))
```

`code[i::p]` estrae proprio quella classe di posizioni. Il set dei colori, tolto `?`, deve avere 0 o 1 elementi.

Il minimo di istruzioni è il **primo `p` valido**, provando `p = 1, 2, 3, …`. Esiste sempre una soluzione, perché `p = len(code)` funziona sempre.

Esempio `o??v???y`:

| p | classe in conflitto | esito |
|---|---------------------|-------|
| 3 | posizioni 0, 3, 6 → `o`, `v`, `?` | ✗ |
| 4 | posizioni 3, 7 → `v`, `y` | ✗ |
| 5 | nessuna | ✓ → **5** |

## Parte 1

`sum(min_period(riga) for riga in righe)`. Le righe sono lunghe al massimo 8 caratteri, quindi il costo è trascurabile.

## Parte 2

Stessa funzione, applicata a `"".join(input.split())`. `pt2.py` importa `min_period` da `pt1.py`: in `pt1.py` la stampa è protetta da `if __name__ == "__main__"`, così l'import non la esegue.

Il caso peggiore teorico è O(n²): n periodi da provare, ciascuno con un controllo O(n). In pratica i periodi sbagliati falliscono quasi subito su qualche classe, e il calcolo sui ~20.000 caratteri richiede circa 0,5 s.

## Verifica

- Parte 1: `assert` sui 6 codici dell'esempio (3 + 2 + 5 + 4 + 1 + 1 = 16).
- Parte 2: `assert` sul codice dell'esempio ottenuto unendo le righe (16).

## Risultati

- Parte 1: `8221`
- Parte 2: `1837`
