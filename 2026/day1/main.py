import pathlib as pl
from collections import defaultdict
from enum import Enum


class SequenceType(Enum):
    TEST = "test_sequence.txt"
    MAIN = "main_sequence.txt"


def read_sequence(file_path: str | pl.Path) -> dict[int, int]:
    """
    Reads a sequence of IDs
    """
    sequence: defaultdict[int, int] = defaultdict(int)
    with open(file_path, "r") as file:
        for line in file:
            line = line.strip()
            if line:
                sequence[int(line)] += 1
    return sequence


def sort_sequence_based_on_frequency(sequence: dict[int, int], reverse: bool = True) -> dict[int, int]:
    """
    Sorts the sequence based on frequency of IDs
    """
    return dict(sorted(sequence.items(), key=lambda item: item[1], reverse=reverse))


def get_top_three_multiplied(sorted_sequence: dict[int, int]) -> int:
    """
    Multiplies the top three IDs based on frequency
    """
    multiplied_top_three = 0
    top_three_items = list(sorted_sequence.items())[:3]
    if len(top_three_items) == 3:
        multiplied_top_three = top_three_items[0][0] * top_three_items[1][0] * top_three_items[2][0]
    return multiplied_top_three


def main():
    parent_dir = pl.Path(__file__).parent
    sequence_type = SequenceType.MAIN  # Change to SequenceType.MAIN for main sequence

    # =============================================
    # Part one: multiply the three most common IDs
    # =============================================

    sequence = read_sequence(parent_dir / sequence_type.value)
    sorted_ids = sort_sequence_based_on_frequency(sequence)
    multiplied_top_three_test = get_top_three_multiplied(sorted_ids)
    print("Multiplied Top Three Test Sequence:", multiplied_top_three_test)  # 208811148

    # =============================================
    # Part two: multiply the three least common IDs
    # =============================================

    sorted_ids_least_common = sort_sequence_based_on_frequency(sequence, reverse=False)
    multiplied_bottom_three_test = get_top_three_multiplied(sorted_ids_least_common)
    print("Multiplied Bottom Three Test Sequence:", multiplied_bottom_three_test)  # 36672000


if __name__ == "__main__":
    main()
