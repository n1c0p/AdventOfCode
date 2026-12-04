# Giorno 3: La foresta nebbiosa

## Parte prima

Il treno si ferma in una grande foresta avvolta nella nebbia. Gli Elfi sono qui per il petricore, e hanno bisogno del petricore della migliore qualità possibile. Il petricore migliore proviene dalle foreste naturali, ma gli Elfi non riescono a ricordare se questa parte della foresta sia naturale o artificiale.

I protocolli locali di rimboschimento prevedono che gli alberi delle foreste artificiali siano piantati a distanze abbastanza regolari, il che a volte li fa comparire in disposizioni prevedibili. Anche se la foresta è stata lasciata incustodita per un po', a volte queste disposizioni prevedibili si possono ancora riconoscere.

Ed è qui che entri in gioco tu. Gli Elfi ti consegnano una mappa di tutti gli alberi della zona (il tuo input del puzzle).

La mappa è una griglia in cui ogni posizione contiene un albero (`#`) oppure solo terreno (`.`). Il tuo compito è contare quante volte quattro alberi si trovano esattamente ai quattro vertici di un quadrato allineato alla griglia.

Per esempio, ciascuna di queste piccole mappe contiene un quadrato:

```
#...#
.....
.....
.....
#...#
```

```
.#..#
.....
.....
.#..#
.....
```

```
.....
.....
.##..
.##..
.....
```

```
#.###
.##.#
##.##
.#.#.
.##.#
```

Queste mappe contengono ciascuna due quadrati:

```
#..#
.##.
.##.
#..#
```

```
#...#
.....
..#.#
.....
#.#.#
```

```
#...#..
.......
..#...#
.......
#...#..
.......
..#...#
```

```
.##..
.##.#
.....
#.##.
..##.
```

Questa mappa contiene 5 quadrati (quattro piccoli e uno grande):

```
#.#.#
.....
#.#.#
.....
#.#.#
```

Questa mappa contiene 30 quadrati:

```
#####
#####
#####
#####
#####
```

**Analizza la mappa di tutti gli alberi della zona. Quanti quadrati contiene la mappa?**

> La risposta al tuo puzzle è stata `382`.

## Parte seconda

Mentre stai finendo la tua analisi, uno degli Elfi ti fa notare che i protocolli locali di rimboschimento in realtà non richiedono che gli alberi siano piantati allineati alla griglia. I quadrati risultanti potrebbero essere ruotati!

Il tuo compito è di nuovo contare i quadrati, ma questa volta dovrai includere i quadrati con qualsiasi rotazione. Per esempio, ciascuna di queste mappe contiene un quadrato:

```
#...#
.....
.....
.....
#...#
```

```
.#...
....#
.....
#....
...#.
```

```
..#..
.....
#...#
.....
..#..
```

```
....#..
.......
#......
.......
......#
.......
..#....
```

Queste mappe contengono ciascuna 6 quadrati (quattro quadrati piccoli, un quadrato medio e un quadrato grande):

```
#..#..#
.......
.......
#..#..#
.......
.......
#..#..#
```

```
..#....
....#..
.#....#
...#...
#....#.
..#....
....#..
```

Questa mappa contiene 5 quadrati:

```
#.###
.##.#
##.##
.#.#.
.##.#
```

Questa mappa contiene 196 quadrati:

```
#######
#######
#######
#######
#######
#######
#######
```

**Analizza di nuovo la tua mappa. Ammettendo quadrati ruotati, quanti quadrati contiene la mappa?**

> La risposta al tuo puzzle è stata `1865`.
