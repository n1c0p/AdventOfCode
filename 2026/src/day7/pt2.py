from collections import defaultdict
from fractions import Fraction

from aoc_2026.reader import read_input
from pt1 import EXAMPLE, parse  # stesse istruzioni della parte 1

Point = tuple[int, int]
# un'equazione lineare: {nome: coefficiente} = (costante x, costante y)
Equation = tuple[dict[str, Fraction], tuple[Fraction, Fraction]]


def equations(rules) -> list[Equation]:
    """Ogni istruzione è un'equazione lineare sulle posizioni (x e y hanno gli stessi coefficienti)."""
    eqs = []
    for name, kind, args in rules:
        if kind == "at":  # P = (x, y)
            coeffs, const = {name: 1}, args
        elif kind == "from":  # P - Q = (dx, dy)
            dx, dy, base = args
            coeffs, const = {name: 1, base: -1}, (dx, dy)
        else:  # 2P - A - B = 0
            a, b = args
            coeffs = defaultdict(int, {name: 2})
            coeffs[a] -= 1
            coeffs[b] -= 1
            const = (0, 0)
        eqs.append(({n: Fraction(c) for n, c in coeffs.items() if c}, tuple(map(Fraction, const))))
    return eqs


def solve(eqs: list[Equation]) -> dict[str, Point]:
    """Eliminazione di Gauss-Jordan esatta (Fraction) sul sistema sparso.

    Ogni equazione viene risolta rispetto a una sua variabile (il pivot), che poi viene
    sostituita in tutte le altre. Alla fine una variabile è determinata solo se la sua
    equazione non contiene altre variabili libere.
    """
    pivots: dict[str, Equation] = {}  # pivot -> equazione ridotta con coefficiente 1 sul pivot
    uses = defaultdict(set)  # variabile -> pivot le cui equazioni la contengono

    for coeffs, (cx, cy) in eqs:
        coeffs = dict(coeffs)
        # sostituisce i pivot già trovati
        for var in [v for v in coeffs if v in pivots]:
            k = coeffs.pop(var)
            p_coeffs, (px, py) = pivots[var]
            for v, c in p_coeffs.items():
                if v != var:
                    coeffs[v] = coeffs.get(v, 0) - k * c
                    if not coeffs[v]:
                        del coeffs[v]
            cx, cy = cx - k * px, cy - k * py
        if not coeffs:
            assert cx == cy == 0, "istruzioni incoerenti"
            continue
        # sceglie come pivot la variabile meno usata, per limitare il riempimento
        var = min(coeffs, key=lambda v: (len(uses[v]), v))
        k = coeffs[var]
        coeffs = {v: c / k for v, c in coeffs.items()}
        cx, cy = cx / k, cy / k
        # elimina il nuovo pivot dalle equazioni già ridotte
        for other in list(uses[var]):
            o_coeffs, (ox, oy) = pivots[other]
            m = o_coeffs.pop(var)
            for v, c in coeffs.items():
                if v != var:
                    o_coeffs[v] = o_coeffs.get(v, 0) - m * c
                    if o_coeffs[v]:
                        uses[v].add(other)
                    else:
                        del o_coeffs[v]
                        uses[v].discard(other)
            pivots[other] = (o_coeffs, (ox - m * cx, oy - m * cy))
        uses.pop(var, None)
        pivots[var] = (coeffs, (cx, cy))
        for v in coeffs:
            if v != var:
                uses[v].add(var)

    # determinate: equazioni rimaste con il solo pivot
    solved = {}
    for var, (coeffs, (cx, cy)) in pivots.items():
        if len(coeffs) == 1:
            assert cx.denominator == cy.denominator == 1, f"{var} non ha coordinate intere"
            solved[var] = (int(cx), int(cy))
    return solved


# sull'esempio il sistema completo ritrova la SHOVEL della parte 1
assert solve(equations(parse(EXAMPLE)))["SHOVEL"] == (10185, 13797)

if __name__ == "__main__":
    x, y = solve(equations(parse(read_input(__file__))))["X"]
    print(f"{x},{y}")
