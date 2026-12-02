import os
from collections.abc import Callable
from pathlib import Path
from typing import Any, overload


@overload
def read_input(file: str) -> list[str]: ...
@overload
def read_input[T](file: str, fnc: Callable[[str], T]) -> list[T]: ...
def read_input(file: str, fnc: Callable[[str], Any] = str) -> list[Any]:
    curr_dir = Path(os.path.dirname(__file__))
    with open(curr_dir / file, "r") as day_file:
        lines = [line.strip() for line in day_file]

    first_non_empty = -1
    lines.reverse()
    for index, line in enumerate(lines):
        if line != "":
            first_non_empty = index
            break

    if first_non_empty == -1:
        return []

    lines = lines[first_non_empty:]
    lines.reverse()

    return [fnc(line) for line in lines]
