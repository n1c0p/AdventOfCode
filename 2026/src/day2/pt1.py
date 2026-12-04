from aoc_2026.reader import read_input

COLORS = "roygbv"


def distance(program: str) -> int:
    pos, total = 0, 0  # pos = indice del colore corrente nel ciclo (parte da r)
    for c in program:
        target = COLORS.index(c)
        # passi in avanti fino al prossimo target; 0 diventa 6 (stesso colore = giro completo)
        step = (target - pos - 1) % 6 + 1
        total += step
        pos = target
    return total


assert distance("obbvb") == 16
assert distance("roygbv") == 11
assert distance("vbgyor") == 30
assert distance("vvvvvv") == 35

print(distance(read_input(__file__).strip()))
