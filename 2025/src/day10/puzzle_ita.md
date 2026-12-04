# Giorno 10: Fabbrica

Proprio dall'altra parte del corridoio trovi una grande fabbrica. Per fortuna, gli Elfi qui hanno un sacco di tempo per decorare. Purtroppo, è perché le macchine della fabbrica sono tutte spente e nessuno degli Elfi riesce a capire la procedura di inizializzazione.

## Parte prima

Gli Elfi hanno il manuale delle macchine, ma la sezione che descrive la procedura di inizializzazione è stata mangiata da uno Shiba Inu. Del manuale restano solo alcuni diagrammi delle spie luminose, gli schemi di collegamento dei pulsanti e i requisiti di joltaggio di ciascuna macchina.

Per esempio:

```
[.##.] (3) (1,3) (2) (2,3) (0,2) (0,1) {3,5,4,7}
[...#.] (0,2,3,4) (2,3) (0,4) (0,1,2) (1,2,3,4) {7,5,12,7,2}
[.###.#] (0,1,2,3,4) (0,3,4) (0,1,2,4,5) (1,2) {10,11,11,5,10,5}
```

Il manuale descrive una macchina per riga. Ogni riga contiene un singolo diagramma delle spie luminose tra `[parentesi quadre]`, uno o più schemi di collegamento dei pulsanti tra `(parentesi tonde)` e i requisiti di joltaggio tra `{parentesi graffe}`.

Per avviare una macchina, le sue spie luminose devono corrispondere a quelle mostrate nel diagramma, dove `.` significa spenta e `#` significa accesa. La macchina ha il numero di spie luminose mostrato, ma inizialmente sono tutte spente.

Quindi, un diagramma delle spie luminose come `[.##.]` significa che la macchina ha quattro spie luminose inizialmente spente e che l'obiettivo è configurare simultaneamente la prima spia come spenta, la seconda come accesa, la terza come accesa e la quarta come spenta.

Puoi commutare lo stato delle spie luminose premendo uno qualsiasi dei pulsanti elencati. Ogni pulsante elenca quali spie luminose commuta, dove `0` indica la prima spia, `1` la seconda, e così via. Quando premi un pulsante, ciascuna spia elencata si accende (se era spenta) o si spegne (se era accesa). Devi premere ogni pulsante un numero intero di volte; non esiste "mezza pressione" (né puoi premere un pulsante un numero negativo di volte).

Quindi, uno schema di collegamento come `(0,3,4)` significa che ogni volta che premi quel pulsante, la prima, la quarta e la quinta spia luminosa commutano tra accesa e spenta. Se le spie luminose fossero `[#.....]`, premendo il pulsante diventerebbero invece `[...##.]`.

Dato che nessuna delle macchine è in funzione, i requisiti di joltaggio sono irrilevanti e possono essere tranquillamente ignorati.

Puoi premere ogni pulsante quante volte vuoi. Tuttavia, per risparmiare tempo, dovrai determinare il **minor numero totale di pressioni** necessario per configurare correttamente tutte le spie luminose di tutte le macchine della tua lista.

Ci sono diversi modi per configurare correttamente la prima macchina:

```
[.##.] (3) (1,3) (2) (2,3) (0,2) (0,1) {3,5,4,7}
```

- Potresti premere i primi tre pulsanti una volta ciascuno, per un totale di `3` pressioni.
- Potresti premere `(1,3)` una volta, `(2,3)` una volta e `(0,1)` due volte, per un totale di `4` pressioni.
- Potresti premere tutti i pulsanti tranne `(1,3)` una volta ciascuno, per un totale di `5` pressioni.

Tuttavia, il minor numero di pressioni necessario è `2`. Un modo per farlo è premere gli ultimi due pulsanti (`(0,2)` e `(0,1)`) una volta ciascuno.

La seconda macchina può essere configurata con appena `3` pressioni:

```
[...#.] (0,2,3,4) (2,3) (0,4) (0,1,2) (1,2,3,4) {7,5,12,7,2}
```

Un modo per riuscirci è premere gli ultimi tre pulsanti (`(0,4)`, `(0,1,2)` e `(1,2,3,4)`) una volta ciascuno.

La terza macchina ha in totale sei spie luminose che devono essere configurate correttamente:

