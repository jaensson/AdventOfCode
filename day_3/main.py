import os
from lib.helpers import read_file
from typing import List


def main():
    input_file = f"{os.path.dirname(os.path.realpath(__file__))}/input.txt"
    lines = read_file(input_file)

    grid = lines

    print(part1(grid))
    print(part2(grid))


def part1(grid: List[str]):
    size = len(grid)

    squares = 0
    for y, row in enumerate(grid):
        for x, char in enumerate(row):
            if char != "#":
                continue

            for i in range(1, min(size - x, size - y)):
                if (grid[y][x + i] == "#" and 
                    grid[y + i][x] == "#" and 
                    grid[y + i][x + i] == "#"
                ):
                    squares += 1

    return squares


def part2(grid: List[str]):
    def is_valid_corner(grid: List[str], x: int, y: int):
        size = len(grid)
        return 0 <= x < size and 0 <= y < size and grid[y][x] == "#"

    size = len(grid)

    squares = 0
    for y, row in enumerate(grid):
        for x, char in enumerate(row):
            if char != "#":
                continue

            x_diff = size - x - 1
            y_diff = size - y - 1

            for second_y in range(y, min(y + y_diff, size) + 1):
                for second_x in range(x + 1, x + x_diff + 1):
                    if grid[second_y][second_x] != "#" or (second_x, second_y) == (x, y):
                        continue

                    offset_x, offset_y = second_x - x, second_y - y

                    if (is_valid_corner(grid, x - offset_y, y + offset_x) and 
                        is_valid_corner(grid, x - offset_y + offset_x, y + offset_x + offset_y)):
                        squares += 1

    return squares
