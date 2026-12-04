# Giorno 2: Il negozio di souvenir

## Parte prima

Entri e prendi l'ascensore fino alla sua unica altra fermata: il negozio di souvenir. "Grazie per aver visitato il Polo Nord!" esclama allegramente un cartello lì vicino. Non sei sicuro di chi abbia il permesso di visitare il Polo Nord, ma sai che da qui puoi raggiungere l'atrio, e dall'atrio il resto della base del Polo Nord.

Mentre ti fai strada tra un assortimento sorprendentemente vasto, uno dei commessi ti riconosce e ti chiede aiuto.

A quanto pare, uno degli Elfi più giovani stava giocando con un computer del negozio e è riuscito ad aggiungere un sacco di ID prodotto non validi al loro database! Di sicuro per te non sarà un problema individuare gli ID prodotto non validi al posto loro, vero?

Hanno persino già controllato la maggior parte degli intervalli di ID prodotto; restano solo pochi intervalli di ID prodotto (il tuo input del puzzle) che dovrai controllare. Per esempio:

```
11-22,95-115,998-1012,1188511880-1188511890,222220-222224,
1698522-1698528,446443-446449,38593856-38593862,565653-565659,
824824821-824824827,2121212118-2121212124
```

(Qui gli intervalli di ID sono andati a capo per leggibilità; nel tuo input compaiono su un'unica lunga riga.)

Gli intervalli sono separati da virgole (`,`); ogni intervallo indica il suo primo ID e il suo ultimo ID separati da un trattino (`-`).

Poiché il giovane Elfo stava solo facendo degli schemi sciocchi, puoi trovare gli ID non validi cercando qualsiasi ID formato soltanto da una sequenza di cifre **ripetuta due volte**. Quindi `55` (`5` due volte), `6464` (`64` due volte) e `123123` (`123` due volte) sarebbero tutti ID non validi.

Nessuno dei numeri ha zeri iniziali; `0101` non è affatto un ID. (`101` è un ID valido, che dovresti ignorare.)

Il tuo compito è trovare tutti gli ID non validi che compaiono negli intervalli dati. Nell'esempio sopra:

- `11-22` ha due ID non validi, `11` e `22`.
- `95-115` ha un ID non valido, `99`.
- `998-1012` ha un ID non valido, `1010`.
- `1188511880-1188511890` ha un ID non valido, `1188511885`.
- `222220-222224` ha un ID non valido, `222222`.
- `1698522-1698528` non contiene ID non validi.
- `446443-446449` ha un ID non valido, `446446`.
- `38593856-38593862` ha un ID non valido, `38593859`.
- Gli altri intervalli non contengono ID non validi.

Sommando tutti gli ID non validi di questo esempio si ottiene `1227775554`.

**Cosa ottieni sommando tutti gli ID non validi?**

> La risposta al tuo puzzle è stata `18700015741`.

## Parte seconda

Il commesso scopre rapidamente che negli intervalli della tua lista ci sono ancora ID non validi. Forse il giovane Elfo stava facendo anche altri schemi sciocchi?

Ora un ID è non valido se è formato soltanto da una sequenza di cifre ripetuta **almeno** due volte. Quindi `12341234` (`1234` due volte), `123123123` (`123` tre volte), `1212121212` (`12` cinque volte) e `1111111` (`1` sette volte) sono tutti ID non validi.

Riprendendo lo stesso esempio di prima:

- `11-22` ha ancora due ID non validi, `11` e `22`.
- `95-115` ora ha due ID non validi, `99` e `111`.
- `998-1012` ora ha due ID non validi, `999` e `1010`.
- `1188511880-1188511890` ha ancora un ID non valido, `1188511885`.
- `222220-222224` ha ancora un ID non valido, `222222`.
- `1698522-1698528` continua a non contenere ID non validi.
- `446443-446449` ha ancora un ID non valido, `446446`.
- `38593856-38593862` ha ancora un ID non valido, `38593859`.
- `565653-565659` ora ha un ID non valido, `565656`.
- `824824821-824824827` ora ha un ID non valido, `824824824`.
- `2121212118-2121212124` ora ha un ID non valido, `2121212121`.

Sommando tutti gli ID non validi di questo esempio si ottiene `4174379265`.

**Cosa ottieni sommando tutti gli ID non validi secondo queste nuove regole?**

> La risposta al tuo puzzle è stata `20077272987`.
