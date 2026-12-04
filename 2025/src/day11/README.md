# Spiegazione dello Script

L'input descrive una rete di dispositivi: ogni riga ha la forma `aaa: bbb ccc`, cioè `aaa` invia dati a `bbb` e `ccc`. Bisogna contare i percorsi tra due dispositivi.

## Lettura dei Dati

`map_fn` divide ogni riga su `:` e restituisce `(genitore, set di figli)`. `create_graph` costruisce il grafo come dizionario `{dispositivo: set di figli}`.

### Parte 1: Percorsi da `you` a `out`

`part_1` fa una visita in ampiezza (BFS) con una `deque`, partendo da `you`. Non segna i nodi visitati, quindi ogni nodo viene messo in coda una volta per ogni percorso che lo raggiunge: ogni arrivo su `out` corrisponde a un percorso distinto.

```python
while frontier:
    node = frontier.popleft()
    if node == "out":
        paths += 1
    for next_node in circuit.get(node, set()):
        frontier.append(next_node)
```

Funziona perché il grafo non ha cicli e da `you` i percorsi sono pochi. Il numero di elementi in coda cresce con il numero di percorsi.

### Parte 2: Percorsi da `svr` a `out` che passano per `dac` e `fft`

Qui i percorsi sono centinaia di migliaia di miliardi: elencarli è impossibile. `dfs` li **conta** con una ricorsione memoizzata:

```python
if start == end:
    return 1
possibilities = sum(dfs(circuit, node, end, cache) for node in circuit.get(start, {}))
cache[(start, end)] = possibilities
```

Il numero di percorsi da un nodo è la somma dei percorsi dai suoi figli; la `cache` evita di ricalcolare lo stesso nodo.

Un percorso che tocca entrambi i nodi li attraversa in un certo ordine, quindi si scompone in tre tratti indipendenti e il totale è il **prodotto**:

- `svr → fft → dac → out`, oppure
- `svr → dac → fft → out`.

Il grafo non ha cicli, quindi solo uno dei due ordini è possibile: l'altro ha un tratto centrale con zero percorsi. Lo script sceglie l'ordine confrontando i percorsi da `svr` verso `fft` e verso `dac`. Una versione più robusta sommerebbe semplicemente i due prodotti, visto che quello impossibile vale `0`.
