# Giorno 2 – Fulminating Farmland

## Il problema

I waypoint ripetono il ciclo di 6 colori `roygbv`, e il robot parte da un waypoint rosso. Il programma (l'input) è una stringa di colori: per ogni istruzione il robot avanza fino al **prossimo** waypoint di quel colore.

- **Parte 1:** calcolare la distanza totale percorsa eseguendo il programma così com'è.
- **Parte 2:** riordinare le istruzioni in modo che, a ogni passo, il robot faccia lo spostamento più lungo possibile, e calcolare la distanza totale.

## Idea chiave: il passo

Ogni colore corrisponde a un indice da 0 a 5 (`r=0 … v=5`). Dalla posizione `pos` al colore `target` il robot fa:

```python
step = (target - pos - 1) % 6 + 1     # valore da 1 a 6
```

Il `- 1 … + 1` serve per il caso dello stesso colore. Senza correzione, `(target - pos) % 6` darebbe 0, ma il robot deve raggiungere il **prossimo** waypoint uguale, che si trova 6 passi più avanti. Con la formula il valore 0 diventa 6.

Non serve simulare la striscia di waypoint: basta tenere l'indice del colore corrente.

## Parte 1 – Simulazione diretta

Si scorre il programma, si somma `step` per ogni istruzione e si aggiorna `pos = target`.

Tempo O(n).

## Parte 2 – Greedy

La traccia stessa definisce la strategia: a ogni mossa si usa l'istruzione rimasta che dà il passo più lungo. Il passo massimo (6) si ottiene ripetendo il colore attuale, poi vengono il colore precedente nel ciclo (5), e così via.

1. Si contano le istruzioni disponibili per colore con un `Counter`. L'ordine originale non conta, conta solo quante istruzioni ci sono di ogni colore.
2. Per n volte:
   - tra i colori con conteggio > 0 si sceglie quello con `(t - pos - 1) % 6` massimo;
   - si somma il passo, si decrementa il conteggio e si aggiorna `pos`.

Ogni scelta valuta al massimo 6 colori, quindi il tempo è O(6·n) = O(n).

Esempio `rybryb`: `r r b b y y` con passi 6 + 6 + 4 + 6 + 4 + 6 = **32**.

## Verifica

Entrambi gli script contengono degli `assert` su tutti gli esempi della traccia:

| Parte | Programma | Atteso |
|-------|-----------|--------|
| 1 | `obbvb` | 16 |
| 1 | `roygbv` | 11 |
| 1 | `vbgyor` | 30 |
| 1 | `vvvvvv` | 35 |
| 2 | `rybryb` | 32 |
| 2 | `vrvbvg` | 33 |
| 2 | `groovyyoyo` | 55 |
| 2 | `roygbvroygbvroygbv` | 103 |

## Risultati

- Parte 1: `3692`
- Parte 2: `6079`
