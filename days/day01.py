from collections.abc import Generator
from pathlib import Path

import typer

app = typer.Typer()

###############################################################################


def parser(line: str) -> tuple[str, int]:
    return line[0], int(line[1:])


def dial_v1() -> Generator[int, tuple[str, int]]:
    value = 50
    while True:
        way, amount = yield value
        match way:
            case "R":
                value = (value + amount) % 100
            case "L":
                value = (value - amount) % 100
            case _:
                raise RuntimeError


def dial_v2(value: int = 50) -> Generator[int, tuple[str, int]]:
    clicks = None
    while True:
        way, amount = yield clicks or 0
        clicks, amount = divmod(amount, 100)

        if way == "L" and amount != 0:
            amount = -amount
            if value == 0:
                amount += 100
            if (value + amount) % 100 == 0:
                amount += 100

        value += amount
        extra, value = divmod(value, 100)
        clicks += abs(extra)


@app.command()
def p1(name: Path) -> None:
    dial = dial_v1()
    _ = next(dial)

    with name.open() as content:
        instructions = (parser(line) for line in content)
        positions = (dial.send(ins) for ins in instructions)
        zeroes = (p == 0 for p in positions)
        typer.echo(sum(zeroes))


@app.command()
def p2(name: Path) -> None:
    dial = dial_v2()
    _ = next(dial)

    with name.open() as content:
        instructions = (parser(line) for line in content)
        clicks = (dial.send(ins) for ins in instructions)
        typer.echo(sum(clicks))


if __name__ == "__main__":
    app()
