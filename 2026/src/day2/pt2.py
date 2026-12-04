from collections import Counter

from aoc_2026.reader import read_input

COLORS = "roygbv"


def greedy_distance(program: str) -> int:
    left = Counter(COLORS.index(c) for c in program)  # colore -> istruzioni rimaste
    pos, total = 0, 0
    for _ in program:
        # step(target) = (target - pos - 1) % 6 + 1: scelgo il colore rimasto con il passo massimo
        target = max((t for t in left if left[t]), key=lambda t: (t - pos - 1) % 6)
        total += (target - pos - 1) % 6 + 1
        left[target] -= 1
        pos = target
    return total


assert greedy_distance("rybryb") == 32
assert greedy_distance("vrvbvg") == 33
assert greedy_distance("groovyyoyo") == 55
assert greedy_distance("roygbvroygbvroygbv") == 103

print(greedy_distance(read_input(__file__).strip()))
