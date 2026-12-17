# Pergunta feita ao GitHub Copilot: como implementar uma pesquisa binária em Python?

try:
    from collections.abc import Sequence
except ImportError:
    from typing import Sequence


def binary_search(values: Sequence[int], target: int) -> int:
    """Return the index of target in a sorted sequence, or -1 if it is absent."""
    low = 0
    high = len(values) - 1

    while low <= high:
        middle = (low + high) // 2
        value = values[middle]

        if value == target:
            return middle
        if value < target:
            low = middle + 1
        else:
            high = middle - 1

    return -1


if __name__ == "__main__":
    numbers = [2, 5, 8, 12, 16, 23, 38]
    print(binary_search(numbers, 16))  # 4
    print(binary_search(numbers, 7))   # -1