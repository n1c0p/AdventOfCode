# Giorno 9: La gelateria tranquilla

## Parte prima

In realtà gli Elfi non hanno bisogno di ritirare nulla da questa gelateria. Volevano solo fermarsi a prendere un gelato.

Entrate tutti e state per ordinare quando il personale vi informa gentilmente che la macchina del gelato soft è guasta. Vedendo lo sconforto sui volti degli Elfi, sospiri e chiedi un cacciavite.

L'interno della macchina è un groviglio di fili. Trovi la scheda madre e scopri che qualcosa ha danneggiato la maggior parte delle piste! Il lato con tutti i componenti sembra a posto, così fai un rapido schizzo del lato danneggiato (il tuo input del puzzle).

La scheda madre ha un design insolito: tutto è allineato a una griglia. Ogni posizione della griglia contiene una delle seguenti caselle:

- `#` è un ostacolo: nessuna pista può attraversare questa casella.
- `.` è una pista danneggiata. Chiaramente qui doveva esserci una pista, ma non riesci a capire che forma dovrebbe avere.
- `|` è una pista verticale. Si collega alle caselle sopra e sotto.
- `-` è una pista orizzontale. Si collega a sinistra e a destra.
- Gli ultimi quattro tipi di casella sono piste a forma di angolo:
  - `F` si collega alla casella sotto e a quella a destra.
  - `7` si collega alla casella sotto e a quella a sinistra.
  - `L` si collega alla casella sopra e a quella a destra.
  - `J` si collega alla casella sopra e a quella a sinistra.

Ogni casella su questo lato della scheda madre dovrebbe essere un ostacolo oppure una pista: devi solo capire cosa dovrebbero essere le piste danneggiate. Per fortuna, se riesci a ricostruire le piste, la gelateria ha una stampante di circuiti stampati che puoi usare per fare una scheda madre di ricambio.

Non sai bene perché, ma su questo lato della scheda madre le piste sembrano collegarsi sempre in esattamente due direzioni. (Non ci sono incroci a forma di T, per esempio.) Sapendo questo, dovresti riuscire a capire che forma devono avere alcune delle piste danneggiate!

Per esempio:

```
...#..
......
F...F.
L..7..
......
...#..
```

Questa scheda madre ha molte piste danneggiate, ma alcune di esse possono avere una sola forma possibile. Per esempio, l'angolo in alto a sinistra deve essere una `F`, perché non c'è nessuna pista sopra di lui né alla sua sinistra:

```
F..#..
......
F...F.
L..7..
......
...#..
```

Allo stesso modo, la pista danneggiata subito a sinistra dell'ostacolo più in alto deve essere un `7`, perché non può collegarsi a nulla sopra di sé né a un ostacolo:

```
F.7#..
......
F...F.
L..7..
......
...#..
```

Ora ci sono abbastanza informazioni per dedurre la forma della pista tra queste due: deve essere un `-`, perché ci sono già due piste adiacenti che si collegano a lei:

```
F-7#..
......
F...F.
L..7..
......
...#..
```

Continuando in questo modo, deduci la forma di quante più piste danneggiate possibile. In questo esempio, alla fine otterresti questo:

```
F-7#F7
L.....
F..JF.
L..7..
F.....
L-J#LJ
```

Gli Elfi sono preoccupati per il tempo che servirà a stampare la nuova scheda madre. Ogni pista richiede un numero diverso di microsecondi per essere stampata:

- `|` richiede `2` microsecondi.
- `-` richiede `3` microsecondi.
- `F` richiede `5` microsecondi.
- `7` richiede `7` microsecondi.
- `L` richiede `11` microsecondi.
- `J` richiede `13` microsecondi.

Questi però sono solo i tempi di stampa base: per trovare il tempo di stampa effettivo di una casella devi moltiplicare il tempo base per il fattore di posizione della casella. Il fattore di posizione parte da `1`; aumenta di `1` per ogni casella tra questa casella e il bordo superiore della scheda, e aumenta di `1000` per ogni casella tra questa casella e il bordo sinistro della scheda.

Quindi il tempo di stampa di una casella nell'angolo in alto a sinistra va moltiplicato per un fattore di posizione `1` (1 + 0 + 0), mentre quello di una casella nell'angolo in basso a destra di una scheda alta 26 caselle e larga 3 va moltiplicato per un fattore di posizione `2026` (1 + 25 + 2000). (Se quella casella in basso a destra fosse una `J`, stampare quella sola pista richiederebbe in tutto `26338` microsecondi (13 * 2026).)

Puoi stimare quanto tempo servirà a stampare la nuova scheda madre sommando i tempi di stampa di tutte le piste che conosci finora. (Non aggiungere tempo per gli ostacoli né per le piste danneggiate di cui non riesci a dedurre la forma.) Nell'esempio precedente, contando le piste non danneggiate e quelle di cui puoi dedurre con certezza la forma, il tempo di stampa totale sarebbe di `290521` microsecondi.

Questa piccolissima scheda madre richiederebbe `50104` microsecondi per essere stampata:

```
F-7
|#|
L-J
```

Questa scheda madre più grande ha molte piste danneggiate:

```
..........
.|.F..|...
..|....-..
...L.F-..J
L...#...-.
.....-...|
..7#L..|..
|.........
..||..-.-.
..........
```

Dopo aver dedotto la forma di quante più piste possibile, la scheda madre risultante richiederebbe `1853455` microsecondi per essere stampata:

```
F7F-.....7
|||F..|L..
..||FJL-..
...LJF-..J
L..7#L..-7
F..JF-.F7|
|F7#L..|||
|||F...JLJ
||||..---7
LJLJL----J
```

**Deduci la forma di quante più piste danneggiate possibile sulla scheda madre della macchina del gelato soft. Quanti microsecondi servirebbero per stampare una scheda madre riparata in parte, con tutte le piste che riesci a dedurre?**

> La risposta al tuo puzzle è stata `7937823281`.

## Parte seconda

Non è ancora chiaro dove debbano andare le piste danneggiate rimanenti, così analizzi i componenti sull'altro lato della scheda madre. Dopo un attento esame (e dopo esserti punto almeno una volta con un pezzo di filo particolarmente appuntito), stabilisci che la macchina funzionerà solo se tutte le piste della scheda formano un unico circuito collegato.

Dovrai dedurre la forma di ogni pista danneggiata della scheda in modo che tutte le piste formino un unico, gigantesco anello chiuso. Riprendi il primo esempio da dove l'avevi lasciato:

```
F-7#F7
L.....
F..JF.
L..7..
F.....
L-J#LJ
```

Puoi riparare le piste danneggiate rimanenti in modo da formare un unico anello chiuso, così:

```
F-7#F7
L7|FJ|
FJLJFJ
L7F7L7
FJ|L7|
L-J#LJ
```

Stampare questa scheda madre richiederebbe `662985` microsecondi.

La scheda madre di esempio più grande vista prima si può riparare così:

```
F7F-7F7F-7
|||FJ||L7|
||||FJL-J|
|LJLJF---J
L--7#L---7
F--JF-7F7|
|F7#L7||||
|||F7|LJLJ
|||||L---7
LJLJL----J
```

Stampare questa scheda madre più grande richiederebbe `2663193` microsecondi.

**Trova come riparare completamente ogni pista danneggiata della scheda madre della macchina del gelato soft. Quanti microsecondi servirebbero per stamparla?**

> La risposta al tuo puzzle è stata `8778441737`.
