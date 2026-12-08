import re

from aoc_2026.reader import read_input


def parse(text: str) -> tuple[str, int, int]:
    """Restituisce (seme, inizio della password contato da 1, lunghezza della password)."""
    seed = re.search(r"Seed: (\w+)", text)[1]
    start = int(re.search(r"Password start: (\d+)", text)[1])
    length = int(re.search(r"Password length: (\d+)", text)[1])
    return seed, start, length


def extend(seed: str, size: int) -> str:
    """Applica i passi dell'algoritmo finché la stringa non ha almeno `size` lettere."""
    s = list(seed)
    n = 1
    while len(s) < size:
        # passo n: le n lettere a partire dalla n-esima (indici n-1 .. 2n-2), copiate al contrario
        s.extend(reversed(s[n - 1 : 2 * n - 1]))
        n += 1
    return "".join(s)


def password(seed: str, start: int, length: int) -> str:
    end = start - 1 + length  # "start" conta da 1
    return extend(seed, end)[start - 1 : end]


EXAMPLE = "Seed: abcde\nPassword start: 60\nPassword length: 8"
assert extend("abcde", 71) == "abcdeacbedccaedebcaecdebcaaccdebcdeaccdebbedeaccdeacbedeaccdceacbedeacc"
assert password(*parse(EXAMPLE)) == "dceacbed"

if __name__ == "__main__":
    print(password(*parse(read_input(__file__))))
