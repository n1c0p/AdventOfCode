# Giorno 10 – Icy Expanse

## Il problema

L'input è una serie di regioni separate da righe vuote. Ogni regione è un labirinto con muri (`#`), sentieri (`.`), robot (`@`) e rifugi (`S`). Bisogna portare ogni robot in un rifugio diverso con il minor numero di istruzioni (su, giù, sinistra, destra), poi moltiplicare i minimi delle regioni.

- **Parte 1:** ogni istruzione muove **un solo** robot.
- **Parte 2:** modalità broadcast: ogni istruzione arriva a **tutti** i robot della regione; chi ha un muro davanti resta fermo. Serve una sequenza dopo la quale tutti i robot sono nei rifugi nello stesso momento.

L'input vero ha 5 regioni, con 26 robot e 26 rifugi in tutto.

| Regione | Robot | Caselle per compartimento |
|---------|-------|---------------------------|
| 1 | 4 | 31 |
| 2 | 12 | 17 |
| 3 | 5 | 31 |
| 4 | 3 | 127 |
| 5 | 2 | 1151 |

In ogni regione ogni robot sta in un **compartimento chiuso tutto suo**, con un solo rifugio: i robot non si incontrano mai.

## Parte 1: assegnamento

I robot sono tutti uguali: conta solo che ogni rifugio riceva un robot. Quindi:

1. **Distanze.** Una BFS da ogni robot dà le mosse minime verso ogni rifugio (`cost[i][j]`). Un rifugio irraggiungibile costa `10**9`, così non viene mai scelto.
2. **Assegnamento.** Si sceglie quale robot va in quale rifugio minimizzando la somma. Provare tutte le permutazioni sarebbe troppo (12! ≈ 479 milioni), quindi si usa la programmazione dinamica sui sottoinsiemi:

```python
@cache
def best(i, used):          # used: bit j = 1 se il rifugio j è già preso
    if i == len(robots):
        return 0
    return min(cost[i][j] + best(i + 1, used | 1 << j)
               for j in range(len(shelters)) if not used >> j & 1)
```

Gli stati sono al massimo `robot × 2^rifugi` (12 × 4096), e `@cache` li calcola una volta sola.

**Le collisioni.** Il testo vieta a due robot di stare nella stessa casella, ma la soluzione le ignora. Prima di scriverla ho verificato con una simulazione a parte che non costino mosse in più: si muove un robot alla volta lungo un cammino minimo e, se la casella successiva è occupata, i due robot si scambiano gli obiettivi (il totale non cambia). In tutte le regioni, esempio e input vero, le mosse simulate coincidono con la somma dell'assegnamento. Nell'input vero, comunque, i robot sono in compartimenti separati e non possono proprio incontrarsi.

## Parte 2: ricerca sugli stati congiunti

Ora un'istruzione muove tutti, quindi lo stato è la **tupla delle posizioni** di tutti i robot. Il traguardo è la tupla dei rifugi.

### Ogni robot come macchina a stati

La classe `Robot` numera le caselle del compartimento e prepara due tabelle:

- `step[c][k]`: casella di arrivo dalla casella `c` con l'istruzione `k` (resta in `c` se c'è un muro);
- `back[k][c]`: le caselle da cui l'istruzione `k` porta in `c`, cioè il contrario di `step`.

### Perché non basta una BFS

Una BFS sulle tuple funziona solo per le regioni piccole: per le regioni 4 e 5 visita circa un milione di stati, ma la regione 2 ha 12 robot con 17 caselle ciascuno, cioè fino a 17¹² stati.

### A* con le coppie

A* esplora per primi gli stati con `istruzioni fatte + stima` più bassa. Se la stima non supera mai il vero, il primo arrivo al traguardo è il minimo.

La stima usa le **coppie** di robot:

1. Per ogni coppia `(i, j)`, `pair_distances` fa una BFS **all'indietro** a partire da `(rifugio_i, rifugio_j)`, usando `back`: ottiene, per ogni coppia di posizioni, le istruzioni minime per portare quei due robot insieme nei rifugi. Sono poche migliaia di stati per coppia.
2. La stima di uno stato è il **massimo** tra le distanze delle sue coppie: nessuna sequenza che sistema tutti i robot può essere più corta di quella che serve a una coppia.
3. Se una coppia non può più arrivare ai rifugi, lo stato è senza uscita e viene scartato.

Con questa stima A* visita poche migliaia di stati per regione. La regione 5 (2 robot, 1151 caselle) è la più lenta perché richiede 475 istruzioni; tutto lo script gira in circa 1,7 s.

## Verifica

- Parte 1: `assert` sull'esempio (`28`, `36`, `48`, prodotto `48384`).
- Parte 2: `assert` sull'esempio (`21`, `16`, `34`).
- Parte 2: le regioni 4 e 5 risolte anche con la BFS completa sulle tuple danno gli stessi valori (`88` e `475`), come la regione 1 (`28`).
- Gli schemi passo per passo della parte 2 in `puzzle.md` sono stati rigenerati simulando `RRRRDLLLLDDDDRRUURRDD` e coincidono con il testo.

## Risultati

- Parte 1: `41269702656` (regioni: 56, 104, 68, 156, 668)
- Parte 2: `965580000` (regioni: 28, 25, 33, 88, 475)
