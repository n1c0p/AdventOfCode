from aoc_2026.reader import read_input


def fits(code: str, p: int) -> bool:
    # periodo p valido se ogni classe di resto (posizioni i, i+p, i+2p, ...) ha al più un colore noto
    return all(len(set(code[i::p]) - {"?"}) <= 1 for i in range(p))


def min_period(code: str) -> int:
    # ponytail: prova tutti i periodi, O(n²) nel caso peggiore; regge anche la stringa unica
    # della parte 2 (~20k caratteri, ~0.5 s) perché i periodi sbagliati falliscono presto
    return next(p for p in range(1, len(code) + 1) if fits(code, p))


EXAMPLE = {"rgbrgbrgbr": 3, "?rv": 2, "o??v???y": 5, "??bg?v??": 4, "??b?????": 1, "???": 1}
for code, expected in EXAMPLE.items():
    assert min_period(code) == expected, (code, min_period(code))

if __name__ == "__main__":
    print(sum(min_period(line) for line in read_input(__file__).split()))
