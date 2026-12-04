from aoc_2026.reader import read_input


def count_squares(grid: str) -> int:
    rows = grid.split()
    trees = {(r, c) for r, row in enumerate(rows) for c, ch in enumerate(row) if ch == "#"}
    total = 0
    for r, row in enumerate(rows):
        cols = [c for c, ch in enumerate(row) if ch == "#"]
        # ogni coppia di alberi sulla stessa riga è il lato superiore di un possibile quadrato
        for i, c1 in enumerate(cols):
            for c2 in cols[i + 1:]:
                d = c2 - c1
                if (r + d, c1) in trees and (r + d, c2) in trees:
                    total += 1
    return total


EXAMPLES = {
    "#...# ..... ..... ..... #...#": 1,
    ".#..# ..... ..... .#..# .....": 1,
    "..... ..... .##.. .##.. .....": 1,
    "#.### .##.# ##.## .#.#. .##.#": 1,
    "#..# .##. .##. #..#": 2,
    "#...# ..... ..#.# ..... #.#.#": 2,
    "#...#.. ....... ..#...# ....... #...#.. ....... ..#...#": 2,
    ".##.. .##.# ..... #.##. ..##.": 2,
    "#.#.# ..... #.#.# ..... #.#.#": 5,
    "##### ##### ##### ##### #####": 30,
}
for grid, expected in EXAMPLES.items():
    assert count_squares(grid) == expected, (grid, count_squares(grid))

print(count_squares(read_input(__file__)))
