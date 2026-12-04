# Giorno 3 – Foggy Forest

## Il problema

L'input è una griglia di alberi (`#`) e terreno (`.`). Bisogna contare i quadrati che hanno un albero su ciascuno dei 4 vertici.

- **Parte 1:** solo quadrati allineati alla griglia (lati orizzontali e verticali).
- **Parte 2:** quadrati con qualsiasi rotazione.

In entrambe le parti le posizioni degli alberi vanno in un `set`, così controllare se in un punto c'è un albero costa O(1).

## Parte 1 – Coppie sulla stessa riga

Un quadrato allineato è determinato dal suo lato superiore. Per ogni riga:

1. si prende ogni coppia di alberi `(r, c1)` e `(r, c2)`, con `c1 < c2`;
2. il lato è lungo `d = c2 - c1`;
3. il quadrato esiste se ci sono alberi anche in `(r + d, c1)` e in `(r + d, c2)`.

Ogni quadrato ha un solo lato superiore, quindi viene contato una volta sola.

## Parte 2 – Coppie qualsiasi + rotazione di 90°

Un quadrato ruotato è determinato da un lato, cioè da un vettore `v = (dr, dc)` fra due alberi. Gli altri due vertici si trovano spostando entrambi gli estremi del vettore perpendicolare `w = (dc, -dr)`, che è `v` ruotato di 90°:

```
p ──v──▶ q
│        │
w        w
▼        ▼
p+w      q+w
```

**Il problema dei doppioni:** i 4 lati di un quadrato, percorsi in ordine, sono `v`, `v` ruotato di 90°, di 180° e di 270°. Fra queste 4 rotazioni ce n'è **esattamente una** con `dr ≥ 0` e `dc > 0`. Contando solo i vettori con questa forma, ogni quadrato viene contato una volta sola.

**Implementazione:**

1. Si ordinano gli alberi per `(riga, colonna)`. Considerando solo le coppie `(i, j)` con `j > i` si ha già `dr ≥ 0`.
2. Si scartano le coppie con `dc ≤ 0`.
3. Si conta la coppia se `p + w` e `q + w` sono entrambi alberi.

Questo metodo conta anche i quadrati allineati: per loro `v = (0, d)`. Il risultato della parte 2 comprende quindi anche quelli della parte 1.

## Complessità

| Parte | Tempo | Note |
|-------|-------|------|
| 1 | O(Σ kᵣ²), dove kᵣ = numero di alberi nella riga r | coppie sulla stessa riga |
| 2 | O(T²), dove T = numero di alberi | tutte le coppie: con T = 1492 sono circa 1,1 milioni, eseguite in ~0,5 s |

## Verifica

Gli script contengono degli `assert` su tutte le mappe di esempio della traccia: 10 mappe per la parte 1 e 8 per la parte 2. Fra queste ci sono la griglia piena 5×5 (30 quadrati allineati) e quella 7×7 (196 quadrati con rotazione).

## Risultati

- Parte 1: `382`
- Parte 2: `1865`
