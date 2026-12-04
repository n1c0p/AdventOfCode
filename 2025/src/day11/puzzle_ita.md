# Giorno 11: Reattore

Senti dei forti bip provenire da una botola nel pavimento della fabbrica, così decidi di andare a dare un'occhiata. All'interno trovi diversi grossi condotti elettrici e una scala a pioli.

Scendendo la scala, scopri la fonte dei bip: un grande reattore toroidale che alimenta la fabbrica soprastante. Alcuni Elfi corrono freneticamente avanti e indietro tra il reattore e un rack di server lì vicino, apparentemente cercando di riparare qualcosa.

## Parte prima

Una delle Elfe ti nota e si precipita verso di te. "Meno male che sei qui! Abbiamo appena installato un nuovo rack di server, ma non riusciamo in nessun modo a far comunicare il reattore con esso!" Ti guardi intorno e vedi un groviglio di cavi e dispositivi che vanno dal rack di server al reattore. Lei corre via e torna un attimo dopo con una lista dei dispositivi e delle loro uscite (il tuo input del puzzle).

Per esempio:

```
aaa: you hhh
you: bbb ccc
bbb: ddd eee
ccc: ddd eee fff
ddd: ggg
eee: out
fff: out
ggg: out
hhh: ccc fff iii
iii: out
```

Ogni riga riporta il nome di un dispositivo seguito da una lista dei dispositivi a cui sono collegate le sue uscite. Quindi, `bbb: ddd eee` significa che il dispositivo `bbb` ha due uscite, una che porta al dispositivo `ddd` e l'altra al dispositivo `eee`.

Gli Elfi sono abbastanza sicuri che il problema non sia dovuto a un dispositivo specifico, ma piuttosto che venga innescato da dati che seguono un certo percorso attraverso i dispositivi. I dati scorrono sempre e solo da un dispositivo attraverso le sue uscite; non possono scorrere all'indietro.

Dopo essersi divisi il lavoro, gli Elfi vorrebbero che tu ti concentrassi sui dispositivi a partire da quello accanto a te (un Elfo vi attacca in fretta un'etichetta con scritto semplicemente `you`) fino all'uscita principale verso il reattore (che è il dispositivo con l'etichetta `out`).

Per aiutare gli Elfi a capire quale percorso stia causando il problema, devi trovare **ogni percorso** da `you` a `out`.

In questo esempio, questi sono tutti i percorsi da `you` a `out`:

- I dati potrebbero prendere il collegamento da `you` a `bbb`, poi da `bbb` a `ddd`, poi da `ddd` a `ggg`, poi da `ggg` a `out`.
- I dati potrebbero prendere il collegamento verso `bbb`, poi verso `eee`, poi verso `out`.
- I dati potrebbero andare a `ccc`, poi a `ddd`, poi a `ggg`, poi a `out`.
- I dati potrebbero andare a `ccc`, poi a `eee`, poi a `out`.
- I dati potrebbero andare a `ccc`, poi a `fff`, poi a `out`.

In totale, ci sono `5` percorsi diversi che portano da `you` a `out`.

**Quanti percorsi diversi portano da `you` a `out`?**

> La risposta al tuo puzzle è stata `477`.

## Parte seconda

Grazie in parte alla tua analisi, gli Elfi hanno capito qualcosa sul problema. Ora sanno che il percorso dei dati problematico passa sia per `dac` (un convertitore digitale-analogico) sia per `fft` (un dispositivo che esegue una trasformata di Fourier veloce).

Non sono ancora sicuri di quale percorso specifico sia il problema, quindi ora hanno bisogno che tu trovi ogni percorso da `svr` (il rack di server) a `out`. Tuttavia, i percorsi che trovi devono anche visitare **sia** `dac` **sia** `fft` (in qualsiasi ordine).

Per esempio:

```
svr: aaa bbb
aaa: fft
fft: ccc
bbb: tty
tty: ccc
ccc: ddd eee
ddd: hub
hub: fff
eee: dac
dac: fff
fff: ggg hhh
ggg: out
hhh: out
```

Questa nuova lista di dispositivi contiene molti percorsi da `svr` a `out`:

```
svr,aaa,fft,ccc,ddd,hub,fff,ggg,out
svr,aaa,fft,ccc,ddd,hub,fff,hhh,out
svr,aaa,fft,ccc,eee,dac,fff,ggg,out
svr,aaa,fft,ccc,eee,dac,fff,hhh,out
svr,bbb,tty,ccc,ddd,hub,fff,ggg,out
svr,bbb,tty,ccc,ddd,hub,fff,hhh,out
svr,bbb,tty,ccc,eee,dac,fff,ggg,out
svr,bbb,tty,ccc,eee,dac,fff,hhh,out
```

Tuttavia, solo `2` percorsi da `svr` a `out` visitano sia `dac` sia `fft`.

**Trova tutti i percorsi che portano da `svr` a `out`. Quanti di questi percorsi visitano sia `dac` sia `fft`?**

> La risposta al tuo puzzle è stata `383307150903216`.
