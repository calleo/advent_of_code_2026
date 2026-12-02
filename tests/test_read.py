import pytest

from advent_of_code_2026.inputs.read import read_input


@pytest.mark.parametrize(
    "file,expected", [("day0a.txt", ["hej", "hej", "då"]), ("day0b.txt", [])]
)
def test_read_input(file: str, expected: list[str]):
    read_lines = read_input(file=file)
    assert expected == read_lines


def test_read_input_transform():
    expected = [1, 2, 3]
    read_lines = read_input(file="day0c.txt", fnc=lambda line: int(line))
    assert expected == read_lines
