# Giorno 12: Il laboratorio insondabile

## Parte prima

Finalmente il lunghissimo treno entra nella stazione davanti al laboratorio di Babbo Natale. Non resta che portare dentro tutte le provviste che hai raccolto. Uno degli Elfi del laboratorio ti chiede se puoi portare tutto al reparto ricevimento in fondo al laboratorio, così da poterlo smistare.

Prima che tu possa prendere qualcosa dal treno, un altro Elfo ti consegna uno schema del laboratorio (il tuo input del puzzle). Il fatto che sia uno schema e non una mappa è già motivo di preoccupazione: a quanto pare non si può gestire un'operazione di queste dimensioni in un laboratorio normale, quindi sono state applicate alcune recenti scoperte nella tecnologia di distorsione dello spazio.

Lo schema descrive diversi tipi di stanze; ogni tipo di stanza ha un nome di un solo carattere e può essere installato un numero qualsiasi di volte in modalità ricorsiva (mostrata per prima dopo il nome della stanza) oppure in modalità ordinaria (mostrata per seconda dopo il nome della stanza).

Una stanza installata in modalità ricorsiva fa da modello che viene riempito automaticamente con altre stanze. Il suo schema è una griglia quadrata di caratteri; ogni carattere corrisponde al nome del tipo di stanza da installare in quella posizione.

Una stanza installata in modalità ordinaria assume la forma mostrata nel secondo schema sotto il nome della stanza. Lo schema è una griglia quadrata di muri (`#`) o spazi vuoti (`.`). Ogni stanza installata in modalità ordinaria ha una sola apertura su ciascuno dei suoi quattro muri esterni; queste fanno da porte attraverso cui si raggiungono le stanze adiacenti.

Per esempio:

```
Room "T":

92tt9
2929t
TTt2T
ttt29
99t9t

##.##
##..#
..#..
#...#
##.##


Room "t":

t9tt9
9t2tt
t9t9t
tt22t
9tt29

##.##
##..#
..#..
#..##
##.##


Room "9":

92229
ttt9t
t2ttt
t9t29
9tt9t

##.##
###.#
..#..
#.###
##.##


Room "2":

92299
222t2
222t2
9t222
29229

##.##
#..##
..#..
##..#
##.##
```

Sia in questo esempio sia nel tuo input reale, l'intero laboratorio consiste in una sola istanza della stanza `T` (i nomi delle stanze distinguono maiuscole e minuscole) installata in modalità ricorsiva.

Se installassi subito (in modalità ordinaria) ogni stanza richiesta dalla stanza `T`, la mappa 5x5 di nomi di stanze di `T` si espanderebbe in una mappa 25x25 di muri e pavimenti:

```
##.####.####.####.####.##
###.##..####..###..####.#
..#....#....#....#....#..
#.#####..##..###..###.###
##.####.####.####.####.##
##.####.####.####.####.##
#..#####.##..#####.###..#
..#....#....#....#....#..
##..##.#####..##.####..##
##.####.####.####.####.##
##.####.####.####.####.##
##..###..###..##..####..#
..#....#....#....#....#..
#...##...##..####..##...#
##.####.####.####.####.##
##.####.####.####.####.##
##..###..###..##..#####.#
..#....#....#....#....#..
#..###..###..####..##.###
##.####.####.####.####.##
##.####.####.####.####.##
###.####.###..####.###..#
..#....#....#....#....#..
#.####.####..###.####..##
##.####.####.####.####.##
```

Puoi entrare nel laboratorio partendo da qualsiasi spazio vuoto della colonna più a sinistra. Il reparto ricevimento in fondo al laboratorio si raggiunge arrivando su qualsiasi spazio vuoto della colonna più a destra. Dato che molti oggetti del treno sono piuttosto pesanti, dovrai trovare il percorso con il minor numero di passi; dato che molti oggetti del treno sono piuttosto ingombranti, puoi muoverti solo in su, in giù, a sinistra o a destra.

Nella mappa qui sopra, il numero minimo di passi per partire dalla colonna più a sinistra e raggiungere quella più a destra è `40`. Un modo per farlo è segnato qui, con la posizione di partenza indicata da `S` e ogni passo da `O`:

```
##.####.####.####.####.##
###.##..####..###..####.#
..#....#....#....#....#..
#.#####..##..###..###.###
##.####.####.####.####.##
##.####.####.####.####.##
#..#####.##..#####.###..#
..#....#....#....#....#..
##..##.#####..##.####..##
##.####.####.####.####.##
##.####.####.####.####.##
##..###..###..##..####..#
SO#OOOO#OOOO#....#OOOO#OO
#OOO##OOO##OO####OO##OOO#
##.####.####O####O####.##
##.####.####O####O####.##
##..###..###OO##OO#####.#
..#....#....#OOOO#....#..
#..###..###..####..##.###
##.####.####.####.####.##
##.####.####.####.####.##
###.####.###..####.###..#
..#....#....#....#....#..
#.####.####..###.####..##
##.####.####.####.####.##
```

