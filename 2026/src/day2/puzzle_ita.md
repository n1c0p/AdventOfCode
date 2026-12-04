# Giorno 2: Campi fulminanti

## Parte prima

Prendi il treno fino alla prima fermata: una grande fattoria circondata da campi. Gli Elfi ti spiegano che in realtà non siete qui per qualcosa che la fattoria coltiva; a quanto pare, questa fattoria raccoglie anche i tuoni dei temporali di passaggio. Questo spiega le casse sorprendentemente rimbombanti che vengono caricate sul treno.

Nel tentativo di allontanarti dal rumore, fai una passeggiata ed esplori un po' la fattoria. Dopo qualche minuto incontri alcuni Elfi che armeggiano con un robot dall'aspetto interessante.

Da una breve conversazione scopri che il compito del robot è seguire una lunga serie di punti di passaggio colorati, annaffiando, concimando e diserbando automaticamente durante il tragitto. Gli Elfi stanno cercando di capire quanto lontano porterà il robot il suo programma attuale.

I punti di passaggio seguono uno schema ripetuto di sei colori: rosso (`r`), arancione (`o`), giallo (`y`), verde (`g`), blu (`b`) e viola (`v`). Il robot parte da un punto rosso. Quindi i primi punti di passaggio sono questi:

```
roygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbv...
```

Il robot ha un programma (il tuo input del puzzle) che gli indica verso quale colore di punto di passaggio andare dopo. Il robot va sempre al primo punto successivo del colore indicato. Quindi, se il robot si trovasse su un punto rosso, un'istruzione `o` lo farebbe spostare di una distanza `1` (fino al punto immediatamente davanti), mentre un'istruzione `r` lo farebbe spostare di una distanza `6` prima di trovare il successivo punto rosso.

Per esempio, usando `^` per indicare la posizione attuale del robot, supponiamo che il robot abbia il programma `obbvb`:

```
roygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbv
^ posizione iniziale del robot

roygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbv
 ^ il robot percorre una distanza 1 fino al prossimo punto arancione

roygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbv
    ^ il robot percorre una distanza 3 fino al prossimo punto blu

roygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbv
          ^ il robot percorre una distanza 6 fino al prossimo punto blu

roygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbv
           ^ il robot percorre una distanza 1 fino al prossimo punto viola

roygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbv
                ^ il robot percorre una distanza 5 fino al prossimo punto blu
```

Dopo queste istruzioni, il robot ha percorso una distanza totale di `16`.

Ecco qualche altro esempio:

- Un robot con il programma `roygbv` percorrerebbe una distanza totale di `11`.
- Un robot con il programma `vbgyor` percorrerebbe una distanza totale di `30`.
- Un robot con il programma `vvvvvv` percorrerebbe una distanza totale di `35`.

Il programma reale del robot, però, è molto più lungo. **Partendo da un punto rosso, quale distanza farebbe percorrere il programma al robot?**

> La risposta al tuo puzzle è stata `3692`.

## Parte seconda

Purtroppo hai confermato i sospetti degli Elfi: questo programma semplicemente non porterà il robot abbastanza lontano.

Gli Elfi darebbero volentieri al robot un programma più lungo, ma alcuni tasti della loro tastiera sono rotti, quindi non possono digitare le lettere che servono. L'unica cosa che possono fare è riordinare i colori del programma esistente.

Conoscono però un trucco per far percorrere al robot lunghe distanze. Ogni volta che il robot sta per muoversi, dovrebbe ricevere sempre l'istruzione che lo farebbe spostare il più lontano possibile. Quindi, se il robot è su un punto arancione, la cosa migliore sarebbe che la sua prossima istruzione fosse `o` (distanza `6`); se non sono rimaste istruzioni `o`, la scelta migliore successiva sarebbe `r` (distanza `5`), e così via.

Il tuo compito è quindi riordinare i colori del programma del robot in modo che ogni colore lo faccia spostare il più lontano possibile. Per esempio, supponiamo che il robot abbia il programma iniziale `rybryb`:

1. Il robot parte da un punto rosso.
2. La prima istruzione del programma riordinato potrebbe essere `r` (distanza `6`), `y` (distanza `2`) o `b` (distanza `4`), quindi la prima istruzione dovrebbe essere `r`.
3. L'istruzione successiva potrebbe di nuovo essere `r` (distanza `6`), `y` (distanza `2`) o `b` (distanza `4`), quindi l'istruzione successiva dovrebbe essere `r`.
4. Poi non restano più istruzioni `r`; le opzioni sono `y` (distanza `2`) o `b` (distanza `4`). Quindi l'istruzione successiva dovrebbe essere `b`.
5. Ora le opzioni sono `b` (distanza `6`) o `y` (distanza `4`), quindi l'istruzione successiva dovrebbe essere di nuovo `b`.
6. Infine restano solo istruzioni `y`, quindi le ultime due istruzioni saranno entrambe `y` (distanza `4`, poi distanza `6`).

Quindi il programma `rybryb` potrebbe essere riordinato in `rrbbyy`, per una distanza totale di `32`.

Ecco qualche altro esempio:

- Il programma `vrvbvg` potrebbe essere riordinato in `rvvvbg`, per una distanza totale di `33`.
- Il programma `groovyyoyo` potrebbe essere riordinato per una distanza totale di `55`.
- Il programma `roygbvroygbvroygbv` potrebbe essere riordinato per una distanza totale di `103`.

**Usa il trucco degli Elfi per riordinare le istruzioni del programma. Partendo da un punto rosso, quale distanza farebbe percorrere al robot il programma riordinato?**

> La risposta al tuo puzzle è stata `6079`.
