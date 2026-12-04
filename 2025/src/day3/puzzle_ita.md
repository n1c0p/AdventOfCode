# Giorno 3: L'atrio

## Parte prima

Scendi una breve rampa di scale, entri nell'atrio sorprendentemente vasto e superi in fretta il controllo di sicurezza. Quando arrivi agli ascensori principali, però, scopri che sopra ciascuno c'è una luce rossa: sono tutti fuori servizio.

"Mi dispiace," si scusa un'Elfa mentre armeggia con un pannello di controllo lì vicino. "Sembra che una specie di sovratensione li abbia bruciati. Cercherò di rimetterli in funzione presto."

Le spieghi che hai bisogno di scendere più in profondità sottoterra. "Be', potresti almeno prendere la scala mobile fino al reparto stampa, anche se senza gli ascensori funzionanti non andresti molto oltre. Cioè, potresti farlo se anche la scala mobile non fosse fuori servizio."

"Ma non preoccuparti! Non è bruciata; ha solo bisogno di corrente. Magari riesci a farla ripartire mentre io continuo a lavorare sugli ascensori."

Lì vicino ci sono delle batterie che possono fornire alimentazione di emergenza alla scala mobile proprio per un'occasione del genere. Ogni batteria è etichettata con il suo valore di **joltaggio**, un valore da `1` a `9`. Ti annoti i loro valori di joltaggio (il tuo input del puzzle). Per esempio:

```
987654321111111
811111111111119
234234234234278
818181911112111
```

Le batterie sono disposte in **banchi**; ogni riga di cifre del tuo input corrisponde a un singolo banco di batterie. In ogni banco devi accendere **esattamente due** batterie; il joltaggio prodotto dal banco è uguale al numero formato dalle cifre delle batterie che hai acceso. Per esempio, se hai un banco come `12345` e accendi le batterie `2` e `4`, il banco produrrebbe `24` jolt. (Non puoi riordinare le batterie.)

Dovrai trovare **il joltaggio più alto possibile** che ogni banco può produrre. Nell'esempio sopra:

- In `987654321111111`, puoi ottenere il joltaggio più alto possibile, `98`, accendendo le prime due batterie.
- In `811111111111119`, puoi ottenere il joltaggio più alto possibile accendendo le batterie etichettate `8` e `9`, producendo `89` jolt.
- In `234234234234278`, puoi ottenere `78` accendendo le ultime due batterie (contrassegnate `7` e `8`).
- In `818181911112111`, il joltaggio più alto che puoi produrre è `92`.

Il joltaggio totale in uscita è la somma del joltaggio massimo di ciascun banco, quindi in questo esempio il joltaggio totale in uscita è `98` + `89` + `78` + `92` = `357`.

Hai davanti a te molte batterie. Trova il joltaggio massimo possibile di ciascun banco; **qual è il joltaggio totale in uscita?**

> La risposta al tuo puzzle è stata `17193`.

## Parte seconda

La scala mobile non si muove. L'Elfa spiega che probabilmente serve più joltaggio per vincere l'attrito statico del sistema e preme il grande pulsante rosso "esclusione di sicurezza del limite di joltaggio". Perdi il conto di quante volte deve confermare "sì, sono sicura" e, nell'attesa, decori un po' l'atrio.

Ora devi ottenere il joltaggio più alto accendendo **esattamente dodici** batterie in ogni banco.

Il joltaggio in uscita del banco è ancora il numero formato dalle cifre delle batterie che hai acceso; l'unica differenza è che ora il joltaggio in uscita di ogni banco avrà `12` cifre invece di due.

Considera di nuovo l'esempio di prima:

```
987654321111111
811111111111119
234234234234278
818181911112111
```

Ora i joltaggi sono molto più grandi:

- In `987654321111111`, il joltaggio più alto si ottiene accendendo tutto tranne alcuni `1` alla fine, producendo `987654321111`.
- Nella sequenza di cifre `811111111111119`, il joltaggio più alto si ottiene accendendo tutto tranne alcuni `1`, producendo `811111111119`.
- In `234234234234278`, il joltaggio più alto si ottiene accendendo tutto tranne una batteria `2`, una batteria `3` e un'altra batteria `2` vicino all'inizio, producendo `434234234278`.
- In `818181911112111`, si produce il joltaggio `888911112111` accendendo tutto tranne alcuni `1` vicino all'inizio.

Il joltaggio totale in uscita ora è molto più grande: `987654321111` + `811111111119` + `434234234278` + `888911112111` = `3121910778619`.

**Qual è il nuovo joltaggio totale in uscita?**

> La risposta al tuo puzzle è stata `171297349921310`.