Però questo da solo non darebbe al laboratorio abbastanza spazio. Prima devi eseguire l'espansione ricorsiva.

Per eseguire l'espansione ricorsiva, sostituisci ogni nome di stanza della mappa attuale con un'intera copia di quella stanza installata in modalità ricorsiva. Dato che parti da un'installazione ricorsiva della stanza `T`, la tua mappa iniziale (prima di qualsiasi espansione ricorsiva) è il primo schema subito sotto `Room "T":` nel tuo schema.

Quindi, in questo esempio, partiresti da questa mappa:

```
92tt9
2929t
TTt2T
ttt29
99t9t
```

Dopo una sola espansione ricorsiva avresti questa mappa molto più grande:

```
9222992299t9tt9t9tt992229
ttt9t222t29t2tt9t2ttttt9t
t2ttt222t2t9t9tt9t9tt2ttt
t9t299t222tt22ttt22tt9t29
9tt9t292299tt299tt299tt9t
92299922299229992229t9tt9
222t2ttt9t222t2ttt9t9t2tt
222t2t2ttt222t2t2tttt9t9t
9t222t9t299t222t9t29tt22t
292299tt9t292299tt9t9tt29
92tt992tt9t9tt99229992tt9
2929t2929t9t2tt222t22929t
TTt2TTTt2Tt9t9t222t2TTt2T
ttt29ttt29tt22t9t222ttt29
99t9t99t9t9tt292922999t9t
t9tt9t9tt9t9tt99229992229
9t2tt9t2tt9t2tt222t2ttt9t
t9t9tt9t9tt9t9t222t2t2ttt
tt22ttt22ttt22t9t222t9t29
9tt299tt299tt29292299tt9t
9222992229t9tt992229t9tt9
ttt9tttt9t9t2ttttt9t9t2tt
t2tttt2tttt9t9tt2tttt9t9t
t9t29t9t29tt22tt9t29tt22t
9tt9t9tt9t9tt299tt9t9tt29
```

Per ottenere la mappa finale, dopo aver eseguito tutte le espansioni ricorsive, devi ancora fare l'ultimo passaggio: installare in modalità ordinaria tutte le stanze della mappa. Nell'esempio, una sola espansione ricorsiva lascia una mappa 25x25; installando tutte quelle stanze in modalità ordinaria si ottiene una mappa 125x125! Qui ne è mostrato solo l'angolo in alto a sinistra:

```
##.####.####.####.####.####.####.####.####.####.####.####.####.####.## -->
###.##..###..###..#####.####.##..###..#####.####.###..####.###..###..#
..#....#....#....#....#....#....#....#....#....#....#....#....#....#..
#.#####..###..###..##.####.#####..###..##.####.####..###.####..###..##
##.####.####.####.####.####.####.####.####.####.####.####.####.####.##   M
##.####.####.####.####.####.####.####.####.####.####.####.####.####.##   o
##..###..###..####.###..##..###..###..####..##..#####.###..##..####..#   r
..#....#....#....#....#....#....#....#....#....#....#....#....#....#..   e
#..###..###..###.####..####..###..###..##..####..##.####..####..##..##
##.####.####.####.####.####.####.####.####.####.####.####.####.####.##   m
##.####.####.####.####.####.####.####.####.####.####.####.####.####.##   a
##..##..####..###..###..##..###..###..####..##..####..####.###..####.#   p
..#....#....#....#....#....#....#....#....#....#....#....#....#....#..
#..####..##..###..###..####..###..###..##..####..##..###.####..###.###   t
##.####.####.####.####.####.####.####.####.####.####.####.####.####.##   h
##.####.####.####.####.####.####.####.####.####.####.####.####.####.##   i
##..####.###..##..#####.####.###..##..###..###..####..###..##..###..##   s
..#....#....#....#....#....#....#....#....#....#....#....#....#....#..
#..###.####..####..##.####.####..####..###..###..##..###..####..###..#   w
##.####.####.####.####.####.####.####.####.####.####.####.####.####.##   a
##.####.####.####.####.####.####.####.####.####.####.####.####.####.##   y
###.###..###..####.###..##..#####.##..###..#####.####.###..###..##..##   !
..#....#....#....#....#....#....#....#....#....#....#....#....#....#..
#.####..###..###.####..####..##.#####..###..##.####.####..###..####..#
##.####.####.####.####.####.####.####.####.####.####.####.####.####.##
##.####.####.####.####.####.####.####.####.####.####.####.####.####.## -->

|                                                                    |
V                         More map this way!                         V
```

