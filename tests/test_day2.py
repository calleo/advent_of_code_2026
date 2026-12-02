from advent_of_code_2026.day2 import solve_day_2a, solve_day_2b


def test_day2a_sample_1():
    expected = 1+3+6+1+5
    actual = solve_day_2a(program=list("obbvb"))
    assert actual == expected

def test_day2a_sample_2():
    expected = 11
    actual = solve_day_2a(program=list("roygbv"))
    assert actual == expected

def test_day2a_sample_3():
    expected = 30
    actual = solve_day_2a(program=list("vbgyor"))
    assert actual == expected

def test_day2a_sample_4():
    expected = 35
    actual = solve_day_2a(program=list("vvvvvv"))
    assert actual == expected

def test_day2a():
    expected = 3692
    actual = solve_day_2a(file="day2.txt")
    assert actual == expected

def test_day2b_sample_1():
    expected = 32
    actual = solve_day_2b(program=list("rybryb"))
    assert actual == expected

def test_day2b_sample_2():
    expected = 33
    actual = solve_day_2b(program=list("vrvbvg"))
    assert actual == expected

def test_day2b_sample_3():
    expected = 55
    actual = solve_day_2b(program=list("groovyyoyo"))
    assert actual == expected

def test_day2b_sample_4():
    expected = 103
    actual = solve_day_2b(program=list("roygbvroygbvroygbv"))
    assert actual == expected

def test_day2b():
    expected = 6079
    actual = solve_day_2b(file="day2.txt")
    assert actual == expected