# Giorno 11: Il magazzino sconfinato

## Parte prima

Gli Elfi fermano il treno davanti a un enorme deposito che sembra non finire mai. Vista la vicinanza al complesso del Polo Nord, qui è stata sistemata una grande quantità di cose utili. Oggi gli Elfi devono solo prendere la copia cartacea ufficiale del Polo Nord di pi greco.

Entrate tutti e trovate il responsabile di turno del magazzino. Vi spiega che di recente il maltempo ha fatto cadere un albero lì vicino, che ha abbattuto le linee elettriche del deposito. Sono riusciti a ripararle, ma la breve interruzione di corrente ha dato a una delle Elfe l'occasione di fare una passeggiata, durante la quale ha trovato un sasso particolarmente bello. Quando ha riportato il sasso, un altro Elfo si è entusiasmato un po' troppo, spaventando un altro Elfo ancora dall'altra parte del magazzino, che ha rovesciato il caffè sull'unico computer abbastanza vecchio da far girare il software logistico che tiene traccia di dove si trovano gli oggetti.

Hanno una copia di riserva del software logistico (il tuo input del puzzle), ma nessun computer su cui farlo girare. Per fortuna il responsabile ricorda che la copia cartacea ufficiale di pi greco è l'oggetto numero `2026`. Dovresti poter dare quel numero al software per ottenere la posizione di pi greco.

Il software logistico gira su un computer che ha un solo registro, chiamato accumulatore, o `acc` in breve. Il software è scritto in un linguaggio assembly semplice ma insolito, che ha solo due istruzioni:

- `acc = acc + X` prende il valore attuale dell'accumulatore, ci aggiunge `X` e salva il risultato di nuovo nell'accumulatore.
- `acc = X - acc` prende il valore `X`, ci sottrae il valore dell'accumulatore e salva il risultato nell'accumulatore.

Quindi, se l'accumulatore contiene `11`, l'istruzione `acc = acc + -3` lo porterebbe a `8`. Dopo di che, l'istruzione `acc = 93 - acc` lo porterebbe a `85`.

Facoltativamente, ogni istruzione può essere modificata da una sola espressione condizionale, scritta dopo l'istruzione. La condizione può avere una di queste due forme:

- `... if acc < Y` significa che l'istruzione viene eseguita solo se il valore dell'accumulatore è minore di `Y`.
- `... if acc > Y` significa che l'istruzione viene eseguita solo se il valore dell'accumulatore è maggiore di `Y`.

Quindi, se l'accumulatore parte dal valore `90`, eseguire l'istruzione `acc = acc + 10 if acc < 100` porterebbe l'accumulatore a `100`. Se la stessa istruzione venisse eseguita una seconda volta non farebbe nulla, lasciando `100` nell'accumulatore.

Per esempio, supponi di avere il seguente software logistico:

```
acc = acc + 48 if acc < 460
acc = 1538 - acc
acc = 2109 - acc if acc > 1055
acc = acc + 513
acc = acc + -8 if acc > 1554
acc = 3937 - acc
acc = 4773 - acc if acc > 2385
acc = acc + 1 if acc > 2380
acc = 4765 - acc if acc < 2382
acc = acc + -1 if acc < 2384
acc = 4769 - acc if acc < 2385
acc = acc + -359
```

Per eseguire il programma, inizializza l'accumulatore con il numero dell'oggetto che vuoi trovare, `2026`. Poi esegui ogni istruzione dall'alto verso il basso. Alla fine l'accumulatore conterrà l'ID della posizione in cui è conservato quell'oggetto.

Nell'esempio precedente, eseguire il software logistico sull'oggetto numero `2026` produce l'ID di posizione `3545`.

**Quale ID di posizione riporta il software logistico per l'oggetto numero `2026`?**

> La risposta al tuo puzzle è stata `7647170`.

## Parte seconda

Tu e gli altri Elfi vi dirigete verso la posizione che hai individuato. Però, invece della copia cartacea ufficiale di pi greco del Polo Nord, trovate solo un libro intitolato "Manuale d'uso del software logistico del magazzino".

Secondo il manuale, qualcuno ricordava male cosa fa davvero il software logistico. Invece di prendere il numero di un oggetto e restituire l'ID della sua posizione, il software prende l'ID di una posizione e restituisce il numero dell'oggetto conservato lì.

Gli ID di posizione sono numeri interi, ma per il resto non hanno vincoli: possono anche essere negativi! Agli Elfi serve la copia cartacea completa di pi greco e non possono permettersi di perderne nessun pezzo, quindi devi trovare tutti gli ID di posizione che producono il numero dell'oggetto della copia cartacea, `2026`.

Nell'esempio precedente ci sono esattamente `40` ID di posizione che producono l'oggetto numero `2026`:

```
412, 415, 416, 421, 422, 423, 424, 429, 430, 433, 438, 441, 442, 447,
448, 449, 450, 455, 456, 459, 460, 463, 464, 469, 470, 471, 472, 477,
478, 481, 486, 489, 490, 495, 496, 497, 498, 503, 504, 507
```

**Quanti ID di posizione producono l'oggetto numero `2026`?**

> La risposta al tuo puzzle è stata `210288458120528`.
