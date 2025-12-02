import re
from collections.abc import Iterator
from pathlib import Path

import typer

app = typer.Typer()

###############################################################################


def numbers(content: str) -> Iterator[str]:
    for entry in content.strip().split(","):
        match entry.split("-"):
            case [num]:
                yield num
            case [start, stop]:
                yield from (str(i) for i in range(int(start), int(stop) + 1))
            case _:
                raise RuntimeError


def is_invalid(num: str) -> bool:
    length = len(num)
    if length % 2 != 0:
        return False

    mid = length // 2
    return num[:mid] == num[mid:]


@app.command()
def p1(path: Path) -> None:
    with path.open() as file:
        content = file.read()

    result = sum(int(num) for num in numbers(content) if is_invalid(num))
    typer.echo(result)


REPEATING = re.compile(r"^(\d+)(\1)+$")


@app.command()
def p2(path: Path) -> None:
    with path.open() as file:
        content = file.read()

    result = sum(int(num) for num in numbers(content) if REPEATING.match(num))
    typer.echo(result)


if __name__ == "__main__":
    app()
