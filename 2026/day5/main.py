import pathlib as pl
from enum import Enum
from collections.abc import Callable
import math


class SequenceType(Enum):
    TEST = "test_case.txt"
    MAIN = "main_case.txt"


Operation = Callable[[int, int | None], int]


def add_number(initial_number: int, to_be_added: int) -> int:
    return initial_number + to_be_added


def multiply_by(initial_number: int, multiplication_factor: int) -> int:
    return initial_number * multiplication_factor


def convert_to_octal_representation(initial_number: int) -> int:
    if (max_power := math.log(initial_number, 8)).is_integer():
        max_power = int(max_power + 1)
    else:
        max_power = math.ceil(math.log(initial_number, 8))

    octal_representation: list[str] = ["x" for _ in range(int(max_power))]

    for i in range(int(max_power), 0, -1):
        new_number = initial_number // 8
        remainder = initial_number % 8

        # print(f"{i=}", initial_number, new_number, remainder)

        octal_representation[i - 1] = str(remainder)

        initial_number = new_number

    return int("".join(octal_representation))


def main():
    parent_dir = pl.Path(__file__).parent
    run_type = SequenceType.MAIN

    # =============================================
    # Part one: xxx
    # =============================================

    number = 175
    octal_representation = convert_to_octal_representation(number)
    print(octal_representation)

    # =============================================
    # Part two: xxx
    # =============================================


if __name__ == "__main__":
    main()
