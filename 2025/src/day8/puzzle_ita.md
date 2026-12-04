# Giorno 8: Parco giochi

Forte della tua nuova conoscenza sulla manutenzione dei teletrasporti, sali con sicurezza sulla piattaforma del teletrasporto riparato.

Ti rimaterializzi su una piattaforma di teletrasporto sconosciuta e ti ritrovi in un vasto spazio sotterraneo che contiene un gigantesco parco giochi!

Dall'altra parte del parco giochi, un gruppo di Elfi sta lavorando all'allestimento di un ambizioso progetto di decorazioni natalizie. Con un attento sistema di funi, hanno sospeso un gran numero di piccole scatole di derivazione elettrica.

## Parte prima

Il loro piano è collegare le scatole di derivazione con lunghe file di luci. La maggior parte delle scatole di derivazione non fornisce elettricità; tuttavia, quando due scatole di derivazione sono collegate da una fila di luci, l'elettricità può passare tra quelle due scatole.

Gli Elfi stanno cercando di capire quali scatole di derivazione collegare affinché l'elettricità possa raggiungerle tutte. Hanno persino un elenco delle posizioni di tutte le scatole di derivazione nello spazio 3D (il tuo input del puzzle).

Per esempio:

```
162,817,812
57,618,57
906,360,560
592,479,940
352,342,300
466,668,158
542,29,236
431,825,988
739,650,466
52,470,668
216,146,977
819,987,18
117,168,530
805,96,715
346,949,466
970,615,88
941,993,340
862,61,35
984,92,344
425,690,689
```

Questo elenco descrive la posizione di 20 scatole di derivazione, una per riga. Ogni posizione è data come coordinate `X,Y,Z`. Quindi, la prima scatola di derivazione dell'elenco si trova in `X=162`, `Y=817`, `Z=812`.

Per risparmiare sulle file di luci, gli Elfi vorrebbero concentrarsi sul collegare le coppie di scatole di derivazione più vicine possibile secondo la distanza in linea retta. In questo esempio, le due scatole di derivazione più vicine tra loro sono `162,817,812` e `425,690,689`.

Collegando queste due scatole di derivazione, poiché l'elettricità può scorrere tra di esse, diventano parte dello stesso circuito. Dopo averle collegate, c'è un unico circuito che contiene due scatole di derivazione, e le restanti 18 scatole restano ciascuna nel proprio circuito individuale.

Ora, le due scatole di derivazione più vicine tra loro ma non ancora collegate direttamente sono `162,817,812` e `431,825,988`. Dopo averle collegate, poiché `162,817,812` è già collegata a un'altra scatola, c'è ora un unico circuito che contiene tre scatole di derivazione, più altri 17 circuiti che contengono una scatola ciascuno.

Le prossime due scatole di derivazione da collegare sono `906,360,560` e `805,96,715`. Dopo averle collegate, c'è un circuito che contiene 3 scatole di derivazione, un circuito che ne contiene 2 e 15 circuiti che contengono una scatola ciascuno.

Le due scatole successive sono `431,825,988` e `425,690,689`. Poiché queste due scatole di derivazione erano già nello stesso circuito, non succede nulla!

Questo processo continua per un po', e gli Elfi temono di non avere abbastanza prolunghe per tutti questi circuiti. Vorrebbero sapere quanto saranno grandi i circuiti.

Dopo aver effettuato i dieci collegamenti più corti, ci sono 11 circuiti: un circuito che contiene **`5`** scatole di derivazione, un circuito che ne contiene **`4`**, due circuiti che ne contengono **`2`** ciascuno e sette circuiti che contengono ciascuno una sola scatola. Moltiplicando tra loro le dimensioni dei tre circuiti più grandi (5, 4 e uno dei circuiti di dimensione 2) si ottiene **`40`**.

Il tuo elenco contiene molte scatole di derivazione; collega tra loro le **`1000`** coppie di scatole di derivazione più vicine. **Dopodiché, cosa ottieni moltiplicando tra loro le dimensioni dei tre circuiti più grandi?**

> La risposta al tuo puzzle è stata `54600`.

## Parte seconda

Gli Elfi avevano ragione: le prolunghe non bastano di certo. Dovrai continuare a collegare le scatole di derivazione finché non faranno tutte parte di un unico grande circuito.

Proseguendo con l'esempio precedente, il primo collegamento che fa sì che tutte le scatole di derivazione formino un unico circuito è quello tra le scatole in `216,146,977` e `117,168,530`. Gli Elfi devono sapere quanto distano dal muro queste scatole di derivazione per scegliere la prolunga giusta; moltiplicando le coordinate X di queste due scatole (`216` e `117`) si ottiene `25272`.

**Continua a collegare tra loro le coppie di scatole di derivazione non ancora collegate più vicine, finché non saranno tutte nello stesso circuito. Cosa ottieni moltiplicando tra loro le coordinate X delle ultime due scatole di derivazione che devi collegare?**

> La risposta al tuo puzzle è stata `107256172`.
