import pathlib as pl
from dataclasses import dataclass, field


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


@dataclass
class Forest:
    trees: list[tuple[int, int]] = field(default_factory=list)  # each tree is described by an x, y position given by the index

    @property
    def sort_trees_by_row(self) -> dict[int, list[tuple[int, int]]]:
        """
        xxx
        """
        ret_dict: dict[int, list[tuple[int, int]]] = {}
        for tree in self.trees:
            if tree[0] not in self.trees:
                ret_dict[tree[0]] = []
            ret_dict[tree[0]].append(tree)

        return ret_dict

    def get_squares_with_trees(self) -> int:
        """
        Returns a list of all the squares that contain trees
        """
        sorted_trees = self.sort_trees_by_row
        n_squares = 0
        for trees in sorted_trees.values():
            for i, row_tree in enumerate(trees):
                for pair_tree in trees[i:]:
                    distance = pair_tree[0] - row_tree[0]

                    if (row_tree[0], row_tree[1] + distance) in self.trees and (pair_tree[0], pair_tree[1] - distance) in self.trees:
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
        # print(forest.sort_trees_by_row)
        print(f"got {forest.get_squares_with_trees()}, {expected=}")

    # =============================================
    # Part two: xxx
    # =============================================


if __name__ == "__main__":
    main()
