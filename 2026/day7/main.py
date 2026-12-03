import pathlib as pl
from enum import Enum


class SequenceType(Enum):
    TEST = "test_case.txt"
    MAIN = "main_case.txt"


def main():
    parent_dir = pl.Path(__file__).parent
    run_type = SequenceType.MAIN

    # =============================================
    # Part one: xxx
    # =============================================

    # =============================================
    # Part two: xxx
    # =============================================


if __name__ == "__main__":
    main()
