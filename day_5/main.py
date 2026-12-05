import os
from lib.helpers import read_file
from typing import List
from math import ceil


def main():
    input_file = f"{os.path.dirname(os.path.realpath(__file__))}/input.txt"
    lines = read_file(input_file)

    buttons = lines[0].split(" ")

    print(part1(buttons))
    print(part2(buttons))


def part1(buttons: List[str]):
    stack = [("0", 3)]
    seen = set()
    result = 0
    while len(stack) > 0:
        current, clicks_left = stack.pop()

        if clicks_left < 0:
            continue

        key = current
        if key not in seen:
            result += int(current)
        seen.add(key)

        for button in buttons:
            button = button[1:-1]
            new_output = current

            if button == "bksp":
                new_output = int(new_output) // 10
            elif button == "oct":
                new_output = "{0:o}".format(int(new_output))
            elif "->" in button:
                replace, to = button.split("->")
                new_output = new_output.replace(replace, to)
            elif "/" in button:
                new_output = int(new_output) // int(button[1:])
            elif "*" in button:
                new_output = int(new_output) * int(button[1:]) 
            else:
                new_output = new_output + button if new_output != "0" else button

            new_output = str(new_output)

            stack.append((new_output, clicks_left - 1))
    
    return result


def part2(buttons: List[str]):
    stack = ["0"]
    seen = set()
    result = 0
    while len(stack) > 0:
        current = stack.pop()

        key = current
        if key in seen or len(key) > 4:
            continue
        seen.add(key)
        result += int(key)

        for button in buttons:
            button = button[1:-1]
            new_output = current

            if button == "bksp":
                new_output = int(new_output) // 10
            elif button == "oct":
                new_output = "{0:o}".format(int(new_output))
            elif "->" in button:
                replace, to = button.split("->")
                new_output = new_output.replace(replace, to)
            elif "/" in button:
                new_output = int(new_output) // int(button[1:])
            elif "*" in button:
                new_output = int(new_output) * int(button[1:]) 
            else:
                new_output = new_output + button if new_output != "0" else button

            stack.append(str(new_output))

    return result
