# Giorno 1: L'entrata segreta

Gli Elfi hanno una notizia buona e una cattiva.

La notizia buona è che hanno scoperto il project management! Questo ha dato loro gli strumenti necessari per evitare la solita emergenza natalizia. Per esempio, ora sanno che le decorazioni del Polo Nord devono essere completate presto, così che altre attività critiche possano iniziare in tempo.

La notizia cattiva è che si sono resi conto di avere un'emergenza diversa: secondo la loro pianificazione delle risorse, a nessuno di loro resta tempo per decorare il Polo Nord!

Per salvare il Natale, gli Elfi hanno bisogno che tu finisca di decorare il Polo Nord entro il **12 dicembre**.

Raccogli stelle risolvendo enigmi. Ogni giorno saranno disponibili due enigmi; il secondo si sblocca quando completi il primo. Ogni enigma assegna una stella. Buona fortuna!

## Parte prima

Arrivi all'entrata segreta della base del Polo Nord, pronto a iniziare con le decorazioni. Purtroppo la password sembra essere stata cambiata, quindi non riesci a entrare. Un documento attaccato al muro con il nastro adesivo spiega gentilmente:

"A causa dei nuovi protocolli di sicurezza, la password è chiusa nella cassaforte qui sotto. Consultare il documento allegato per la nuova combinazione."

La cassaforte ha una manopola con sopra solo una freccia; intorno alla manopola ci sono, in ordine, i numeri da `0` a `99`. Mentre giri la manopola, questa emette un piccolo clic ogni volta che raggiunge un numero.

Il documento allegato (il tuo input del puzzle) contiene una sequenza di rotazioni, una per riga, che ti dicono come aprire la cassaforte. Una rotazione inizia con una `L` o una `R`, che indica se la rotazione va fatta verso sinistra (verso i numeri più bassi) o verso destra (verso i numeri più alti). Poi la rotazione ha un valore di distanza, che indica di quanti clic va ruotata la manopola in quella direzione.

Quindi, se la manopola puntasse su `11`, una rotazione `R8` la farebbe puntare su `19`. Dopodiché, una rotazione `L19` la farebbe puntare su `0`.

Poiché la manopola è un cerchio, girandola di un clic a sinistra partendo da `0` punterà su `99`. Allo stesso modo, girandola di un clic a destra partendo da `99` punterà su `0`.

Quindi, se la manopola puntasse su `5`, una rotazione `L10` la farebbe puntare su `95`. Dopodiché, una rotazione `R5` potrebbe farla puntare su `0`.

All'inizio la manopola punta su `50`.

Potresti seguire le istruzioni, ma il recente seminario obbligatorio ufficiale di formazione sulla sicurezza dell'entrata segreta del Polo Nord ti ha insegnato che la cassaforte è in realtà un'esca. La vera password è **il numero di volte in cui la manopola resta puntata su `0` dopo una qualsiasi rotazione** della sequenza.

Per esempio, supponi che il documento allegato contenga le seguenti rotazioni:

```
L68
L30
R48
L5
R60
L55
L1
L99
R14
L82
```

Seguendo queste rotazioni, la manopola si muoverebbe così:

- All'inizio la manopola punta su `50`.
- La manopola viene ruotata di `L68` e punta su `82`.
- La manopola viene ruotata di `L30` e punta su `52`.
- La manopola viene ruotata di `R48` e punta su `0`.
- La manopola viene ruotata di `L5` e punta su `95`.
- La manopola viene ruotata di `R60` e punta su `55`.
- La manopola viene ruotata di `L55` e punta su `0`.
- La manopola viene ruotata di `L1` e punta su `99`.
- La manopola viene ruotata di `L99` e punta su `0`.
- La manopola viene ruotata di `R14` e punta su `14`.
- La manopola viene ruotata di `L82` e punta su `32`.

Poiché in questo processo la manopola punta su `0` in tutto tre volte, la password in questo esempio è `3`.

**Analizza le rotazioni del tuo documento allegato. Qual è la vera password per aprire la porta?**

> La risposta al tuo puzzle è stata `964`.

## Parte seconda

Sei sicuro che sia la password giusta, ma la porta non si apre. Bussi, ma nessuno risponde. Mentre ci pensi su, costruisci un pupazzo di neve.

Mentre fai rotolare le palle di neve per il tuo pupazzo, trovi un altro documento di sicurezza che deve essere caduto nella neve:

"A causa di protocolli di sicurezza ancora più nuovi, utilizzare il metodo di password `0x434C49434B` fino a nuovo avviso."

Ricordi dal seminario di formazione che "metodo `0x434C49434B`" significa che in realtà devi contare il numero di volte in cui **un qualsiasi clic** fa puntare la manopola su `0`, indipendentemente dal fatto che accada durante una rotazione o alla sua fine.

Seguendo le stesse rotazioni dell'esempio precedente, la manopola punta su zero alcune volte in più durante le rotazioni:

- All'inizio la manopola punta su `50`.
- La manopola viene ruotata di `L68` e punta su `82`; durante questa rotazione, punta su `0` una volta.
- La manopola viene ruotata di `L30` e punta su `52`.
- La manopola viene ruotata di `R48` e punta su `0`.
- La manopola viene ruotata di `L5` e punta su `95`.
- La manopola viene ruotata di `R60` e punta su `55`; durante questa rotazione, punta su `0` una volta.
- La manopola viene ruotata di `L55` e punta su `0`.
- La manopola viene ruotata di `L1` e punta su `99`.
- La manopola viene ruotata di `L99` e punta su `0`.
- La manopola viene ruotata di `R14` e punta su `14`.
- La manopola viene ruotata di `L82` e punta su `32`; durante questa rotazione, punta su `0` una volta.

In questo esempio, la manopola punta su `0` tre volte alla fine di una rotazione, più altre tre volte durante una rotazione. Quindi, in questo esempio, la nuova password sarebbe `6`.

Attenzione: se la manopola puntasse su `50`, una singola rotazione come `R1000` farebbe puntare la manopola su `0` dieci volte prima di tornare su `50`!

**Usando il metodo di password `0x434C49434B`, qual è la password per aprire la porta?**

> La risposta al tuo puzzle è stata `5872`.
