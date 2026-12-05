# Giorno 5: La fabbrica ritmica

## Parte prima

Esci dal passo di montagna e, girato l'angolo, arrivi a una specie di grande stabilimento industriale. Anche se lo stabilimento produce un vasto assortimento di componenti utili, oggi sei qui per diverse grandi cisterne di fumo magico.

Gli Elfi non hanno bisogno di aiuto per caricare il fumo magico sul treno, così passi qualche minuto a esplorare le macchine interessanti dello stabilimento. In una stanza, un gruppo di Elfi fatica a far funzionare quello che sembra un normale forno a microonde.

Avvicinandoti, scopri che gli Elfi stanno solo cercando di capire come impostare il tempo di cottura giusto per il loro pranzo. Quando sei abbastanza vicino da leggere le etichette dei pulsanti, capisci subito il problema: non è affatto un normale microonde. È un microonde di lusso.

I microonde di lusso sono simili a quelli normali. Hanno uno schermo che mostra delle cifre e dei pulsanti per impostare il tempo di cottura. Una differenza importante, però, è che i microonde di lusso hanno pulsanti insoliti (a quanto pare per un'ergonomia ottimizzata dell'esperienza di prodotto).

All'inizio lo schermo mostra il valore `0`. I pulsanti disponibili (il tuo input del puzzle) possono essere uno qualsiasi dei seguenti, dove `A` e `B` stanno per dei numeri:

- `[A]`: quando viene premuto, aggiunge `A` in fondo al valore mostrato. (Se il valore mostrato era `0`, viene invece sostituito da `A`.) Quindi, se lo schermo mostra `0`, premere `[3]` una volta porta il valore a `3`, e premerlo una seconda volta lo porta a `33`.
- `[*A]`: quando viene premuto, moltiplica il valore mostrato per `A`. Se lo schermo mostra `0`, premere `[*11]` una volta lascia il valore a `0`; se lo schermo mostra `123`, premere `[*11]` porta il valore a `1353`.
- `[/A]`: quando viene premuto, divide il valore mostrato per `A`, arrotondando per difetto. Se lo schermo mostra `118`, premere `[/7]` porta il valore a `16`; premere di nuovo `[/7]` lo porta a `2`.
- `[A->B]`: quando viene premuto, sostituisce tutte le occorrenze di `A` nel valore mostrato con `B`. Se lo schermo mostra `101`, premere `[1->8]` porta il valore a `808`. Se lo schermo mostra `0`, premere `[0->8]` porta il valore a `8`.
- `[oct]`: quando viene premuto, sostituisce il valore mostrato con le cifre della sua rappresentazione ottale. Se lo schermo mostra `123`, premere `[oct]` porta il valore a `173`; premere `[oct]` una seconda volta lo porta a `255`.
- `[bksp]`: quando viene premuto, cancella la cifra più a destra del valore mostrato. (Se il valore aveva una sola cifra, diventa invece `0`.) Se lo schermo mostra `26`, premere `[bksp]` porta il valore a `2`; premerlo una seconda volta lo porta a `0`, e premerlo ancora lascia il valore a `0`.

Invece di chiamarti ogni volta che vogliono cucinare qualcosa nel microonde, gli Elfi vorrebbero conoscere tutti i numeri che possono ottenere con al massimo tre pressioni di pulsanti (partendo dallo schermo che mostra `0`).

Per esempio, supponi che il microonde di lusso avesse questi pulsanti:

```
[9] [*9] [/2] [1->9] [oct] [bksp]
```

Partendo da `0`, con al massimo tre pressioni di pulsanti potresti ottenere i seguenti numeri (ogni numero è seguito da un modo per ottenerlo):

```
0: (no buttons pushed)
1: [9][oct][bksp]
2: [9][/2][/2]
4: [9][/2]
5: [9][oct][/2]
8: [9][*9][bksp]
9: [9]
11: [9][oct]
13: [9][oct][oct]
36: [9][/2][*9]
40: [9][*9][/2]
49: [9][9][/2]
81: [9][*9]
89: [9][*9][1->9]
99: [9][9]
119: [9][oct][9]
121: [9][*9][oct]
143: [9][9][oct]
729: [9][*9][*9]
819: [9][*9][9]
891: [9][9][*9]
999: [9][9][9]
```

La somma di tutti questi numeri (contando ogni numero distinto una volta sola) è `4268`.

**Considerando solo i pulsanti del microonde di lusso degli Elfi, qual è la somma di tutti i numeri ottenibili con al massimo tre pressioni di pulsanti?**

> La risposta al tuo puzzle è stata `27059`.

## Parte seconda

A volte, mentre il loro codice compila, gli Elfi hanno tempo per più di tre pressioni di pulsanti. Vorrebbero conoscere tutti i numeri che possono ottenere con i pulsanti del microonde di lusso.

Naturalmente anche i microonde di lusso hanno dei limiti, qualunque cosa vogliano farti credere i loro venditori di lusso. In questo caso, lo schermo del microonde di lusso può mostrare al massimo quattro cifre. Come misura di sicurezza, se un pulsante facesse superare le quattro cifre al valore mostrato, quel pulsante non fa nulla.

Quindi, se il valore mostrato fosse `4096`, premere `[*2]` lo porterebbe a `8192`. Premere invece `[*2]` mentre lo schermo mostra `8192` non avrebbe alcun effetto, lasciando il valore a `8192`.

Considera di nuovo l'esempio precedente. Partendo da `0`, potresti ottenere molti numeri diversi con un numero qualsiasi di pressioni di pulsanti. La somma di tutti i numeri distinti che potresti ottenere è `35332647`.

**Qual è la somma di tutti i numeri ottenibili con un numero qualsiasi di pressioni di pulsanti?**

> La risposta al tuo puzzle è stata `41879145`.
