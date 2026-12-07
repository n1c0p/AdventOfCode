import re

from aoc_2026.reader import read_input

Point = tuple[int, int]

AT = re.compile(r"(\w+) is at (-?\d+),(-?\d+)")
FROM = re.compile(r"(\w+) is ([+-]\d+),([+-]\d+) from (\w+)")
BETWEEN = re.compile(r"(\w+) is between (\w+) and (\w+)")


def parse(text: str) -> list[tuple[str, str, tuple]]:
    """Ogni riga diventa (nome, tipo, argomenti). Lo stesso nome può comparire su più righe."""
    rules = []
    for line in text.splitlines():
        if m := AT.fullmatch(line):
            rules.append((m[1], "at", (int(m[2]), int(m[3]))))
        elif m := FROM.fullmatch(line):
            rules.append((m[1], "from", (int(m[2]), int(m[3]), m[4])))
        elif m := BETWEEN.fullmatch(line):
            rules.append((m[1], "between", (m[2], m[3])))
        else:
            raise ValueError(f"riga non riconosciuta: {line!r}")
    return rules


def evaluate(kind: str, args: tuple, known: dict[str, Point]) -> Point | None:
    """Posizione data da una regola, oppure None se dipende da posizioni ancora ignote."""
    if kind == "at":
        return args
    if kind == "from":
        dx, dy, base = args
        if base in known:
            x, y = known[base]
            return x + dx, y + dy
        return None
    a, b = args
    if a in known and b in known:
        (ax, ay), (bx, by) = known[a], known[b]
        assert (ax + bx) % 2 == 0 and (ay + by) % 2 == 0, "punto medio non intero"
        return (ax + bx) // 2, (ay + by) // 2
    return None


def locate(rules: list[tuple[str, str, tuple]]) -> dict[str, Point]:
    """Propaga le posizioni note finché non se ne scoprono di nuove (punto fisso).

    Le regole che dipendono da nomi mai definiti, o da cicli, restano semplicemente
    irrisolte: sono le istruzioni "che non c'entrano" del testo.
    """
    known: dict[str, Point] = {}
    changed = True
    while changed:
        changed = False
        for name, kind, args in rules:
            point = evaluate(kind, args, known)
            if point is None:
                continue
            if name not in known:
                known[name] = point
                changed = True
            else:
                assert known[name] == point, f"definizioni incoerenti per {name}"
    return known


EXAMPLE = """A is at 10606,13707
B is +17,-161 from A
C is -91,+60 from D
E is at 10379,13888
G is +0,-0 from H
SHOVEL is between F and C
F is at 9960,13817
D is between E and B"""
assert locate(parse(EXAMPLE))["SHOVEL"] == (10185, 13797)

if __name__ == "__main__":
    x, y = locate(parse(read_input(__file__)))["SHOVEL"]
    print(f"{x},{y}")
