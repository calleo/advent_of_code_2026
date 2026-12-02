from advent_of_code_2026.day1 import solve_day_1a, solve_day_1b


def test_day1a_sample():
    expected = 186276
    actual = solve_day_1a(file="day1a-sample.txt")
    assert actual == expected


def test_day1a():
    expected = 136963232
    actual = solve_day_1a(file="day1a.txt")
    assert actual == expected


def test_day1b_sample():
    expected = 193050
    actual = solve_day_1b(file="day1a-sample.txt")
    assert actual == expected


def test_day1b():
    expected = 482478000
    actual = solve_day_1b(file="day1a.txt")
    assert actual == expected
