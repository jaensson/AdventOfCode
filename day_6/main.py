import os
from lib.helpers import read_file
from typing import List
from copy import deepcopy


def main():
    input_file = f"{os.path.dirname(os.path.realpath(__file__))}/input.txt"
    lines = read_file(input_file)

    lights = parse_input(lines)

    print(part1(deepcopy(lights)))
    print(part2(deepcopy(lights)))


def parse_input(lines: List[str]):
    lights: dict[str, set] = dict()
    for line in lines:
        light, connections = line.split("-")
        connections = connections.split(",")

        current_light = lights.get(light, set())
        for connection in connections:
            current_light.add(connection)
            connected_light = lights.get(connection, set())
            connected_light.add(light)
            lights[connection] = connected_light

        lights[light] = current_light

    return lights


def part1(lights: dict[str, set]):
    while len(lights) != 1:
        lights_to_remove = set()
        for light, connections in lights.items():
            if len(connections) <= 2:
                lights_to_remove.add(light)

        for light_to_remove in lights_to_remove.copy():
            for connected_light in lights[light_to_remove]:
                lights[connected_light].remove(light_to_remove)
            del lights[light_to_remove]

    return list(lights.keys())[0]


def part2(lights: dict[str, set]):
    def path_from(lights: dict[str, set], start: str):
        queue = [(start, 0)]
        path = dict()
        while len(queue) != 0:
            current, steps = queue.pop(0)

            if current in path:
                continue
            path[current] = steps

            for neighbour in lights[current]:
                queue.append((neighbour, steps + 1))
        return path

    def estimated_position(
        lights: dict[str, set],
        start: str,
        references: dict[str, tuple[int, int]],
    ):
        path = path_from(lights, start)

        possible_coordinates = dict()
        for light_id, (x, y) in references.items():
            steps = path[light_id]
            coords = set()
            for i in range(steps + 1):
                coords.add((x + i, y + (steps - i)))
                coords.add((x + i, y - (steps - i)))
                coords.add((x - i, y + (steps - i)))
                coords.add((x - i, y - (steps - i)))

            for coord in coords:
                possible_coordinates[coord] = (
                    possible_coordinates.get(coord, 0) + 1
                )

        valid_options = [
            coord
            for coord in possible_coordinates
            if possible_coordinates[coord] == 3
        ]
        x = sum([x for (x, y) in valid_options]) // len(valid_options)
        y = sum([y for (x, y) in valid_options]) // len(valid_options)
        return (x, y)

    def coords_diff(first: tuple[int, int], second: tuple[int, int]):
        return second[0] - first[0], second[1] - first[1]

    source_coords = {
        "1": (47, 30),
        "2": (29, 59),
        "3": (56, 35),
    }

    size = int(len(lights) ** 0.5)
    corners = set()
    for light, connections in lights.items():
        if len(connections) <= 2:
            corners.add(light)

    corners = [
        (t, estimated_position(lights, t, source_coords)) for t in corners
    ]
    corners.sort(key=lambda corner: corner[1][1])
    top_left, top_right = sorted(corners[:2], key=lambda coord: coord[0])
    top_left_corner = path_from(lights, top_left[0])
    top_right_corner = path_from(lights, top_right[0])

    # steps = 2*row + (size-1)
    # row = (steps - (size - 1)) // 2
    grid = [[] for i in range(size)]
    for light_id in lights:
        combined_steps = top_left_corner[light_id] + top_right_corner[light_id]
        row = (combined_steps - (size - 1)) // 2
        grid[row].append(light_id)

    for i in range(size):
        grid[i].sort(key=lambda x: top_left_corner[x])

    coords = None
    for y, row in enumerate(grid):
        for x, char in enumerate(row):
            if char == "1":
                coords = (x, y)

    offset = coords_diff(coords, source_coords["1"])
    for y, row in enumerate(grid):
        for x, char in enumerate(row):
            if char == "2026":
                target_coords = (x + offset[0], y + offset[1])
                return target_coords
