from math import isqrt

from aoc_2026.reader import read_input
from pt1 import EXAMPLE, extend, parse  # stesso input e stesso algoritmo della parte 1

OFFSET = 100_000_000_000_000


def letter_at(seed: str, p: int) -> str:
    """Lettera in posizione p (contata da 0) della stringa estesa, senza costruirla.

    Il passo n aggiunge un blocco di n lettere che inizia in off(n) = L + n(n-1)/2,
    con L = len(seed). La lettera j del blocco (0 <= j < n) è la copia della lettera
    in posizione 2n - 2 - j: il blocco copia al contrario le posizioni n-1 .. 2n-2.
    Si risale quindi da p alla sua sorgente, molto più piccola (circa 2·sqrt(2p)),
    finché non si cade nel seme.
    """
    size = len(seed)
    while p >= size:
        q = p - size
        n = (1 + isqrt(1 + 8 * q)) // 2  # il più grande n con n(n-1)/2 <= q
        j = q - n * (n - 1) // 2
        p = 2 * n - 2 - j
    return seed[p]


def password(seed: str, start: int, length: int) -> str:
    return "".join(letter_at(seed, p) for p in range(start - 1, start - 1 + length))


# letter_at deve coincidere con la stringa costruita davvero dalla parte 1
built = extend("abcde", 5000)
assert all(letter_at("abcde", p) == c for p, c in enumerate(built))

seed, start, length = parse(EXAMPLE)
assert password(seed, start, length) == "dceacbed"
assert password(seed, start + OFFSET, length) == "edebcaac"

if __name__ == "__main__":
    seed, start, length = parse(read_input(__file__))
    print(password(seed, start + OFFSET, length))
