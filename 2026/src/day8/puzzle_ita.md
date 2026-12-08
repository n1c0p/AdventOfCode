# Giorno 8: Il passo della parola

## Parte prima

Questo passo di montagna è l'unico ingresso a un grande collettore sotterraneo di neutrini, così gli Elfi si sono assicurati di costruirci una stazione ferroviaria dedicata per trasportare comodamente i neutrini.

Per accedere all'impianto devi conoscere una parola speciale che fa da password per il passo. In passato la parola d'ordine del passo era troppo facile da indovinare, così ora gli Elfi la generano in modo anticrittografico a partire da un seme e da alcuni parametri (il tuo input del puzzle). Una volta generata, puoi superare la verifica della parola d'ordine del passo consegnando la parola d'ordine del passo al guardiano dell'impianto del passo.

Il seme è una breve stringa di lettere che fa da punto di partenza per l'algoritmo di estensione delle stringhe. L'algoritmo permette di generare, a partire dal seme, una stringa di lettere molto più lunga. I parametri indicano quali lettere della stringa molto più lunga formano la vera password.

L'algoritmo estende il seme fino a una stringa molto più lunga attraverso una serie di passi. Ogni passo prende come input la stringa del passo precedente e produce una stringa nuova, più lunga. (Al passo 1 non c'è un passo precedente, quindi l'input è il seme.)

A ogni passo N (a partire da N=1), prendi le N lettere che iniziano dalla N-esima lettera della stringa e copiale in ordine inverso in fondo alla stringa. Quindi il passo 1 usa solo la prima lettera della stringa, il passo 2 usa le 2 lettere a partire dalla 2ª lettera, il passo 3 usa le 3 lettere a partire dalla 3ª lettera, e così via.

Per esempio, supponi di trovarti nella situazione seguente:

```
Seed: abcde
Password start: 60
Password length: 8
```

Per prima cosa, usa l'algoritmo per estendere il seme finché non è abbastanza lungo da contenere la password. In questo schema, `^` indica le lettere che stanno per essere copiate e `v` indica dove sono finite quelle lettere (in ordine inverso) alla fine del passo:

```
Step 1:
abcde
^    v
abcdea

Step 2:
abcdea
 ^^   vv
abcdeacb

Step 3:
abcdeacb
  ^^^   vvv
abcdeacbedc

Step 4:
abcdeacbedc
   ^^^^    vvvv
abcdeacbedccaed

Step 5:
abcdeacbedccaed
    ^^^^^      vvvvv
abcdeacbedccaedebcae

Step 6:
abcdeacbedccaedebcae
     ^^^^^^         vvvvvv
abcdeacbedccaedebcaecdebca

Step 7:
abcdeacbedccaedebcaecdebca
      ^^^^^^^             vvvvvvv
abcdeacbedccaedebcaecdebcaaccdebc

Step 8:
abcdeacbedccaedebcaecdebcaaccdebc
       ^^^^^^^^                  vvvvvvvv
abcdeacbedccaedebcaecdebcaaccdebcdeaccdeb

Step 9:
abcdeacbedccaedebcaecdebcaaccdebcdeaccdeb
        ^^^^^^^^^                        vvvvvvvvv
abcdeacbedccaedebcaecdebcaaccdebcdeaccdebbedeaccde

Step 10:
abcdeacbedccaedebcaecdebcaaccdebcdeaccdebbedeaccde
         ^^^^^^^^^^                               vvvvvvvvvv
abcdeacbedccaedebcaecdebcaaccdebcdeaccdebbedeaccdeacbedeaccd

Step 11:
abcdeacbedccaedebcaecdebcaaccdebcdeaccdebbedeaccdeacbedeaccd
          ^^^^^^^^^^^                                       vvvvvvvvvvv
abcdeacbedccaedebcaecdebcaaccdebcdeaccdebbedeaccdeacbedeaccdceacbedeacc
```

Quando la stringa è abbastanza lunga da contenere la password, questa si può leggere dalla stringa in base ai parametri "Password start" (inizio della password) e "Password length" (lunghezza della password):

```
Password starting at 60th letter, 8 letters long:
abcdeacbedccaedebcaecdebcaaccdebcdeaccdebbedeaccdeacbedeaccdceacbedeacc
                                                           ^^^^^^^^
```

Quindi, in questo esempio, la password è `dceacbed`.

**Usando il seme, l'inizio e la lunghezza della password forniti dagli Elfi, qual è la password?**

> La risposta al tuo puzzle è stata `gvcnrpvcfwrngvcn`.

## Parte seconda

Il guardiano dell'impianto del passo dice che la parola d'ordine del passo non passa. Per un attimo gli Elfi sembrano preoccupati, ma poi si rendono conto di essersi dimenticati di parlarti di una recente modifica al protocollo di sicurezza:

Devi aggiungere `100000000000000` al valore di "Password start".

Quindi, usando lo stesso esempio di prima:

```
Seed: abcde
Password start: 60
Password length: 8
```

Il valore di inizio della password da usare davvero in questo esempio è `100000000000060`. Facendo andare l'algoritmo di estensione della stringa un po' più a lungo, trovi la password corretta nella stringa estesa guardando le 8 lettere a partire dalla 100000000000060ª lettera: `edebcaac`.

**Aggiungi `100000000000000` all'inizio della tua password. Qual è la nuova password?**

> La risposta al tuo puzzle è stata `gnfwrrncvgnfrpvg`.
