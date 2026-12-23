"""Three ways to find a repeated number, with a step counter.

Run: python find_repeat.py
"""

import random
from functools import cmp_to_key


def compare_every_pair(numbers):
    steps = 0
    for i in range(len(numbers)):
        for j in range(i + 1, len(numbers)):
            steps += 1
            if numbers[i] == numbers[j]:
                return True, steps
    return False, steps


def sort_then_check(numbers):
    steps = 0

    def compare(a, b):
        nonlocal steps
        steps += 1
        return a - b

    ordered = sorted(numbers, key=cmp_to_key(compare))
    for x, y in zip(ordered, ordered[1:]):
        steps += 1
        if x == y:
            return True, steps
    return False, steps


def remember_in_a_set(numbers):
    seen = set()
    steps = 0
    for x in numbers:
        steps += 1
        if x in seen:
            return True, steps
        seen.add(x)
    return False, steps


def worst_case_list(size=1000):
    """Different numbers in random order, so no method can stop early."""
    numbers = list(range(size))
    random.Random(7).shuffle(numbers)
    return numbers


if __name__ == "__main__":
    numbers = worst_case_list()
    for method in (compare_every_pair, sort_then_check, remember_in_a_set):
        found, steps = method(numbers)
        print(f"{method.__name__:20} found={found}  steps={steps:,}")
