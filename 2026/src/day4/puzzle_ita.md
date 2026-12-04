# Giorno 4: Il molo pericoloso

## Parte prima

Il treno, sempre più lungo, rallenta fino a fermarsi vicino a una distesa di container nel porto top secret del Polo Nord. Anche se questi container contengono di sicuro molte cose utili, gli Elfi cercano in particolare una spedizione di parabole.

Di solito i container sono ben organizzati, ma a causa del maltempo recente le cose sono finite in un leggero disordine. Persino i codici a barre sui container sono troppo danneggiati per essere letti chiaramente!

Dovrai riparare i codici a barre dei container prima di poter rintracciare le parabole. Stai per compilare una lista di tutti i codici a barre esistenti, ma uno degli Elfi sembra aver previsto la situazione e ha già preparato la lista per te (il tuo input del puzzle).

Ogni riga di testo della lista rappresenta un singolo codice a barre. I codici a barre sono composti da una sequenza ordinata di sei possibili colori: rosso (`r`), arancione (`o`), giallo (`y`), verde (`g`), blu (`b`) e viola (`v`).

Nessuno dei codici a barre è però in buone condizioni, e alcune loro parti non si leggono affatto; quando un colore non si riesce a determinare, al suo posto c'è un punto interrogativo (`?`).

Per esempio:

```
rgbrgbrgbr
?rv
o??v???y
??bg?v??
??b?????
???
```

A causa dei danni, tutti i codici a barre devono essere ristampati. C'è a disposizione una stampante per codici a barre, ma usarla costa denaro per via di un contratto di licenza che nessuno ricorda bene.

Stranamente, la stampante si fa pagare per ogni istruzione e non in base alla lunghezza del codice a barre stampato. Ogni istruzione consiste in un singolo colore e, una volta premuto "stampa", la stampante ripete quella lista di istruzioni finché non ha prodotto un codice a barre della lunghezza desiderata. (Una volta stampato un codice a barre, la memoria della stampante viene cancellata automaticamente, quindi non puoi riutilizzare le istruzioni tra un codice e l'altro.)

Quindi, per produrre il codice a barre `rgbrgbrgbr`, potresti dare alla stampante le istruzioni `rgbrgbrgbr`, ma sarebbe più costoso del necessario. Devi invece darle la sequenza di istruzioni più corta possibile. Se fornisci alla stampante solo `rgb`, questa ripeterà la sequenza fino a raggiungere la lunghezza corretta, producendo esattamente il risultato desiderato `rgbrgbrgbr` (il `gb` finale e gli eventuali `rgb` successivi vengono tagliati automaticamente). Quindi il numero minimo di istruzioni da dare alla stampante per produrre `rgbrgbrgbr` è 3.

Il codice a barre successivo, `?rv`, contiene un colore illeggibile. Probabilmente quei colori non erano comunque importanti, quindi puoi far produrre alla stampante il colore che preferisci in quelle posizioni. Così, anche se istruzioni come `orv` produrrebbero un codice con i due colori noti nelle posizioni corrette, puoi essere più efficiente: le istruzioni `vr` costerebbero solo 2 e produrrebbero il codice `vrv` (tagliando il successivo `rvrvrvr`...), che corrisponde a tutti i colori noti del codice da sostituire.

Il codice a barre `o??v???y` richiede almeno cinque istruzioni per essere riprodotto, per esempio `ovyvo`. Queste istruzioni farebbero produrre alla stampante `ovyvoovy`.

Il codice a barre `??bg?v??` richiede almeno quattro istruzioni; un modo per farlo è `bvbg`, che produce `bvbgbvbg`.

Il codice a barre `??b?????` richiede almeno un'istruzione, `b`, che produce `bbbbbbbb`.

Il codice a barre completamente illeggibile `???` si può sostituire inviando alla stampante qualsiasi istruzione, quindi il numero minimo di istruzioni necessarie è uno (per esempio `r`, che produrrebbe `rrr`).

Quindi, in questo esempio, il numero totale di istruzioni necessarie per produrre tutti i codici a barre è 16 (3 + 2 + 5 + 4 + 1 + 1).

**Calcola il numero minimo di istruzioni necessarie per ristampare ciascun codice a barre della lista. Qual è il numero totale di istruzioni necessarie?**

> La risposta al tuo puzzle è stata `8221`.

## Parte seconda

Consegni agli Elfi le istruzioni per la stampante, ma sembra che ci sia stato un malinteso. Il documento che ti avevano dato non era una lista di codici a barre: era un unico codice a barre. Non sanno bene come ci siano finiti dentro tutti quegli a capo casuali.

Comincia rimuovendo tutti gli a capo dal documento; così otterrai il vero codice a barre, lunghissimo, che deve essere ristampato. Per esempio, supponiamo che all'inizio ti fosse stato dato questo documento:

```
rro??
?g
?g???
??r?????
??g?
??
yy?v?o
???v
b?g??
?y??v?or
????r?o
??
?????
?r??v?r
```

Rimuovendo gli spazi in eccesso resta questo lungo codice a barre:

```
rro???g?g?????r???????g???yy?v?o???vb?g???y??v?or????r?o????????r??v?r
```

Devi ancora trovare la sequenza di istruzioni più corta che faccia produrre alla stampante il codice a barre. In questo esempio servono almeno 16 istruzioni, per esempio `rrovbrgogryybvro`.

**Qual è il numero minimo di istruzioni necessarie per ristampare l'unico, gigantesco codice a barre?**

> La risposta al tuo puzzle è stata `1837`.