Ovviamente non è ancora abbastanza spazio. Dovrai invece partire da un'installazione ricorsiva della stanza `T`, eseguire in tutto otto espansioni ricorsive e poi installare ogni stanza in modalità ordinaria.

In questo esempio, senza espansioni ricorsive avresti una mappa 25x25, dopo un'espansione ricorsiva una mappa 125x125, ma dopo tutte e otto le espansioni ricorsive avresti una mappa 9765625x9765625!

Qui è mostrato solo l'angolo in alto a sinistra di quell'enorme mappa:

```
##.####.####.####.####.####.####.####.####.####.####.####.####.####.## -->
###.##..###..###..#####.####.##..###..#####.####.####.##..###..#####.#
..#....#....#....#....#....#....#....#....#....#....#....#....#....#..
#.#####..###..###..##.####.#####..###..##.####.####.#####..###..##.###
##.####.####.####.####.####.####.####.####.####.####.####.####.####.##   M
##.####.####.####.####.####.####.####.####.####.####.####.####.####.##   o
##..###..###..####.###..##..###..###..####..##..###..###..###..####..#   r
..#....#....#....#....#....#....#....#....#....#....#....#....#....#..   e
#..###..###..###.####..####..###..###..##..####..###..###..###..##..##
##.####.####.####.####.####.####.####.####.####.####.####.####.####.##   m
##.####.####.####.####.####.####.####.####.####.####.####.####.####.##   a
##..##..####..###..###..##..###..###..####..##..###..###..###..####..#   p
..#....#....#....#....#....#....#....#....#....#....#....#....#....#..
#..####..##..###..###..####..###..###..##..####..###..###..###..##..##   t
##.####.####.####.####.####.####.####.####.####.####.####.####.####.##   h
##.####.####.####.####.####.####.####.####.####.####.####.####.####.##   i
##..####.###..##..#####.####.###..##..###..###..#####.###..##..###..##   s
..#....#....#....#....#....#....#....#....#....#....#....#....#....#..
#..###.####..####..##.####.####..####..###..###..##.####..####..###..#   w
##.####.####.####.####.####.####.####.####.####.####.####.####.####.##   a
##.####.####.####.####.####.####.####.####.####.####.####.####.####.##   y
###.###..###..####.###..##..#####.##..###..#####.##..#####.##..###..##   !
..#....#....#....#....#....#....#....#....#....#....#....#....#....#..
#.####..###..###.####..####..##.#####..###..##.#####..##.#####..###..#
##.####.####.####.####.####.####.####.####.####.####.####.####.####.##
##.####.####.####.####.####.####.####.####.####.####.####.####.####.## -->

|                                                                    |
V                         More map this way!                         V
```

Una volta ottenuta la mappa completamente espansa, devi trovare il numero minimo di passi necessari per andare da una qualsiasi posizione della colonna più a sinistra (la porta d'ingresso) a una qualsiasi posizione della colonna più a destra (il reparto ricevimento). Nell'esempio servirebbero `19472200` passi.

**Parti da un'installazione ricorsiva della stanza `T`, esegui in tutto otto espansioni ricorsive e poi installa in modalità ordinaria ogni stanza della mappa risultante. Qual è il numero minimo di passi per andare da uno spazio vuoto della colonna più a sinistra a uno spazio vuoto della colonna più a destra?**

> La risposta al tuo puzzle è stata `904690662860112`.

## Parte seconda

Camminando tra le stanze del laboratorio apparentemente infinito, passi accanto a Elfi che lavorano in ogni genere di postazione, preparando ogni genere di regalo. Meno male che sei arrivato in tempo: molti di loro sembrano davvero a corto di provviste.

Agli Elfi che costruiscono batterie e libri sul meteo è quasi finito il tuono.

Gli Elfi che fanno candele e saponi sono a corto di petricore.

Gli Elfi che preparano kit scientifici, computer e bacchette magiche hanno chiaramente bisogno di altri neutrini, fumo magico e polvere di fata.

Gli Elfi che fabbricano i dadi per i giochi da tavolo e i giochi di ruolo sembrano certi di non avere più incertezza quantistica.

Agli Elfi che lavorano a progetti di matematica e di arte molto belli mancano chiaramente abbastanza parabole e pi greco.

C'è perfino un gruppo di Elfi che costruisce sensori, orologi e unità di memoria di lusso con la loro scorta limitata di cristalli del tempo!

Tu e gli Elfi del treno raggiungete finalmente il reparto ricevimento, dopo una camminata che sembra durata un'eternità. Guardandoti intorno, l'unica cosa di cui il reparto sembra avere in abbondanza è la magia del Natale. Devi solo consegnare tutto il resto.

Hai abbastanza stelle per consegnare le provviste.
