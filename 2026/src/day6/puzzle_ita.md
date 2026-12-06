# Giorno 6: L'aeroporto offuscato

## Parte prima

A causa delle tempeste la visibilità è così scarsa che non noti l'imponente torre di controllo finché non ci sei quasi accanto. Anche se ultimamente non sono arrivati né partiti aerei, qui c'è ancora un'intera consegna di polvere di fata arrivata con uno degli ultimi aerei che sono riusciti ad atterrare. Dato che non è una sostanza molto sicura da maneggiare, gli Elfi ti allontanano mentre la trasferiscono sul treno.

Visto che nessun aereo vola, il personale dell'aeroporto ne approfitta per installare un sistema di illuminazione delle piste completamente nuovo. Il sistema di illuminazione è una grande griglia quadrata di luci; ogni luce è collegata con dei cavi alle luci adiacenti in orizzontale e in verticale (non in diagonale).

C'è solo un problema: al momento il sistema di illuminazione è tutto aggrovigliato, e gli Elfi faticano a districarlo. Per fortuna è accompagnato da un manuale di istruzioni (il tuo input del puzzle) che descrive quali luci sono collegate a quali altre.

Per esempio, supponi di avere il seguente manuale di istruzioni:

```
7-8
6-9,8
1-4,6
5-7,6,2
9-2,4
3-1
8-3
```

Ogni riga di testo contiene l'ID di una luce, un trattino e poi un elenco, separato da virgole, degli ID delle altre luci a cui la prima è collegata. Quindi la riga `7-8` significa "la luce `7` è collegata alla luce `8`", mentre la riga `5-7,6,2` significa "la luce `5` è collegata alla luce `7`, alla luce `6` e alla luce `2`" (ma non dice nulla sul fatto che le luci `7`, `6` o `2` siano collegate tra loro). I collegamenti non hanno una direzione: `1-2` significa la stessa cosa di `2-1`.

Visivamente, l'esempio precedente si districa nella forma seguente:

```
4--9--2
|  |  |
1--6--5
|  |  |
3--8--7
```

Per cominciare, gli Elfi vorrebbero conoscere l'ID della luce che si trova esattamente al centro della griglia. Nell'esempio precedente, l'ID della luce al centro della griglia è `6`.

**Analizza i collegamenti descritti nel manuale di istruzioni. Qual è l'ID della luce che si trova esattamente al centro della griglia?**

> La risposta al tuo puzzle è stata `1552`.

## Parte seconda

Grazie alla tua analisi, gli Elfi iniziano a districare la gigantesca griglia di luci e cavi. Le luci collegate direttamente sono tutte alla stessa distanza tra loro, e i cavi formano dei quadrati ordinati con le luci ai vertici. Ben presto, però, si accorgono di un nuovo problema: non conoscono l'orientamento corretto della griglia!

Per fortuna il sistema di illuminazione comprende anche un metodo per disporre la griglia esattamente con l'orientamento corretto: basta mettere le luci con ID `1`, `2` e `3` in coordinate precise:

- La luce con ID `1` va alle coordinate `47,30`.
- La luce con ID `2` va alle coordinate `29,59`.
- La luce con ID `3` va alle coordinate `56,35`.

Dopo aver ribaltato e ruotato la griglia nel modo giusto per far coincidere quelle luci con le posizioni richieste, il sistema di illuminazione è orientato correttamente.

Nell'esempio precedente, se invece mettessi la luce con ID `1` in `11,20`, la luce con ID `2` in `10,22` e la luce con ID `3` in `12,20`, la luce con ID `7` finirebbe alle coordinate `12,22`. (Questo esempio usa coordinate molto più piccole per le luci con ID `1`, `2` e `3` perché si districa in una forma molto più piccola del tuo input reale. Per il tuo input reale devi usare le tre coordinate dell'elenco qui sopra.)

**Una volta posizionato correttamente il sistema di illuminazione, quali sono le coordinate della luce con ID `2026`?**

> La risposta al tuo puzzle è stata `28,53`.
