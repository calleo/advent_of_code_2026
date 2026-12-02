

from advent_of_code_2026.inputs.read import read_input


def move_to_next(waypoints: list[str], start: str) -> tuple[int, list[str]]:
    moves = waypoints.index(start)+1
    return moves, (waypoints[moves:] + waypoints[:moves])

def solve_day_2a(file: str | None = None, start: str = "r", program: list[str] | None = None) -> int:
    waypoints = list("roygbv")
    moves = 0

    if file is not None:
        program = read_input(file, fnc=lambda line: [pos for pos in list(line)])[0]

    if program is None:
        raise Exception("Program not provided")

    else:
        program = list(program)

    _, waypoints = move_to_next(waypoints, start)

    for instr in program:
        _moves, waypoints = move_to_next(waypoints, instr)
        moves += _moves

    return moves

def solve_day_2b(file: str | None = None, start: str = "r", program: list[str] | None = None) -> int:
    waypoints = list("roygbv")
    moves = 0

    if not file is None:
        program = read_input(file, fnc=lambda line: [pos for pos in list(line)])[0]

    if program is None:
        raise Exception("Program not provided")
    else:
        program = list(program)

    _, waypoints = move_to_next(waypoints, start)

    while True:
        for waypoint in reversed(waypoints):
            if waypoint in program:
                program.remove(waypoint)
                _moves, waypoints = move_to_next(waypoints, waypoint)
                moves += _moves
                break

        if len(program) == 0:
            break

    return moves
