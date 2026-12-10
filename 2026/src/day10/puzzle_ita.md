# Giorno 10: La distesa ghiacciata

## Parte prima

Il treno si ferma accanto a un grande lago ghiacciato. Lo spesso strato di ghiaccio rende il fondale del lago il luogo ideale per raccogliere cristalli del tempo, che sono assolutamente fondamentali per... in realtà, nessuno sembra sapere a cosa servano. Ma a quanto pare ne servono parecchi.

I cristalli del tempo vengono raccolti da gruppi di robot; per evitare interferenze, ogni gruppo di robot è isolato dagli altri. Prima di poter raccogliere in sicurezza i cristalli del tempo da un certo gruppo di robot, tutti i robot devono trovarsi contemporaneamente al sicuro in rifugi appositamente schermati.

L'area di ogni robot è un po' un labirinto; dopo aver sentito i racconti delle tue avventure su Nettuno, gli Elfi ti hanno chiesto se puoi aiutare a guidare i robot al sicuro. Vorrebbero ridurre al minimo il tempo per cui le delicate operazioni di raccolta restano interrotte.

Per fortuna gli Elfi hanno già una mappa completa della regione gestita da ogni gruppo di robot (il tuo input del puzzle). Le regioni sono separate da righe vuote; ogni regione è fatta di sentieri (`.`), cristalli (`#`), robot (`@`) e rifugi (`S`). (I robot sono mostrati nella loro posizione di partenza; ogni robot parte su una casella di sentiero.) Per esempio:

```
###################
#@#...#@....#@....#
#.#.#.#.###.#.#####
#...#.#.#.#.#.#...#
#.#####.#.#.#.#.#.#
#....S#...#S#...#S#
###################

#########################
#@..#.#@....#@..#.#@....#
#.###.#.#####.#.#.#####.#
#.....#.#...#.#.#.#.#...#
#####.#.#.###.###.#.#.###
#....S#....S#....S#....S#
#########################

#########################
#@..#...#@....#.#@......#
#.#.#.#.#.#####.#.#.#####
#.#...#.#.#.....#.#.....#
#.#######.#.###.#.#####.#
#...#...#.#...#.#.#...#.#
#.#.#.###.###.#.#.###.#.#
#.#....S#.....#S#...#..S#
#########################
```

Tutte le volte che vuoi, puoi mandare a un singolo robot l'istruzione di muoversi in su, in giù, a sinistra o a destra. Per ogni regione devi determinare il numero minimo di istruzioni necessarie per portare tutti i robot su un rifugio. I robot possono stare solo su sentieri o rifugi; non si sposteranno mai sui cristalli, perché li disturberebbero. Due robot non possono occupare contemporaneamente lo stesso sentiero o lo stesso rifugio.

Considera la prima regione dell'esempio precedente:

```
###################
#@#...#@....#@....#
#.#.#.#.###.#.#####
#...#.#.#.#.#.#...#
#.#####.#.#.#.#.#.#
#....S#...#S#...#S#
###################
```

Questa regione contiene tre robot e tre rifugi. Il numero minimo di istruzioni per mettere i tre robot in rifugi diversi è `28`; un modo per farlo è:

- Il robot più a sinistra può raggiungere un rifugio in `8` istruzioni: `DDDDRRRR`
- Il robot centrale può raggiungere un rifugio in `8` istruzioni: `RRRRDDDD`
- L'ultimo robot può raggiungere un rifugio in `12` istruzioni: `DDDDRRUURRDD`

La seconda regione contiene quattro robot. Il numero minimo di istruzioni per mettere tutti e quattro i robot nei rifugi è `36`.

La terza regione contiene tre robot. Il numero minimo di istruzioni per mettere tutti e tre i robot nei rifugi è `48`.

A causa di problemi di interferenza del segnale, gli Elfi devono sapere cosa ottieni moltiplicando tra loro il numero minimo di istruzioni di ogni regione. In questo esempio il prodotto è 28 * 36 * 48 = `48384`.

