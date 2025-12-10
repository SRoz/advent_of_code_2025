#!/usr/bin/env python3
"""
Advent of Code 2025 - Day 1: Secret Entrance

A safe with a dial numbered 0-99. The dial starts at position 50.
Instructions are L (left/lower) or R (right/higher) followed by a distance.

Part 1: Count how many times the dial ends at position 0 after any rotation.
Part 2: Count how many times the dial points at 0 during any click (not just endings).
"""

import sys
from pathlib import Path


def parse_input(input_text: str) -> list[tuple[str, int]]:
    """Parse input into list of (direction, distance) tuples."""
    instructions = []
    for line in input_text.strip().split('\n'):
        line = line.strip()
        if line:
            direction = line[0]
            distance = int(line[1:])
            instructions.append((direction, distance))
    return instructions


def solve_part1(instructions: list[tuple[str, int]]) -> int:
    """
    Count how many times the dial ends at position 0 after any rotation.
    """
    position = 50
    count = 0

    for direction, distance in instructions:
        if direction == 'L':
            position = (position - distance) % 100
        else:  # R
            position = (position + distance) % 100

        if position == 0:
            count += 1

    return count


def solve_part2(instructions: list[tuple[str, int]]) -> int:
    """
    Count how many times any click causes the dial to point at 0.
    This includes crossings during rotations, not just final positions.
    """
    position = 50
    count = 0

    for direction, distance in instructions:
        if direction == 'L':
            # Moving left: count crossings from position to (position - distance)
            # Edge case: if starting at 0, don't count that initial 0
            crossings = (position - 1) // 100 - (position - distance - 1) // 100
            position = (position - distance) % 100
        else:  # R
            # Moving right: count how many times we wrap around through 0
            crossings = (position + distance) // 100
            position = (position + distance) % 100

        count += crossings

    return count


def main():
    if len(sys.argv) < 2:
        input_file = Path(__file__).parent / "input.txt"
    else:
        input_file = Path(sys.argv[1])

    if not input_file.exists():
        print(f"Error: Input file '{input_file}' not found.")
        print("Usage: python solution.py [input_file]")
        sys.exit(1)

    input_text = input_file.read_text()
    instructions = parse_input(input_text)

    part1_answer = solve_part1(instructions)
    print(f"Part 1: {part1_answer}")

    part2_answer = solve_part2(instructions)
    print(f"Part 2: {part2_answer}")


if __name__ == "__main__":
    main()