```
[.###.#] (0,1,2,3,4) (0,3,4) (0,1,2,4,5) (1,2) {10,11,11,5,10,5}
```

Il minor numero di pressioni necessario per configurarla correttamente è `2`; un modo per farlo è premere i pulsanti `(0,3,4)` e `(0,1,2,4,5)` una volta ciascuno.

Quindi, il minor numero di pressioni necessario per configurare correttamente le spie luminose di tutte le macchine è `2` + `3` + `2` = `7`.

**Analizza il diagramma delle spie luminose e gli schemi di collegamento dei pulsanti di ogni macchina. Qual è il minor numero di pressioni necessario per configurare correttamente le spie luminose di tutte le macchine?**

> La risposta al tuo puzzle è stata `401`.

## Parte seconda

Tutte le macchine stanno cominciando ad accendersi! Ora è il momento di preoccuparsi dei requisiti di joltaggio.

Ogni macchina deve essere configurata esattamente ai livelli di joltaggio specificati per funzionare correttamente. Sotto i pulsanti di ogni macchina c'è una grande leva che puoi usare per far sì che i pulsanti, invece di configurare le spie luminose, aumentino i livelli di joltaggio. (Ignora i diagrammi delle spie luminose.)

Ogni macchina ha un insieme di contatori numerici che tengono traccia dei suoi livelli di joltaggio, un contatore per ogni requisito di joltaggio. Inizialmente i contatori sono tutti impostati a zero.

Quindi, requisiti di joltaggio come `{3,5,4,7}` significano che la macchina ha quattro contatori inizialmente a `0` e che l'obiettivo è configurare simultaneamente il primo contatore a `3`, il secondo a `5`, il terzo a `4` e il quarto a `7`.

Gli schemi di collegamento dei pulsanti sono ancora rilevanti: in questa nuova modalità di configurazione del joltaggio, ogni pulsante indica ora quali contatori influenza, dove `0` indica il primo contatore, `1` il secondo, e così via. Quando premi un pulsante, ogni contatore elencato aumenta di `1`.

Quindi, uno schema di collegamento come `(1,3)` significa che ogni volta che premi quel pulsante, il secondo e il quarto contatore aumentano ciascuno di `1`. Se i livelli di joltaggio attuali fossero `{0,1,2,3}`, premendo il pulsante diventerebbero `{0,2,2,4}`.

Puoi premere ogni pulsante quante volte vuoi. Tuttavia, il tuo dito comincia a far male per tutte queste pressioni, quindi dovrai determinare il **minor numero totale di pressioni** necessario per configurare i contatori dei livelli di joltaggio di ogni macchina in modo che corrispondano ai requisiti di joltaggio specificati.

Considera di nuovo l'esempio di prima:

```
[.##.] (3) (1,3) (2) (2,3) (0,2) (0,1) {3,5,4,7}
[...#.] (0,2,3,4) (2,3) (0,4) (0,1,2) (1,2,3,4) {7,5,12,7,2}
[.###.#] (0,1,2,3,4) (0,3,4) (0,1,2,4,5) (1,2) {10,11,11,5,10,5}
```

Configurare i contatori della prima macchina richiede un minimo di `10` pressioni. Un modo per farlo è premere `(3)` una volta, `(1,3)` tre volte, `(2,3)` tre volte, `(0,2)` una volta e `(0,1)` due volte.

Configurare i contatori della seconda macchina richiede un minimo di `12` pressioni. Un modo per farlo è premere `(0,2,3,4)` due volte, `(2,3)` cinque volte e `(0,1,2)` cinque volte.

Configurare i contatori della terza macchina richiede un minimo di `11` pressioni. Un modo per farlo è premere `(0,1,2,3,4)` cinque volte, `(0,1,2,4,5)` cinque volte e `(1,2)` una volta.

Quindi, il minor numero di pressioni necessario per configurare correttamente i contatori dei livelli di joltaggio di tutte le macchine è `10` + `12` + `11` = `33`.

**Analizza i requisiti di joltaggio e gli schemi di collegamento dei pulsanti di ogni macchina. Qual è il minor numero di pressioni necessario per configurare correttamente i contatori dei livelli di joltaggio di tutte le macchine?**

> La risposta al tuo puzzle è stata `15017`.
