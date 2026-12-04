# Giorno 12: Piantagione di alberi di Natale

Il tempo sta quasi per scadere, ma non può essere rimasto molto da decorare. Anche se qui non ci sono scale, ascensori, scale mobili, tunnel, scivoli, teletrasporti, pali dei pompieri o condotti che ti portino più in profondità nella base del Polo Nord, c'è un condotto di ventilazione. Ti ci butti dentro.

Dopo qualche minuto di sballottamenti, sbuchi in una grande caverna ben illuminata piena di alberi di Natale!

Ci sono alcuni Elfi che decorano freneticamente prima della scadenza. Pensano di riuscire a finire la maggior parte del lavoro, ma l'unica cosa che li preoccupa sono i regali per tutti i giovani Elfi che vivono qui al Polo Nord. È un'antica tradizione mettere i regali sotto gli alberi, ma gli Elfi temono che non ci staranno.

## Parte prima

I regali hanno alcune forme standard, ma molto strane. Le forme e le regioni in cui devono entrare sono tutte misurate in unità standard. Per essere esteticamente gradevoli, i regali devono essere collocati nelle regioni seguendo una griglia bidimensionale standardizzata di unità; inoltre non puoi impilare i regali.

Come sempre, gli Elfi hanno per te un riepilogo della situazione (il tuo input del puzzle). Innanzitutto, contiene una lista delle forme dei regali. In secondo luogo, contiene le dimensioni della regione sotto ogni albero e una lista con il numero di regali di ciascuna forma che devono entrare in quella regione. Per esempio:

```
0:
###
##.
##.

1:
###
##.
.##

2:
.##
###
##.

3:
##.
###
##.

4:
###
#..
###

5:
###
.#.
###

4x4: 0 0 0 0 2 0
12x5: 1 0 1 0 2 2
12x5: 1 0 1 0 3 2
```

La prima sezione elenca le forme standard dei regali. Per comodità, ogni forma inizia con il suo indice e i due punti; poi la forma è mostrata visivamente, dove `#` fa parte della forma e `.` no.

La seconda sezione elenca le regioni sotto gli alberi. Ogni riga inizia con la larghezza e la lunghezza della regione; `12x5` significa che la regione è larga `12` unità e lunga `5` unità. Il resto della riga descrive i regali che devono entrare in quella regione elencando la quantità di regali di ciascuna forma; `1 0 1 0 3 2` significa che devi far entrare un regalo con forma di indice `0`, nessun regalo con forma di indice `1`, un regalo con forma di indice `2`, nessun regalo con forma di indice `3`, tre regali con forma di indice `4` e due regali con forma di indice `5`.

I regali possono essere ruotati e capovolti secondo necessità per farli entrare nello spazio disponibile, ma devono sempre essere collocati perfettamente sulla griglia. Le forme non possono sovrapporsi (cioè, le parti `#` di due regali diversi non possono occupare la stessa posizione sulla griglia), ma possono incastrarsi tra loro (cioè, la parte `.` nel diagramma della forma di un regalo non impedisce a un altro regalo di occupare quella posizione sulla griglia).

Gli Elfi devono sapere quante delle regioni possono contenere i regali elencati. Nell'esempio qui sopra, ci sono sei forme di regalo distinte e tre regioni da controllare.

La prima regione è `4x4`:

```
....
....
....
....
```

In essa devi determinare se riesci a far entrare due regali con forma di indice `4`:

```
###
#..
###
```

Dopo qualche tentativo, risulta che entrambi i regali entrano in questa regione. Ecco un modo per farlo, usando `A` per rappresentare un regalo e `B` per l'altro:

```
AAA.
ABAB
ABAB
.BBB
```

La seconda regione, `12x5: 1 0 1 0 2 2`, è larga `12` unità e lunga `5` unità. In quella regione devi provare a far entrare un regalo con forma di indice `0`, un regalo con forma di indice `2`, due regali con forma di indice `4` e due regali con forma di indice `5`.

Risulta che tutti questi regali entrano in questa regione. Ecco un modo per farlo, usando di nuovo lettere maiuscole diverse per rappresentare tutti i regali richiesti:

```
....AAAFFE.E
.BBBAAFFFEEE
DDDBAAFFCECE
DBBB....CCC.
DDD.....C.C.
```

La terza regione, `12x5: 1 0 1 0 3 2`, ha le stesse dimensioni della regione precedente; l'unica differenza è che in questa regione deve entrare un regalo aggiuntivo con forma di indice `4`. Purtroppo, per quanto ci provi, non c'è modo di far entrare tutti i regali in questa regione.

Quindi, in questo esempio, `2` regioni possono contenere tutti i regali elencati.

**Considera le regioni sotto ogni albero e i regali che gli Elfi vorrebbero farci entrare. Quante regioni possono contenere tutti i regali elencati?**

> La risposta al tuo puzzle è stata `557`.

## Parte seconda

Gli Elfi ti ringraziano calorosamente per l'aiuto e iniziano a risistemare i regali dalle forme strane. Alzando lo sguardo, noti che qui alla piantagione di alberi di Natale sono arrivati molti altri Elfi.

Anzi, molti dei nuovi arrivati hanno un'aria familiare: sono gli Elfi che hai aiutato mentre decoravano la base del Polo Nord. Proprio [nei tempi previsti](https://adventofcode.com/2025/day/1), ogni gruppo sembra aver portato una stella da mettere in cima a uno degli alberi di Natale!

Prima che qualcuno riesca a trovare una scala, un albero di Natale particolarmente grande si illumina all'improvviso quando una grande stella compare magicamente sopra di lui! Mentre i tuoi occhi si riabituano alla luce, ti sembra di vedere un uomo corpulento con la barba bianca sparire tra la folla.

Vai a cercare una scala; mancano solo 23 stelle.
