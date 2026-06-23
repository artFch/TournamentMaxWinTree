"""Tests confirming the Python port behaves identically to the original C tree."""

from tournament_max_win import INT_MIN, Create, DeleteRoundWinner


def tournament_sort(array):
    """Reproduce main.c's sorting loop: repeatedly extract the max via the tree."""
    count = len(array)
    root = Create(count, list(array))
    result = []
    while root.key != INT_MIN:
        result.append(root.key)
        DeleteRoundWinner(root, root)
    return result


def test_original_array_descending_order():
    array = [844, 585, 219, 238, 87, 310, 737, 295, 512, 325,
             466, 651, 921, 511, 657, 128, 422, 92, 790, 492]
    expected = [921, 844, 790, 737, 657, 651, 585, 512, 511, 492,
                466, 422, 325, 310, 295, 238, 219, 128, 92, 87]
    assert tournament_sort(array) == expected


def test_power_of_two_array():
    array = [17, 4, 1, 5, 3, 10, 14, 6]
    assert tournament_sort(array) == sorted(array, reverse=True)


def test_largest_is_first():
    array = [844, 585, 219, 238, 87, 310, 737, 295, 512, 325,
             466, 651, 921, 511, 657, 128, 422, 92, 790, 492]
    assert tournament_sort(array)[0] == max(array)


def test_various_sizes_match_reverse_sorted():
    for n in range(2, 130):
        array = [(i * 37 + 11) % 1000 for i in range(n)]
        assert tournament_sort(array) == sorted(array, reverse=True)


def test_sequential_large_array():
    array = list(range(1, 10001))
    assert tournament_sort(array) == sorted(array, reverse=True)
