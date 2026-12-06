from math import isqrt

from aoc_2026.reader import read_input
from pt1 import EXAMPLE, distances, parse  # stesso grafo della parte 1

Point = tuple[int, int]

# le 8 simmetrie del quadrato: 4 rotazioni, ciascuna con o senza ribaltamento
SYMMETRIES = [
    lambda x, y: (x, y), lambda x, y: (-y, x), lambda x, y: (-x, -y), lambda x, y: (y, -x),
    lambda x, y: (-x, y), lambda x, y: (y, x), lambda x, y: (x, -y), lambda x, y: (-y, -x),
]


def grid_coords(graph: dict[str, set[str]]) -> dict[str, Point]:
    """Coordinate (x, y) di ogni luce in un sistema locale qualsiasi.

    Con l'angolo A in (0, 0) e un angolo adiacente B in (s, 0), dove s = lato - 1,
    le distanze di Manhattan danno dA = x + y e dB = (s - x) + y, quindi:
    x = (dA - dB + s) / 2 e y = (dA + dB - s) / 2.
    """
    s = isqrt(len(graph)) - 1
    corners = [node for node, links in graph.items() if len(links) == 2]
    d_a = distances(graph, corners[0])
    corner_b = next(c for c in corners if d_a[c] == s)  # uno dei due angoli adiacenti ad A
    d_b = distances(graph, corner_b)
    return {n: ((d_a[n] - d_b[n] + s) // 2, (d_a[n] + d_b[n] - s) // 2) for n in graph}


def place(graph: dict[str, set[str]], anchors: dict[str, Point], target: str) -> Point:
    """Coordinate di `target` dopo aver orientato la griglia in modo che le luci `anchors` cadano dove richiesto."""
    local = grid_coords(graph)
    solutions = set()
    for sym in SYMMETRIES:
        # la prima ancora fissa la traslazione; le altre verificano la simmetria scelta
        first, (fx, fy) = next(iter(anchors.items()))
        sx, sy = sym(*local[first])
        dx, dy = fx - sx, fy - sy

        def moved(node: str) -> Point:
            x, y = sym(*local[node])
            return x + dx, y + dy

        if all(moved(node) == point for node, point in anchors.items()):
            solutions.add(moved(target))
    (result,) = solutions  # deve esistere un solo orientamento valido
    return result


assert place(parse(EXAMPLE), {"1": (11, 20), "2": (10, 22), "3": (12, 20)}, "7") == (12, 22)

if __name__ == "__main__":
    x, y = place(parse(read_input(__file__)), {"1": (47, 30), "2": (29, 59), "3": (56, 35)}, "2026")
    print(f"{x},{y}")
