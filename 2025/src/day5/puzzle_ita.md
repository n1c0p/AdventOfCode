# Giorno 5: Mensa

Mentre i muletti sfondano il muro, gli Elfi scoprono con gioia che dall'altra parte c'era davvero una mensa.

Senti un gran trambusto provenire dalla cucina. "Di questo passo non avremo più tempo per appendere le ghirlande nella sala da pranzo!" Deciso a portare a termine la tua missione, vai a indagare.

"Se solo non fossimo passati al nuovo sistema di gestione dell'inventario proprio prima di Natale!" esclama un altro Elfo. Chiedi cosa stia succedendo.

## Parte prima

Gli Elfi in cucina ti spiegano la situazione: a causa del loro nuovo e complicato sistema di gestione dell'inventario, non riescono a capire quali ingredienti siano freschi e quali avariati. Quando chiedi come funziona, ti danno una copia del loro database (il tuo input del puzzle).

Il database opera sugli ID degli ingredienti. È composto da un elenco di intervalli di ID di ingredienti freschi, una riga vuota e un elenco di ID di ingredienti disponibili. Per esempio:

```
3-5
10-14
16-20
12-18

1
5
8
11
17
32
```

Gli intervalli di ID freschi sono inclusivi: l'intervallo `3-5` significa che gli ID di ingrediente `3`, `4` e `5` sono tutti freschi. Gli intervalli possono anche sovrapporsi; un ID di ingrediente è fresco se si trova in un intervallo qualsiasi.

Gli Elfi stanno cercando di determinare quali degli ID di ingredienti disponibili siano freschi. In questo esempio, si procede così:

- L'ID di ingrediente `1` è avariato perché non rientra in nessun intervallo.
- L'ID di ingrediente `5` è fresco perché rientra nell'intervallo `3-5`.
- L'ID di ingrediente `8` è avariato.
- L'ID di ingrediente `11` è fresco perché rientra nell'intervallo `10-14`.
- L'ID di ingrediente `17` è fresco perché rientra nell'intervallo `16-20` e anche nell'intervallo `12-18`.
- L'ID di ingrediente `32` è avariato.

Quindi, in questo esempio, **`3`** degli ID di ingredienti disponibili sono freschi.

**Elabora il file del database del nuovo sistema di gestione dell'inventario. Quanti degli ID di ingredienti disponibili sono freschi?**

> La risposta al tuo puzzle è stata `513`.

## Parte seconda

Gli Elfi iniziano a portare l'inventario avariato allo scivolo dei rifiuti in fondo alla cucina.

Per smettere di disturbarti ogni volta che ricevono nuovo inventario, gli Elfi vorrebbero conoscere tutti gli ID che gli intervalli di ID di ingredienti freschi considerano freschi. Un ID di ingrediente è comunque considerato fresco se si trova in un intervallo qualsiasi.

Ora la seconda sezione del database (gli ID di ingredienti disponibili) è irrilevante. Ecco gli intervalli di ID di ingredienti freschi dell'esempio precedente:

```
3-5
10-14
16-20
12-18
```

Gli ID di ingrediente che questi intervalli considerano freschi sono `3`, `4`, `5`, `10`, `11`, `12`, `13`, `14`, `15`, `16`, `17`, `18`, `19` e `20`. Quindi, in questo esempio, gli intervalli di ID di ingredienti freschi considerano freschi in totale **`14`** ID di ingrediente.

**Elabora di nuovo il file del database. Quanti ID di ingrediente sono considerati freschi secondo gli intervalli di ID di ingredienti freschi?**

> La risposta al tuo puzzle è stata `339668510830757`.
