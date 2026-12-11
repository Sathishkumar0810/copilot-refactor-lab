"""Utilities for sorting values and calculating the sum of squared numbers."""


def bubble_sort(items):
    """Return a sorted copy of an iterable using an optimized bubble sort.

    Args:
        items: An iterable of comparable values.

    Returns:
        A new list containing the values in ascending order.
    """
    result = list(items)
    item_count = len(result)
    end = item_count - 1

    while end > 0:
        last_swap = 0

        for index in range(end):
            if result[index] > result[index + 1]:
                result[index], result[index + 1] = result[index + 1], result[index]
                last_swap = index + 1

        if last_swap == 0:
            break

        end = last_swap - 1

    return result


def sum_of_squares(numbers):
    """Return the sum of the squares of the provided numbers.

    Args:
        numbers: An iterable of numbers.

    Returns:
        The sum of each number squared.
    """
    return sum(number * number for number in numbers)


def sort_and_sum_of_squares(items):
    """Return the sum of the squares of the sorted items.

    Args:
        items: An iterable of numbers.

    Returns:
        The sum of each sorted number squared.
    """
    sorted_items = bubble_sort(items)
    return sum_of_squares(sorted_items)