**Per ogni regione, determina il numero minimo di istruzioni necessarie per portare ogni robot della regione nel proprio rifugio. Cosa ottieni moltiplicando tra loro questi valori?**

> La risposta al tuo puzzle è stata `41269702656`.

## Parte seconda

Purtroppo trasmettere le sequenze di istruzioni che hai proposto genererebbe troppe interferenze e rischierebbe di destabilizzare i cristalli del tempo.

C'è un'alternativa che potrebbe ridurre la quantità di dati trasmessi, ma è sperimentale e più difficile da usare: la modalità broadcast.

In modalità broadcast non puoi più mandare istruzioni a un singolo robot. Puoi solo mandare un'istruzione a tutti i robot di un gruppo. Quindi, se mandi a un gruppo l'istruzione di muoversi a destra, ogni robot del gruppo si sposterà a destra se può farlo (altrimenti non farà nulla).

Per ogni gruppo devi trovare il numero minimo di istruzioni necessarie perché tutti i robot si trovino in un rifugio nello stesso momento. Non serve che i robot entrino nei rifugi tutti insieme: possono aspettare nei rifugi mentre gli altri robot del gruppo finiscono il loro percorso. Però i robot continuano a seguire le istruzioni anche quando sono in un rifugio: se un robot è in un rifugio e riceve un'istruzione che può eseguire, uscirà dal rifugio e dovrà essere guidato di nuovo dentro.

In modalità broadcast, il gruppo di robot della prima regione dell'esempio precedente può essere portato nei rifugi con sole `21` istruzioni. Un modo per farlo è `RRRRDLLLLDDDDRRUURRDD`:

