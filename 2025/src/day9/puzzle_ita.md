# Giorno 9: Cinema

Scivoli giù per il palo dei pompieri nell'angolo del parco giochi e atterri nel cinema della base del Polo Nord!

## Parte prima

Il cinema ha un grande pavimento piastrellato con un motivo interessante. Gli Elfi qui stanno ridecorando la sala sostituendo alcune delle piastrelle quadrate della grande griglia che formano. Alcune piastrelle sono rosse; gli Elfi vorrebbero trovare il rettangolo più grande che abbia piastrelle rosse in due dei suoi angoli opposti. Hanno persino una lista delle posizioni delle piastrelle rosse nella griglia (il tuo input del puzzle).

Per esempio:

```
7,1
11,1
11,7
9,7
9,5
2,5
2,3
7,3
```

Mostrando le piastrelle rosse come `#` e le altre come `.`, la disposizione di piastrelle rosse qui sopra apparirebbe così:

```
..............
.......#...#..
..............
..#....#......
..............
..#......#....
..............
.........#.#..
..............
```

Puoi scegliere due piastrelle rosse qualsiasi come angoli opposti del tuo rettangolo; il tuo obiettivo è trovare il rettangolo più grande possibile.

Per esempio, potresti formare un rettangolo (mostrato come `O`) con un'area di `24` tra `2,5` e `9,7`:

```
..............
.......#...#..
..............
..#....#......
..............
..OOOOOOOO....
..OOOOOOOO....
..OOOOOOOO.#..
..............
```

Oppure potresti formare un rettangolo con area `35` tra `7,1` e `11,7`:

```
..............
.......OOOOO..
.......OOOOO..
..#....OOOOO..
.......OOOOO..
..#....OOOOO..
.......OOOOO..
.......OOOOO..
..............
```

Potresti persino formare un rettangolo sottile con un'area di appena `6` tra `7,3` e `2,3`:

```
..............
.......#...#..
..............
..OOOOOO......
..............
..#......#....
..............
.........#.#..
..............
```

Alla fine, il rettangolo più grande che puoi formare in questo esempio ha area `50`. Un modo per ottenerlo è tra `2,5` e `11,1`:

```
..............
..OOOOOOOOOO..
..OOOOOOOOOO..
..OOOOOOOOOO..
..OOOOOOOOOO..
..OOOOOOOOOO..
..............
.........#.#..
..............
```

**Usando due piastrelle rosse come angoli opposti, qual è l'area più grande di un rettangolo che puoi formare?**

> La risposta al tuo puzzle è stata `4748985168`.

## Parte seconda

Gli Elfi si sono appena ricordati: possono sostituire solo piastrelle rosse o verdi. Quindi il tuo rettangolo può includere solo piastrelle rosse o verdi.

Nella tua lista, ogni piastrella rossa è collegata a quella rossa precedente e a quella successiva da una linea retta di piastrelle verdi. La lista è circolare, quindi la prima piastrella rossa è collegata anche all'ultima. Le piastrelle adiacenti nella lista si trovano sempre sulla stessa riga o sulla stessa colonna.

Usando lo stesso esempio di prima, le piastrelle segnate con `X` sarebbero verdi:

```
..............
.......#XXX#..
.......X...X..
..#XXXX#...X..
..X........X..
..#XXXXXX#.X..
.........X.X..
.........#X#..
..............
```

Inoltre, anche tutte le piastrelle all'interno di questo anello di piastrelle rosse e verdi sono verdi. Quindi, in questo esempio, queste sono le piastrelle verdi:

```
..............
.......#XXX#..
.......XXXXX..
..#XXXX#XXXX..
..XXXXXXXXXX..
..#XXXXXX#XX..
.........XXX..
.........#X#..
..............
```

Le piastrelle rimanenti non sono mai né rosse né verdi.

Il rettangolo che scegli deve comunque avere piastrelle rosse negli angoli opposti, ma tutte le altre piastrelle che include ora devono essere rosse o verdi. Questo limita notevolmente le tue opzioni.

Per esempio, potresti formare un rettangolo di piastrelle rosse e verdi con un'area di `15` tra `7,3` e `11,1`:

```
..............
.......OOOOO..
.......OOOOO..
..#XXXXOOOOO..
..XXXXXXXXXX..
..#XXXXXX#XX..
.........XXX..
.........#X#..
..............
```

Oppure potresti formare un rettangolo sottile con un'area di `3` tra `9,7` e `9,5`:

```
..............
.......#XXX#..
.......XXXXX..
..#XXXX#XXXX..
..XXXXXXXXXX..
..#XXXXXXOXX..
.........OXX..
.........OX#..
..............
```

Il rettangolo più grande che puoi formare in questo esempio usando solo piastrelle rosse e verdi ha area `24`. Un modo per ottenerlo è tra `9,5` e `2,3`:

```
..............
.......#XXX#..
.......XXXXX..
..OOOOOOOOXX..
..OOOOOOOOXX..
..OOOOOOOOXX..
.........XXX..
.........#X#..
..............
```

**Usando due piastrelle rosse come angoli opposti, qual è l'area più grande di un rettangolo che puoi formare usando solo piastrelle rosse e verdi?**

> La risposta al tuo puzzle è stata `1550760868`.
