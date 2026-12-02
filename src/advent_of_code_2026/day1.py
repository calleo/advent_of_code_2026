from collections import defaultdict
from functools import reduce

from advent_of_code_2026.inputs.read import read_input


def count_numbers(numbers: list[int]) -> defaultdict[int, int]:
    count = defaultdict[int, int](lambda: 0)
    for number in numbers:
        count[number] += 1
    return count


def sort_numbers(numbers: dict[int, int]) -> list[int]:
    numbers_tuple:list[tuple[int, int]] = [(key, value) for key, value in numbers.items()]
    numbers_tuple = sorted(numbers_tuple, key=lambda x: x[1], reverse=True)
    return [number[0] for number in numbers_tuple]


def solve_day_1a(file: str) -> int:
    numbers = read_input(file, fnc=lambda line: int(line))
    count = count_numbers(numbers)
    sorted_count = sort_numbers(count)
    return reduce(lambda x, y: x * y, sorted_count[0:3])


def solve_day_1b(file: str) -> int:
    numbers = read_input(file, fnc=lambda line: int(line))
    count = count_numbers(numbers)
    sorted_count = sort_numbers(count)
    return reduce(lambda x, y: x * y, sorted_count[-3:])
