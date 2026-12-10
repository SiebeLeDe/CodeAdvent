import pathlib as pl
from dataclasses import dataclass, field
from enum import Enum


test_cases_part_1 = {
    """
    #...#
    .....
    .....
    .....
    #...#
    """: 1,
    """
    .#..#
    .....
    .....
    .#..#
    .....
    """: 1,
    """
    .....
    .....
    .##..
    .##..
    .....
    """: 1,
    """
    #.###
    .##.#
    ##.##
    .#.#.
    .##.#
    """: 1,
    """
    #..#
    .##.
    .##.
    #..#
    """: 2,
    """
    #...#
    .....
    ..#.#
    .....
    #.#.#
    """: 2,
    """
    #...#..
    .......
    ..#...#
    .......
    #...#..
    .......
    ..#...#
    """: 2,
    """
    .##..
    .##.#
    .....
    #.##.
    ..##.
    """: 2,
    """
    #.#.#
    .....
    #.#.#
    .....
    #.#.#
    """: 5,
    """
    #####
    #####
    #####
    #####
    #####
    """: 30,
}

test_cases_part_2: dict[str, int] = {
    """
#...#
.....
.....
.....
#...#
""": 1,
    """
.#...
....#
.....
#....
...#.
""": 1,
    """
..#..
.....
#...#
.....
..#..
""": 1,
    """
....#..
.......
#......
.......
......#
.......
..#....
""": 1,
    """
#..#..#
.......
.......
#..#..#
.......
.......
#..#..#
""": 6,
    """
..#....
....#..
.#....#
...#...
#....#.
..#....
....#..
""": 6,
    """
#.###
.##.#
##.##
.#.#.
.##.#
""": 5,
    """
#######
#######
#######
#######
#######
#######
#######
""": 196,
}


@dataclass
class Forest:
    trees: list[tuple[int, int]] = field(default_factory=list)  # each tree is described by an x, y position given by the index

    @property
    def grouped_trees_by_row(self) -> dict[int, list[tuple[int, int]]]:
        """
        xxx
        """
        ret_dict: dict[int, list[tuple[int, int]]] = {}
        for tree in self.trees:
            if tree[0] not in ret_dict:
                ret_dict[tree[0]] = []
            ret_dict[tree[0]].append(tree)

        return ret_dict

    def get_squares_with_trees(self, allow_for_rotated_squares: bool = False) -> int:
        """
        Returns a list of all the squares that contain trees
        """
        sorted_trees = self.grouped_trees_by_row
        n_squares = 0
        for row_trees in sorted_trees.values():
            for i in range(len(row_trees)):
                for j in range(i + 1, len(row_trees)):
                    first_tree = row_trees[i]
                    second_tree = row_trees[j]
                    distance = second_tree[1] - first_tree[1]
                    # print(f"\n{i},{j}")
                    # print(first_tree)
                    # print(second_tree)
                    # print((first_tree[0] + distance, first_tree[1]), (first_tree[0] + distance, first_tree[1]) in self.trees)
                    # print((second_tree[0] + distance, second_tree[1]), (second_tree[0] + distance, second_tree[1]) in self.trees)
                    if (first_tree[0] + distance, first_tree[1]) in self.trees and (second_tree[0] + distance, second_tree[1]) in self.trees:
                        n_squares += 1

        return n_squares

    def __contains__(self, item: tuple[int, int]) -> bool:
        return item in self.trees


def read_input_file(input_file: pl.Path) -> str:
    """Reads the input file and returns the content"""
    return input_file.read_text()


def convert_input_str_to_forest(input: str) -> Forest:
    """
    Reads the input string data and returns a `Forest` instance containing the trees

    Input may look like this:

    #.#.#
    .....
    #.#.#
    .....
    #.#.#

    with each `#` indicating a tree.
    """
    lines = input.strip().splitlines()
    trees = []

    for i, line in enumerate(lines):
        line = line.strip()  # This is to fix indented line such as given in the examples
        for j, char in enumerate(line):
            if char == "#":
                trees.append((i, j))

    return Forest(trees=trees)


class SequenceType(Enum):
    TEST = "test_case.txt"
    MAIN = "main_case.txt"


def main():
    parent_dir = pl.Path(__file__).parent
    run_type = SequenceType.MAIN

    # =============================================
    # Part one: xxx
    # =============================================

    for test_case, expected in test_cases_part_1.items():
        forest = convert_input_str_to_forest(test_case)
        # print(forest.trees)
        # print(forest.grouped_trees_by_row)
        print(f"got {forest.get_squares_with_trees()}, {expected=}")

    file_content = read_input_file(parent_dir / run_type.value)
    forest = convert_input_str_to_forest(file_content)
    n_squares = forest.get_squares_with_trees()
    print(n_squares)

    # =============================================
    # Part two: xxx
    # =============================================


if __name__ == "__main__":
    main()