```
Stato iniziale:
###################
#@#...#@....#@....#
#.#.#.#.###.#.#####
#...#.#.#.#.#.#...#
#.#####.#.#.#.#.#.#
#....S#...#S#...#S#
###################

Dopo l'istruzione 1 (destra):
###################
#@#...#.@...#.@...#
#.#.#.#.###.#.#####
#...#.#.#.#.#.#...#
#.#####.#.#.#.#.#.#
#....S#...#S#...#S#
###################

Dopo l'istruzione 2 (destra):
###################
#@#...#..@..#..@..#
#.#.#.#.###.#.#####
#...#.#.#.#.#.#...#
#.#####.#.#.#.#.#.#
#....S#...#S#...#S#
###################

Dopo l'istruzione 3 (destra):
###################
#@#...#...@.#...@.#
#.#.#.#.###.#.#####
#...#.#.#.#.#.#...#
#.#####.#.#.#.#.#.#
#....S#...#S#...#S#
###################

Dopo l'istruzione 4 (destra):
###################
#@#...#....@#....@#
#.#.#.#.###.#.#####
#...#.#.#.#.#.#...#
#.#####.#.#.#.#.#.#
#....S#...#S#...#S#
###################

Dopo l'istruzione 5 (giù):
###################
#.#...#.....#....@#
#@#.#.#.###@#.#####
#...#.#.#.#.#.#...#
#.#####.#.#.#.#.#.#
#....S#...#S#...#S#
###################

Dopo l'istruzione 6 (sinistra):
###################
#.#...#.....#...@.#
#@#.#.#.###@#.#####
#...#.#.#.#.#.#...#
#.#####.#.#.#.#.#.#
#....S#...#S#...#S#
###################

Dopo l'istruzione 7 (sinistra):
###################
#.#...#.....#..@..#
#@#.#.#.###@#.#####
#...#.#.#.#.#.#...#
#.#####.#.#.#.#.#.#
#....S#...#S#...#S#
###################

Dopo l'istruzione 8 (sinistra):
###################
#.#...#.....#.@...#
#@#.#.#.###@#.#####
#...#.#.#.#.#.#...#
#.#####.#.#.#.#.#.#
#....S#...#S#...#S#
###################

Dopo l'istruzione 9 (sinistra):
###################
#.#...#.....#@....#
#@#.#.#.###@#.#####
#...#.#.#.#.#.#...#
#.#####.#.#.#.#.#.#
#....S#...#S#...#S#
###################

Dopo l'istruzione 10 (giù):
###################
#.#...#.....#.....#
#.#.#.#.###.#@#####
#@..#.#.#.#@#.#...#
#.#####.#.#.#.#.#.#
#....S#...#S#...#S#
###################

Dopo l'istruzione 11 (giù):
###################
#.#...#.....#.....#
#.#.#.#.###.#.#####
#...#.#.#.#.#@#...#
#@#####.#.#@#.#.#.#
#....S#...#S#...#S#
###################

Dopo l'istruzione 12 (giù):
###################
#.#...#.....#.....#
#.#.#.#.###.#.#####
#...#.#.#.#.#.#...#
#.#####.#.#.#@#.#.#
#@...S#...#@#...#S#
###################

Dopo l'istruzione 13 (giù):
###################
#.#...#.....#.....#
#.#.#.#.###.#.#####
#...#.#.#.#.#.#...#
#.#####.#.#.#.#.#.#
#@...S#...#@#@..#S#
###################

Dopo l'istruzione 14 (destra):
###################
#.#...#.....#.....#
#.#.#.#.###.#.#####
#...#.#.#.#.#.#...#
#.#####.#.#.#.#.#.#
#.@..S#...#@#.@.#S#
###################

Dopo l'istruzione 15 (destra):
###################
#.#...#.....#.....#
#.#.#.#.###.#.#####
#...#.#.#.#.#.#...#
#.#####.#.#.#.#.#.#
#..@.S#...#@#..@#S#
###################

Dopo l'istruzione 16 (su):
###################
#.#...#.....#.....#
#.#.#.#.###.#.#####
#...#.#.#.#.#.#...#
#.#####.#.#@#.#@#.#
#..@.S#...#S#...#S#
###################

Dopo l'istruzione 17 (su):
###################
#.#...#.....#.....#
#.#.#.#.###.#.#####
#...#.#.#.#@#.#@..#
#.#####.#.#.#.#.#.#
#..@.S#...#S#...#S#
###################

Dopo l'istruzione 18 (destra):
###################
#.#...#.....#.....#
#.#.#.#.###.#.#####
#...#.#.#.#@#.#.@.#
#.#####.#.#.#.#.#.#
#...@S#...#S#...#S#
###################

Dopo l'istruzione 19 (destra):
###################
#.#...#.....#.....#
#.#.#.#.###.#.#####
#...#.#.#.#@#.#..@#
#.#####.#.#.#.#.#.#
#....@#...#S#...#S#
###################

Dopo l'istruzione 20 (giù):
###################
#.#...#.....#.....#
#.#.#.#.###.#.#####
#...#.#.#.#.#.#...#
#.#####.#.#@#.#.#@#
#....@#...#S#...#S#
###################

Dopo l'istruzione 21 (giù):
###################
#.#...#.....#.....#
#.#.#.#.###.#.#####
#...#.#.#.#.#.#...#
#.#####.#.#.#.#.#.#
#....@#...#@#...#@#
###################
```

Nella seconda regione dell'esempio, il numero minimo di istruzioni per mettere tutti e quattro i robot nei rifugi è `16`; un modo per farlo è trasmettere la sequenza di istruzioni `DDRRRRDDLLDRDRRR`.

Nella terza regione dell'esempio, il numero minimo di istruzioni per mettere tutti e tre i robot nei rifugi è `34`; un modo per farlo è trasmettere la sequenza di istruzioni `RRRLDLLDDDDRRDDRRRRUULLLUURRRRDDDD`.

**Usando la modalità broadcast, determina per ogni regione il numero minimo di istruzioni necessarie per portare ogni robot della regione nel proprio rifugio. Cosa ottieni moltiplicando tra loro questi valori?**

> La risposta al tuo puzzle è stata `965580000`.
