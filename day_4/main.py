import os
from lib.helpers import read_file
from typing import List
from math import ceil
import re


def main():
    input_file = f"{os.path.dirname(os.path.realpath(__file__))}/input.txt"
    barcodes = read_file(input_file)

    print(part1(barcodes))
    print(part2(barcodes))


def build_regex(instruction: str):
    regex = "^"
    for char in instruction:
        if char == "?":
            regex += "[roygbv?]"
        else:
            regex += f"[{char}?]"
    regex += "$"
    return regex

def part1(barcodes: List[str]):
    result = 0
    for barcode in barcodes:
        length = 1
        while True:
            instruction = barcode[:length]
            chunks = [barcode[i: i + length] for i in range(0, len(barcode), length)]
            if len(chunks[-1]) != length:
                chunks[-1] = chunks[-1] + "?" * (length - len(chunks[-1]))

            valid_print = True
            for chunk in chunks[1:]:
                regex = build_regex(instruction)
                if not re.match(rf"{regex}", chunk):
                    valid_print = False

                new_instruction = ""
                for i in range(length):
                    new_instruction += instruction[i] if instruction[i] != "?" else chunk[i]
                instruction = new_instruction

            if valid_print:
                result += length
                break
            else:
                length += 1

    return result

        

def part2(barcodes: List[str]):
    result = 0
    length = 1
    barcode = "".join(barcodes)

    while True:
        instruction = barcode[:length]
        chunks = [barcode[i: i + length] for i in range(0, len(barcode), length)]
        if len(chunks[-1]) != length:
            chunks[-1] = chunks[-1] + "?" * (length - len(chunks[-1]))

        valid_print = True
        for chunk in chunks[1:]:
            regex = build_regex(instruction)
            if not re.match(rf"{regex}", chunk):
                valid_print = False
                break

            new_instruction = ""
            for i in range(length):
                new_instruction += instruction[i] if instruction[i] != "?" else chunk[i]
            instruction = new_instruction

        if valid_print:
            result += length
            break
        else:
            length += 1

    return result
