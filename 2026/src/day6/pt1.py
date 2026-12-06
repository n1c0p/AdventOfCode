from collections import defaultdict, deque
from math import isqrt

from aoc_2026.reader import read_input


def parse(text: str) -> dict[str, set[str]]:
    """Grafo non orientato: "5-7,6,2" collega 5 con 7, 6 e 2 (e viceversa)."""
    graph = defaultdict(set)
    for line in text.split():
        light, others = line.split("-")
        for other in others.split(","):
            graph[light].add(other)
            graph[other].add(light)
    return graph


def distances(graph: dict[str, set[str]], start: str) -> dict[str, int]:
    """BFS: distanza (numero di cavi) da `start` a ogni luce."""
    dist = {start: 0}
    queue = deque([start])
    while queue:
        node = queue.popleft()
        for nxt in graph[node]:
            if nxt not in dist:
                dist[nxt] = dist[node] + 1
                queue.append(nxt)
    return dist


def center(graph: dict[str, set[str]]) -> str:
    side = isqrt(len(graph))
    assert side * side == len(graph) and side % 2 == 1, "serve una griglia quadrata di lato dispari"

    # gli angoli sono le uniche luci con 2 soli collegamenti
    corners = [node for node, links in graph.items() if len(links) == 2]
    assert len(corners) == 4

    # in una griglia la distanza è quella di Manhattan: il centro è l'unica luce
    # che dista esattamente side - 1 cavi da tutti e quattro gli angoli
    from_corners = [distances(graph, c) for c in corners]
    half = side - 1
    (middle,) = [node for node in graph if all(d[node] == half for d in from_corners)]
    return middle


EXAMPLE = "7-8 6-9,8 1-4,6 5-7,6,2 9-2,4 3-1 8-3"
assert center(parse(EXAMPLE)) == "6"

if __name__ == "__main__":
    print(center(parse(read_input(__file__))))
