import pathlib as pl
from enum import Enum, IntEnum


class SequenceType(Enum):
    MAIN = "main_case.txt"


test_cases_part_1 = {
    "roygbv": 11,
    "vbgyor": 30,
    "vvvvvv": 35,
}

test_cases_part_2 = {
    "rvvvbg": 33,
    "groovyyoyo": 55,
    "roygbvroygbvroygbv": 103,
    "rybryb": 32,
}


class Colour(IntEnum):
    RED = 1
    ORANGE = 2
    YELLOW = 3
    GREEN = 4
    BLUE = 5
    VIOLET = 6


colour_str_map = {"r": Colour.RED, "o": Colour.ORANGE, "y": Colour.YELLOW, "g": Colour.GREEN, "b": Colour.BLUE, "v": Colour.VIOLET}
str_colour_map = {v: k for k, v in colour_str_map.items()}


def read_input_file(file_path: pl.Path) -> str:
    return file_path.read_text().strip()


def convert_directions_to_colour_sequence(directions: str) -> list[Colour]:
    """Convert the directions string to a list of Colour enums."""
    return [colour_str_map[direction] for direction in directions]


def convert_colour_sequence_to_directions(colour_sequence: list[Colour]) -> str:
    """Convert a list of Colour enums back to a directions string."""
    return "".join(str_colour_map[colour] for colour in colour_sequence)


def calculate_distance(colour1: Colour, colour2: Colour, n_colours: int) -> int:
    """Calculate the distance between two colours, taking into account the circular nature of the colour sequence."""
    if colour1 == colour2:
        return n_colours
    elif colour1 < colour2:
        return colour2 - colour1
    else:
        return n_colours - (colour1 - colour2)


def follow_directions(directions: list[Colour]) -> int:
    """Part 1: Here, we follow the directions by 1. looking up each colour in the colour_str_map, 2. determine the distance to the next colour (note the circular nature of the colour sequence), and 3. return the total distance travelled."""
    current_colour = Colour.RED
    total_distance = 0
    n_colours = len(Colour)

    for colour in directions:
        distance = calculate_distance(current_colour, colour, n_colours)
        total_distance += distance
        current_colour = colour

    return total_distance


def reorder_directions_for_maximum_distance(directions: list[Colour]) -> list[Colour]:
    """Part 2: Reorder the directions to maximize the distance traveled.

    First naive thought: the optimal order should be sorted in a opposite order of how these are defined in the Colour enum, but start with the red colour since that is the initial colour.
    This is because the distance between two colours is maximized when they are as far apart as possible in the circular sequence, i.e., one colour "above" the other, except for the red colour.

    Example: If the input is "roygbv", the optimal order would be "rvbygo".
    """
    sort_sequence = [Colour.RED, Colour.VIOLET, Colour.BLUE, Colour.GREEN, Colour.YELLOW, Colour.ORANGE]

    return sorted(directions, key=lambda c: sort_sequence.index(c))


def main():
    parent_dir = pl.Path(__file__).parent
    run_type = SequenceType.MAIN

    directions = read_input_file(parent_dir / run_type.value)
    directions = convert_directions_to_colour_sequence(directions)

    # =============================================
    # Part one: xxx
    # =============================================

    print("\n==========\nPart 1\n==========\n")

    for test_direction, expected_value in test_cases_part_1.items():
        test_direction = convert_directions_to_colour_sequence(test_direction)
        value = follow_directions(test_direction)
        print(f"{value=}, {expected_value=}")

    final_value = follow_directions(directions)
    print(f"{final_value=}")  # final_value=3315

    # =============================================
    # Part two: xxx
    # =============================================

    print("\n==========\nPart 2\n==========\n")

    for test_direction, expected_value in test_cases_part_2.items():
        test_direction = convert_directions_to_colour_sequence(test_direction)
        reordered_test_direction = reorder_directions_for_maximum_distance(test_direction)
        print(f"Original: {convert_colour_sequence_to_directions(test_direction)}")
        print(f"Reordered: {convert_colour_sequence_to_directions(reordered_test_direction)}")
        value = follow_directions(reordered_test_direction)
        print(f"{value=}, {expected_value=}\n")

    reordered_final_directions = reorder_directions_for_maximum_distance(directions)
    maximum_distance = follow_directions(reordered_final_directions)
    print(f"{maximum_distance=}")  # maximum_distance=5407


if __name__ == "__main__":
    main()
