# Giorno 4: Il reparto stampa

## Parte prima

Prendi la scala mobile e scendi fino al reparto stampa. Si stanno chiaramente preparando per il Natale: ci sono grandi rotoli di carta ovunque, e c'è persino un'enorme stampante nell'angolo (per gestire i lavori di stampa davvero grandi).

Decorare qui sarà facile: possono farsi le decorazioni da soli. Quello che ti serve davvero è un modo per addentrarti ancora di più nella base del Polo Nord mentre gli ascensori sono fuori servizio.

"In realtà, forse possiamo aiutarti noi," risponde uno degli Elfi quando chiedi aiuto. "Siamo abbastanza sicuri che dall'altra parte della parete di fondo ci sia una mensa. Se riuscissimo a sfondare la parete, potresti proseguire. Peccato che i nostri muletti siano tutti così impegnati a spostare quei grandi rotoli di carta."

Se riesci a ottimizzare il lavoro dei muletti, forse avranno un po' di tempo libero per sfondare la parete.

I rotoli di carta (`@`) sono disposti su una grande griglia; gli Elfi hanno persino un pratico schema (il tuo input del puzzle) che indica dove si trova ogni cosa.

Per esempio:

```
..@@.@@@@.
@@@.@.@.@@
@@@@@.@.@@
@.@@@@..@.
@@.@@@@.@@
.@@@@@@@.@
.@.@.@.@@@
@.@@@.@@@@
.@@@@@@@@.
@.@.@@@.@.
```

I muletti possono accedere a un rotolo di carta solo se ci sono **meno di quattro rotoli di carta** nelle otto posizioni adiacenti. Se riesci a capire a quali rotoli di carta possono accedere i muletti, passeranno meno tempo a cercare e più tempo a sfondare la parete verso la mensa.

In questo esempio, ci sono `13` rotoli di carta a cui può accedere un muletto (contrassegnati con `x`):

```
..xx.xx@x.
x@@.@.@.@@
@@@@@.x.@@
@.@@@@..@.
x@.@@@@.@x
.@@@@@@@.@
.@.@.@.@@@
x.@@@.@@@@
.@@@@@@@@.
x.x.@@@.x.
```

**Considera lo schema completo delle posizioni dei rotoli di carta. A quanti rotoli di carta può accedere un muletto?**

> La risposta al tuo puzzle è stata `1508`.

## Parte seconda

Ora gli Elfi hanno solo bisogno di aiuto per accedere a quanta più carta possibile.

Una volta che un muletto può accedere a un rotolo di carta, questo può essere rimosso. Una volta rimosso un rotolo di carta, i muletti potrebbero riuscire ad accedere ad altri rotoli, che potrebbero a loro volta essere rimossi. Quanti rotoli di carta in totale potrebbero rimuovere gli Elfi se continuano a ripetere questo processo?

Partendo dallo stesso esempio di prima, ecco un modo per rimuovere quanti più rotoli di carta possibile, usando una `@` evidenziata per indicare che un rotolo di carta sta per essere rimosso e usando una `x` per indicare che un rotolo di carta è appena stato rimosso:

Stato iniziale:

```
..@@.@@@@.
@@@.@.@.@@
@@@@@.@.@@
@.@@@@..@.
@@.@@@@.@@
.@@@@@@@.@
.@.@.@.@@@
@.@@@.@@@@
.@@@@@@@@.
@.@.@@@.@.
```

Rimuovi `13` rotoli di carta:

```
..xx.xx@x.
x@@.@.@.@@
@@@@@.x.@@
@.@@@@..@.
x@.@@@@.@x
.@@@@@@@.@
.@.@.@.@@@
x.@@@.@@@@
.@@@@@@@@.
x.x.@@@.x.
```

Rimuovi `12` rotoli di carta:

```
.......x..
.@@.x.x.@x
x@@@@...@@
x.@@@@..x.
.@.@@@@.x.
.x@@@@@@.x
.x.@.@.@@@
..@@@.@@@@
.x@@@@@@@.
....@@@...
```

Rimuovi `7` rotoli di carta:

```
..........
.x@.....x.
.@@@@...xx
..@@@@....
.x.@@@@...
..@@@@@@..
...@.@.@@x
..@@@.@@@@
..x@@@@@@.
....@@@...
```

Rimuovi `5` rotoli di carta:

```
..........
..x.......
.x@@@.....
..@@@@....
...@@@@...
..x@@@@@..
...@.@.@@.
..x@@.@@@x
...@@@@@@.
....@@@...
```

Rimuovi `2` rotoli di carta:

```
..........
..........
..x@@.....
..@@@@....
...@@@@...
...@@@@@..
...@.@.@@.
...@@.@@@.
...@@@@@x.
....@@@...
```

Rimuovi `1` rotolo di carta:

```
..........
..........
...@@.....
..x@@@....
...@@@@...
...@@@@@..
...@.@.@@.
...@@.@@@.
...@@@@@..
....@@@...
```

Rimuovi `1` rotolo di carta:

```
..........
..........
...x@.....
...@@@....
...@@@@...
...@@@@@..
...@.@.@@.
...@@.@@@.
...@@@@@..
....@@@...
```

Rimuovi `1` rotolo di carta:

```
..........
..........
....x.....
...@@@....
...@@@@...
...@@@@@..
...@.@.@@.
...@@.@@@.
...@@@@@..
....@@@...
```

Rimuovi `1` rotolo di carta:

```
..........
..........
..........
...x@@....
...@@@@...
...@@@@@..
...@.@.@@.
...@@.@@@.
...@@@@@..
....@@@...
```

Fermati quando i muletti non possono più accedere ad alcun rotolo di carta. In questo esempio, si possono rimuovere in totale `43` rotoli di carta.

**Parti dal tuo schema originale. Quanti rotoli di carta in totale possono essere rimossi dagli Elfi e dai loro muletti?**

> La risposta al tuo puzzle è stata `8538`.
