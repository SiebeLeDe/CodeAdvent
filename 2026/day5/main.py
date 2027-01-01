import pathlib as pl
from enum import Enum
from typing import Protocol
import math
import itertools as it
from collections import deque


class SequenceType(Enum):
    TEST = "test_case.txt"
    MAIN = "main_case.txt"


class Operation(Protocol):
    def __call__(self, number: int) -> int: ...


class AppendNumber:
    def __init__(self, append_with: int):
        self.append_with: int = append_with

    def __call__(self, number: int) -> int:
        return int(f"{number}{self.append_with}")

    def __str__(self) -> str:
        return f"[{self.append_with}]"


class MultiplyNumber:
    def __init__(self, multiply_by: int):
        self.multiply_by: int = multiply_by

    def __call__(self, number: int) -> int:
        return number * self.multiply_by

    def __str__(self) -> str:
        return f"[*{self.multiply_by}]"


class DivideNumber:
    def __init__(self, divide_by: int):
        self.divide_by: int = divide_by

    def __call__(self, number: int) -> int:
        return number // self.divide_by

    def __str__(self) -> str:
        return f"[/{self.divide_by}]"


class OctalRepresentation:
    def __call__(self, number: int) -> int:
        if number == 0:
            return 0

        if (max_power := math.log(number, 8)).is_integer():
            max_power = int(max_power + 1)
        else:
            max_power = math.ceil(math.log(number, 8))

        octal_representation: list[str] = ["x" for _ in range(int(max_power))]

        for i in range(int(max_power), 0, -1):
            new_number = number // 8
            remainder = number % 8

            # print(f"{i=}", number, new_number, remainder)

            octal_representation[i - 1] = str(remainder)

            number = new_number

        return int("".join(octal_representation))

    def __str__(self) -> str:
        return "[oct]"


class ReplaceDigits:
    def __init__(self, target: int, replace_by: int):
        self.target: int = target
        self.replace_by: int = replace_by

    def __call__(self, number: int) -> int:
        string_representation = str(number)
        replaced_string = string_representation.replace(str(self.target), str(self.replace_by))
        return int(replaced_string)

    def __str__(self) -> str:
        return f"[{self.target}->{self.replace_by}]"


class Backspace:
    def __call__(self, number: int) -> int:
        string_representation = str(number)
        return int(str(number)[:-1]) if len(string_representation) > 1 else 0

    def __str__(self) -> str:
        return "[bksp]"


def read_instructions(instructions: str) -> list[Operation]:
    """Reads the string containing instructions specified by the squara brackets [...] and returns a list of Operations"""

    individual_instructions = instructions.split()
    operations = []

    for instruction in individual_instructions:
        instruction = instruction.replace("[", "").replace("]", "")

        if instruction == "oct":
            operations.append(OctalRepresentation())
        elif instruction == "bksp":
            operations.append(Backspace())
        elif instruction[0] == "*":
            operations.append(MultiplyNumber(int(instruction[1])))
        elif instruction[0] == "/":
            operations.append(DivideNumber(int(instruction[1])))
        elif "->" in instruction:
            target, replace_by = instruction.split("->")
            operations.append(ReplaceDigits(int(target), int(replace_by)))
        elif len(instruction) == 1:
            operations.append(AppendNumber(int(instruction)))
        else:
            raise ValueError(f"No valid instruction for {instruction}")

    return operations


def create_collection_of_operations(operations: list[Operation]) -> list[it.product]:
    """Creates collections of operations, i.e., a combination of operations including:
    1. single operation
    2. double operations (tuple)
    3. triple operations (tuple)
    """
    all_operations = []
    for repeat_index in range(1, 3, 1):
        all_operations.extend(list(it.product(operations, repeat=repeat_index)))

    return all_operations


def perform_operations(number: int, *operations: Operation) -> int:
    for operation in operations:
        number = operation(number)
        if number > 9999:
            return 0
    return number


test_case = "[9] [*9] [/2] [1->9] [oct] [bksp]"
main_case = "[*5] [oct] [7] [0->9] [bksp] [8] [1->9] [/3] [*6]"


def main():

    # =============================================
    # Part one: xxx
    # =============================================

    operations = read_instructions(main_case)
    representations = [str(operation) for operation in operations]
    print(" ".join(representations))

    all_operations = create_collection_of_operations(operations)

    results: dict[int, str] = {}
    initial_number = 0
    for op_combination in all_operations:
        value = perform_operations(initial_number, *op_combination)
        representation = [str(operation) for operation in op_combination]
        results[value] = " ".join(representation)

    print(sorted(results))
    print(sum(results.keys()))

    # =============================================
    # Part two: xxx
    # =============================================

    # Assumption: if any button presses are allowed, would it be possible to completely fill up any digit between 0 and 9999?
    summed = (9999 + 1) * (9999 + 1) // 2  # 50000000, but this is too large according to the site, although it is the upper limit...

    # Alternative approach: don't try to find all possible operations; focus instead on applying any of the operations on a queue of numbers and add to the queue when new numbers can be added

    numbers = {0}
    queue = deque(numbers)

    while queue:
        number = queue.pop()
        for operation in operations:
            new_number = perform_operations(number, operation)
            if new_number not in numbers:
                queue.append(new_number)
                numbers.add(new_number)
    print(sum(numbers))


if __name__ == "__main__":
    main()
