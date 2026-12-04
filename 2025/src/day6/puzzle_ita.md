# Giorno 6: Compattatore di rifiuti

Dopo aver aiutato gli Elfi in cucina, ti stavi prendendo una pausa e li aiutavi a ricreare la scena di un film quando, con troppo entusiasmo, ti sei buttato nello scivolo dei rifiuti!

Dopo una breve caduta, ti ritrovi in un compattatore di rifiuti. Purtroppo la porta è stata sigillata magneticamente.

Mentre cerchi una via d'uscita, ti si avvicina una famiglia di cefalopodi! Sono abbastanza sicuri di riuscire ad aprire la porta, ma ci vorrà un po' di tempo. Mentre aspetti, si chiedono se puoi aiutare la cefalopode più piccola con i compiti di matematica.

## Parte prima

La matematica dei cefalopodi non sembra poi così diversa da quella normale. Il foglio di esercizi (il tuo input del puzzle) è composto da un elenco di problemi; ogni problema ha un gruppo di numeri che devono essere sommati (`+`) o moltiplicati (`*`) tra loro.

Tuttavia, i problemi sono disposti in modo un po' strano: sembrano presentati uno accanto all'altro in un lunghissimo elenco orizzontale. Per esempio:

```
123 328  51 64
 45 64  387 23
  6 98  215 314
*   +   *   +
```

I numeri di ciascun problema sono disposti in verticale; in fondo al problema c'è il simbolo dell'operazione da eseguire. I problemi sono separati da un'intera colonna di soli spazi. L'allineamento a sinistra o a destra dei numeri all'interno di ciascun problema può essere ignorato.

Quindi, questo foglio contiene quattro problemi:

- `123` * `45` * `6` = **`33210`**
- `328` + `64` + `98` = **`490`**
- `51` * `387` * `215` = **`4243455`**
- `64` + `23` + `314` = **`401`**

Per verificare il proprio lavoro, agli studenti cefalopodi viene fornito il totale complessivo ottenuto sommando tutte le risposte dei singoli problemi. In questo foglio, il totale complessivo è `33210` + `490` + `4243455` + `401` = **`4277556`**.

Naturalmente, il foglio vero è molto più largo. Dovrai assicurarti di srotolarlo completamente per poter leggere chiaramente i problemi.

**Risolvi i problemi del foglio di esercizi. Qual è il totale complessivo ottenuto sommando tutte le risposte dei singoli problemi?**

> La risposta al tuo puzzle è stata `5667835681547`.

## Parte seconda

I cefalopodi adulti tornano a vedere come procedono le cose. Quando vedono che il tuo totale complessivo non corrisponde a quello previsto dal foglio, si rendono conto di aver dimenticato di spiegarti come si legge la matematica dei cefalopodi.

La matematica dei cefalopodi si scrive da destra a sinistra, per colonne. Ogni numero occupa una propria colonna, con la cifra più significativa in alto e quella meno significativa in basso. (I problemi sono ancora separati da una colonna di soli spazi, e il simbolo in fondo al problema è ancora l'operatore da usare.)

Ecco di nuovo il foglio di esempio:

```
123 328  51 64
 45 64  387 23
  6 98  215 314
*   +   *   +
```

Leggendo i problemi da destra a sinistra, una colonna alla volta, i problemi diventano piuttosto diversi:

- Il problema più a destra è `4` + `431` + `623` = **`1058`**
- Il secondo problema da destra è `175` * `581` * `32` = **`3253600`**
- Il terzo problema da destra è `8` + `248` + `369` = **`625`**
- Infine, il problema più a sinistra è `356` * `24` * `1` = **`8544`**

Ora il totale complessivo è `1058` + `3253600` + `625` + `8544` = **`3263827`**.

**Risolvi di nuovo i problemi del foglio di esercizi. Qual è il totale complessivo ottenuto sommando tutte le risposte dei singoli problemi?**

> La risposta al tuo puzzle è stata `9434900032651`.
