from aoc_2026.reader import read_input


def count_squares(grid: str) -> int:
    rows = grid.split()
    trees = sorted((r, c) for r, row in enumerate(rows) for c, ch in enumerate(row) if ch == "#")
    tree_set = set(trees)
    total = 0
    for i, (r1, c1) in enumerate(trees):
        for r2, c2 in trees[i + 1:]:  # ordinati per riga: dr >= 0
            dr, dc = r2 - r1, c2 - c1
            # dei 4 lati di un quadrato (v, ruotato 90°, 180°, 270°) solo uno ha dr >= 0 e dc > 0:
            # contando solo quello, ogni quadrato viene contato una volta sola
            if dc <= 0:
                continue
            # lato perpendicolare: v = (dr, dc) ruotato di 90° -> (dc, -dr)
            if (r1 + dc, c1 - dr) in tree_set and (r2 + dc, c2 - dr) in tree_set:
                total += 1
    return total


EXAMPLES = {
    "#...# ..... ..... ..... #...#": 1,
    ".#... ....# ..... #.... ...#.": 1,
    "..#.. ..... #...# ..... ..#..": 1,
    "....#.. ....... #...... ....... ......# ....... ..#....": 1,
    "#..#..# ....... ....... #..#..# ....... ....... #..#..#": 6,
    "..#.... ....#.. .#....# ...#... #....#. ..#.... ....#..": 6,
    "#.### .##.# ##.## .#.#. .##.#": 5,
    "####### ####### ####### ####### ####### ####### #######": 196,
}
for grid, expected in EXAMPLES.items():
    assert count_squares(grid) == expected, (grid, count_squares(grid))

print(count_squares(read_input(__file__)))
