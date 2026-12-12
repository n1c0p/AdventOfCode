# Giorno 12 – Unfathomable Workshop

## Il problema

L'input elenca dei tipi di stanza. Ognuna ha un nome di un carattere e due schemi n×n:

- **modalità ricorsiva:** una griglia di nomi di altre stanze;
- **modalità ordinaria:** una griglia di muri (`#`) e spazi vuoti (`.`), con una sola apertura su ogni lato.

Il laboratorio parte dalla griglia ricorsiva della stanza `T`. Ogni espansione sostituisce ogni nome con la griglia ricorsiva di quella stanza; alla fine ogni nome diventa la sua forma ordinaria. Bisogna trovare il percorso più breve da uno spazio vuoto della colonna più a sinistra a uno della colonna più a destra, muovendosi in su, giù, sinistra e destra.

- **Parte 1:** con 8 espansioni.
- **Parte 2:** non è un puzzle: è la conclusione della storia e la stella arriva quando si hanno tutte le altre. Per questo non c'è `pt2.py`.

L'esempio ha 4 stanze 5×5; l'input vero ne ha 36 di 19×19. Dopo 8 espansioni la mappa vera avrebbe 19¹⁰ ≈ 6·10¹² caselle per lato: impossibile da costruire.

## L'osservazione chiave

In tutte le stanze, dell'esempio e dell'input, l'unica apertura di ogni lato è **al centro** (lo script lo controlla con un `assert`). Le stanze comunicano solo attraverso queste porte, e due stanze vicine hanno le porte una davanti all'altra. Allora una stanza si può riassumere con le **distanze tra le sue 4 porte**: una tabella 4×4 `{(lato_da, lato_a): passi}`.

Lo stesso vale per un **blocco**, cioè una stanza ricorsiva espansa k volte e poi resa ordinaria: si riassume con le distanze tra le porte al centro dei suoi 4 lati.

## Il metodo, livello per livello

1. **Livello 0:** per ogni stanza ordinaria, `door_distances` fa una BFS da ogni porta e ricava la tabella 4×4.
2. **Livello k:** un blocco di livello k è la griglia ricorsiva della stanza, i cui n×n elementi sono blocchi di livello k-1. `block_matrices` calcola la sua tabella con Dijkstra (`shortest`) su un grafo che ha come nodi le porte `(riga, colonna, lato)`:
   - dentro un sotto-blocco si passa da una porta all'altra al costo dato dalla sua tabella del livello precedente;
   - uscendo da una porta si entra nel sotto-blocco vicino in 1 passo.
3. **Risposta:** con le tabelle del livello 8, Dijkstra sulla griglia di `T` partendo da tutte le porte sinistre della prima colonna, e minimo sulle porte destre dell'ultima.

Il lavoro è piccolo: per ogni livello, 36 stanze × 4 porte di partenza × un Dijkstra su una griglia 19×19. Lo script gira in meno di un secondo.

## Perché basta passare dalle porte centrali dei blocchi

Due blocchi vicini sono collegati lungo tutto il lato, da tante coppie di porte di stanze, non solo da quella centrale. Riassumere un blocco con le sole 4 porte centrali dà un percorso valido, ma in generale potrebbe non essere il più corto. Per questo l'ho verificato con controlli indipendenti:

| Caso | Mappa costruita davvero | Metodo a blocchi |
|------|-------------------------|------------------|
| Esempio, 0 espansioni | `40` | `40` |
| Esempio, 1 espansione (125×125) | `222` | `222` |
| Esempio, 2 espansioni (625×625) | `1168` | `1168` |
| Esempio, 8 espansioni | `19472200` (dal testo) | `19472200` |
| Input, 0 espansioni (361×361) | `1212` | `1212` |
| Input, 1 espansione: grafo di tutte le 130.321 stanze | `36934` | `36934` |

I controlli sull'esempio sono `assert` in `pt1.py` (la funzione `brute_force` costruisce la mappa e fa una BFS); quelli sull'input vero li ho fatti a parte durante l'esplorazione.

## Verifica

- `assert` sull'esempio: `40` senza espansioni e `19472200` con 8, come nel testo.
- `assert` di confronto con la forza bruta sull'esempio per 1 e 2 espansioni.
- `assert` che ogni lato di ogni stanza abbia una sola apertura, al centro.

## Risultati

- Parte 1: `904690662860112`
- Parte 2: nessun calcolo, conclusione della storia
