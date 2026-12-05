from aoc_2026.reader import read_input
from pt1 import EXAMPLE, parse, press  # stessi pulsanti della parte 1

LIMIT = 9999  # lo schermo mostra al massimo quattro cifre


def reachable_all(buttons: list[str]) -> set[int]:
    """Tutti i valori ottenibili da 0 con un numero qualsiasi di pressioni.

    I valori possibili sono al massimo 10000 (0..9999), quindi una BFS
    fino a punto fisso termina sempre.
    """
    seen = frontier = {0}
    while frontier:
        # un pulsante che supererebbe le quattro cifre non fa nulla: il valore resta lo stesso
        # (già visto), quindi basta scartare i risultati oltre il limite
        frontier = {n for v in frontier for b in buttons if (n := press(b, v)) <= LIMIT} - seen
        seen = seen | frontier
    return seen


assert sum(reachable_all(parse(EXAMPLE))) == 35332647

if __name__ == "__main__":
    print(sum(reachable_all(parse(read_input(__file__)))))
