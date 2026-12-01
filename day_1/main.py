import os
from lib.helpers import read_file
from typing import List


def main():
    input_file = f"{os.path.dirname(os.path.realpath(__file__))}/input.txt"
    lines = read_file(input_file)

    items = [int(line) for line in lines]

    print(part1(items))
    print(part2(items))

def mult(items: List[int]):
    result = 1
    for item in items:
        result *= item
    return result

def part1(items: List[int]):
    occurences = dict()
    for item in items:
        occurences[item] = occurences.get(item, 0) + 1

    sorted_items = sorted(occurences, key=lambda x: occurences[x], reverse=True)
    return mult(sorted_items[:3])

def part2(items: List[int]):
    occurences = dict()
    for item in items:
        occurences[item] = occurences.get(item, 0) + 1

    sorted_items = sorted(occurences, key=lambda x: occurences[x])
    return mult(sorted_items[:3])
