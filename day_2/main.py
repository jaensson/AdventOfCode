import os
from lib.helpers import read_file


def main():
    input_file = f"{os.path.dirname(os.path.realpath(__file__))}/input.txt"
    lines = read_file(input_file)

    program = lines[0]

    print(part1(program))
    print(part2(program))


def color_mapping():
    return {
        "r": 0,
        "o": 1,
        "y": 2,
        "g": 3,
        "b": 4,
        "v": 5,
    }


def part1(program: str):
    color_mappings = color_mapping()
    number_of_colors = len(color_mappings)
    starting_position = "r"

    current_position = starting_position
    steps = 0
    for waypoint in program:
        steps += number_of_colors - (color_mappings[current_position] - color_mappings[waypoint]) % number_of_colors
        current_position = waypoint
    return steps


def part2(program: str):
    color_mappings = color_mapping()
    number_of_colors = len(color_mappings)
    starting_position = "r"

    waypoints = list(program)
    sorted_waypoints = sorted(waypoints, key=lambda waypoint: (color_mappings[waypoint] - 1) % number_of_colors, reverse=True)

    current_position = starting_position
    steps = 0
    for waypoint in sorted_waypoints:
        steps += number_of_colors - (color_mappings[current_position] - color_mappings[waypoint]) % number_of_colors
        current_position = waypoint
    return steps
