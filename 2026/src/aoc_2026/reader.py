from pathlib import Path


def read_input(script: str, example: bool = False) -> str:
    """Legge input.txt (o input_example.txt) dalla cartella dello script chiamante.

    Uso: read_input(__file__)
    """
    name = "input_example.txt" if example else "input.txt"
    return (Path(script).parent / name).read_text()
