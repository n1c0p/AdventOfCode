from aoc_2026.reader import read_input


def press(button: str, value: int) -> int:
    """Applica un pulsante (senza parentesi quadre) al valore mostrato sullo schermo."""
    if button == "oct":
        return int(oct(value)[2:])  # oct(123) -> "0o173" -> 173
    if button == "bksp":
        return value // 10  # toglie l'ultima cifra; una cifra sola diventa 0
    if button[0] == "*":
        return value * int(button[1:])
    if button[0] == "/":
        return value // int(button[1:])
    if "->" in button:
        a, b = button.split("->")
        return int(str(value).replace(a, b))
    # [A]: accoda A, ma uno 0 iniziale viene sostituito
    return int(button) if value == 0 else int(f"{value}{button}")


def reachable(buttons: list[str], presses: int = 3) -> set[int]:
    """Tutti i valori ottenibili da 0 con al massimo `presses` pressioni (BFS a livelli)."""
    seen = frontier = {0}
    for _ in range(presses):
        frontier = {press(b, v) for v in frontier for b in buttons}
        seen = seen | frontier
    return seen


def parse(text: str) -> list[str]:
    # "[9] [*9] [1->9]" -> ["9", "*9", "1->9"]
    return [token.strip("[]") for token in text.split()]


EXAMPLE = "[9] [*9] [/2] [1->9] [oct] [bksp]"
assert press("*11", 123) == 1353 and press("/7", 118) == 16 and press("1->8", 101) == 808
assert press("0->8", 0) == 8 and press("oct", 173) == 255 and press("bksp", 26) == 2
assert sum(reachable(parse(EXAMPLE))) == 4268

if __name__ == "__main__":
    print(sum(reachable(parse(read_input(__file__)))))
