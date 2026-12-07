# Giorno 7: Colate di lava

## Parte prima

Gli Elfi fermano il treno ai piedi di un grande vulcano. Per motivi di sicurezza, qui sotto la cenere e la roccia vulcanica è stato sepolto un intero barile di incertezza quantistica.

Per ulteriori motivi di sicurezza (e di certo non solo perché l'Elfo incaricato di portare la pala ha dimenticato di portare la pala), gli Elfi non hanno portato la pala.

Per fortuna nelle vicinanze c'è una pala di riserva per le emergenze, che si può trovare seguendo le comodissime istruzioni per localizzare la pala di riserva per le emergenze (il tuo input del puzzle) che uno degli Elfi tiene sempre attaccate con il nastro adesivo all'interno del cappello.

Le istruzioni descrivono un insieme di posizioni 2D, ognuna identificata da una sequenza univoca di lettere maiuscole. Le posizioni sono descritte nei modi seguenti:

- `X is at 123,456` significa che la posizione `X` si trova alle coordinate `123,456`.
- `Y is -2,+8 from X` significa che le coordinate della posizione `Y` si trovano partendo dalla posizione `X` e spostandosi di `-2,+8`. (Quindi, se `X` fosse in `123,456`, `Y` sarebbe in `121,464`.)
- `Z is between X and Y` significa che la posizione `Z` si trova esattamente a metà strada tra le posizioni `X` e `Y`. (Quindi, se `X` fosse in `123,456` e `Y` fosse in `121,464`, `Z` sarebbe in `122,460`.)

Per esempio:

```
A is at 10606,13707
B is +17,-161 from A
C is -91,+60 from D
E is at 10379,13888
G is +0,-0 from H
SHOVEL is between F and C
F is at 9960,13817
D is between E and B
```

Puoi trovare la `SHOVEL` (la pala) seguendo le istruzioni necessarie:

- `SHOVEL` è tra `F` e `C`. `F` è in `9960,13817`, ma `C` è sconosciuta.
- `C` è a `-91,+60` da `D`, ma la posizione di `D` è sconosciuta.
- `D` è tra `E` (in `10379,13888`) e `B` (sconosciuta).
- `B` è a `+17,-161` da `A` (che è in `10606,13707`). Quindi `B` deve essere in `10623,13546`.
- Ora che `B` ed `E` sono note, `D` deve trovarsi esattamente a metà strada tra loro, in `10501,13717`.
- Ne segue che `C` deve essere in `10410,13777` (`-91,+60` da `D`).
- Dato che `SHOVEL` è esattamente a metà strada tra `F` (`9960,13817`) e `C`, `SHOVEL` deve essere in `10185,13797`.

Quindi, in questo esempio, la `SHOVEL` è in `10185,13797`.

Mentre ti consegna il foglio preso dall'interno del cappello, l'Elfo ti avverte di fare attenzione: contiene molte istruzioni in più che non c'entrano nulla e riguardano cose che non sono la pala. **Quali sono le coordinate della `SHOVEL`?**

> La risposta al tuo puzzle è stata `14770,18422`.

## Parte seconda

Pieni di entusiasmo, gli Elfi trovano la pala sotto un mucchio di eccellenti rocce metamorfiche! Purtroppo c'è un altro problema.

Come ulteriore livello di sicurezza, gli Elfi non sanno nemmeno dove sia stato sepolto il barile di incertezza quantistica.

Per fortuna l'Elfo che ti ha dato le istruzioni ricorda un dettaglio importante: l'hanno sepolto sotto una gigantesca X.

**Controlla di nuovo le istruzioni. Quali sono le coordinate della X?**

> La risposta al tuo puzzle è stata `10783,16349`.
