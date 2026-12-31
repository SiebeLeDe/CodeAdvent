from dataclasses import dataclass, field
from enum import Enum
import pathlib as pl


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


def sort_tuple_of_tuple_by_first_element(tuple_of_tuples: tuple[tuple[int, int], ...]) -> tuple[tuple[int, int], ...]:
    """
    Sorts a tuple of tuples by the first element of each tuple, and then by the second element of each tuple if the first elements are equal. Returns a new tuple of tuples.
    """
    return tuple(sorted(tuple_of_tuples, key=lambda x: (x[0], x[1])))


def detect_regular_squares_with_pair(first_tree: tuple[int, int], second_tree: tuple[int, int], trees: list[tuple[int, int]]) -> tuple[bool, tuple[tuple[int, int], ...]]:
    """
    Given two trees, detects if they are part of a square with other two trees
    """
    if first_tree[0] != second_tree[0]:
        return False, ()

    distance = second_tree[1] - first_tree[1]
    third_tree = (first_tree[0] + distance, first_tree[1])
    fourth_tree = (second_tree[0] + distance, second_tree[1])

    return (third_tree in trees and fourth_tree in trees, (first_tree, second_tree, third_tree, fourth_tree))


def detect_rotated_squares_with_pair(first_tree: tuple[int, int], second_tree: tuple[int, int], trees: list[tuple[int, int]]) -> tuple[bool, tuple[tuple[int, int], ...]]:
    """
    Given two trees, detects if they are part of a rotated square with other two trees.
    The idea is that the distance between the two trees is the same as the distance between the other two trees, but that the x and y coordinates may sum up to the total distance.
    For example, if the two trees are at (0, 0) and (1, 3), the x distance is 1 and the y distance is 3, so we check the movements (0, 4)
    """

    x_distance = second_tree[0] - first_tree[0]
    y_distance = second_tree[1] - first_tree[1]
    third_tree = (second_tree[0] + y_distance, second_tree[1] - x_distance)
    fourth_tree = (first_tree[0] + y_distance, first_tree[1] - x_distance)

    if third_tree[0] < 0 or third_tree[1] < 0 or fourth_tree[0] < 0 or fourth_tree[1] < 0:
        return (False, (first_tree, second_tree, third_tree, fourth_tree))

    # Check if any of the trees are the same coordinates, which would mean they are not distinct trees
    if len({first_tree, second_tree, third_tree, fourth_tree}) < 4:
        return (False, (first_tree, second_tree, third_tree, fourth_tree))

    value = third_tree in trees and fourth_tree in trees
    # print(f"Checking for rotated square with pair {first_tree} and {second_tree}, x_distance={x_distance}, y_distance={y_distance}, value={value}")
    return (value, (first_tree, second_tree, third_tree, fourth_tree))


@dataclass
class Forest:
    trees: list[tuple[int, int]] = field(default_factory=list)  # each tree is described by an x, y position given by the index

    @property
    def grouped_trees_by_row(self) -> dict[int, list[tuple[int, int]]]:
        ret_dict: dict[int, list[tuple[int, int]]] = {}
        for tree in self.trees:
            if tree[0] not in ret_dict:
                ret_dict[tree[0]] = []
            ret_dict[tree[0]].append(tree)

        return ret_dict

    def get_squares_with_trees(self, allow_for_rotated_squares: bool = False) -> tuple[int, set[tuple[tuple[int, int], ...]]]:
        """
        Returns a list of all the squares that contain trees
        """
        already_counted_pairs: set[tuple[tuple[int, int], ...]] = set()
        for i in range(len(self.trees)):
            for j in range(i + 1, len(self.trees)):
                first_tree = self.trees[i]
                second_tree = self.trees[j]

                if allow_for_rotated_squares:
                    valid_square, trees = detect_rotated_squares_with_pair(first_tree, second_tree, self.trees)
                else:
                    valid_square, trees = detect_regular_squares_with_pair(first_tree, second_tree, self.trees)

                trees = sort_tuple_of_tuple_by_first_element(trees)
                already_counted_pairs.add(trees) if valid_square else None

        return len(already_counted_pairs), already_counted_pairs

    def generate_square_from_tuple(self, trees: tuple[tuple[int, int], ...]) -> list[list[str]]:
        """
        Generates a square from a tuple of trees
        """
        min_x = min(tree[0] for tree in self.trees)
        max_x = max(tree[0] for tree in self.trees)
        min_y = min(tree[1] for tree in self.trees)
        max_y = max(tree[1] for tree in self.trees)

        square = []
        for i in range(min_x, max_x + 1):
            row = []
            for j in range(min_y, max_y + 1):
                if (i, j) in trees:
                    row.append("#")
                else:
                    row.append(".")
            square.append(row)

        return square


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
    file_content = read_input_file(parent_dir / run_type.value)
    complete_forest = convert_input_str_to_forest(file_content)

    # =============================================
    # Part one: xxx
    # =============================================

    for test_case, expected in test_cases_part_1.items():
        forest = convert_input_str_to_forest(test_case)
        print(f"got {forest.get_squares_with_trees()[0]}, {expected=}")

    n_squares, _ = complete_forest.get_squares_with_trees()
    print(n_squares)

    # =============================================
    # Part two: xxx
    # =============================================

    for i, (test_case, expected) in enumerate(test_cases_part_2.items(), 1):
        forest = convert_input_str_to_forest(test_case)
        n_squares, tree_tuples = forest.get_squares_with_trees(allow_for_rotated_squares=True)

        print(f"Case {i}: got {n_squares}, {expected=}")

        test_file = parent_dir / f"square_results_{i}.txt"
        with open(test_file, "w") as f:
            f.write(f"Case {i}: got {n_squares}, {expected=}")
            lines = []
            for _ in range(n_squares):
                lines.append("\n" + "\n".join("".join(row) for row in forest.generate_square_from_tuple(tree_tuples.pop())) + "\n")
            f.writelines(lines)

    # n_squares = complete_forest.get_squares_with_trees(allow_for_rotated_squares=True)
    # print(n_squares)


if __name__ == "__main__":
    main()
