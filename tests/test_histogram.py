import random

from largest_rectangle_histogram import largest_rectangle_area


def _brute_force(heights: list[int]) -> int:
    n = len(heights)
    max_area = 0
    for i in range(n):
        min_height = heights[i]
        for j in range(i, n):
            min_height = min(min_height, heights[j])
            max_area = max(max_area, min_height * (j - i + 1))
    return max_area


class TestLargestRectangleArea:
    def test_the_classic_leetcode_example(self):
        assert largest_rectangle_area([2, 1, 5, 6, 2, 3]) == 10

    def test_a_simple_two_bar_case(self):
        assert largest_rectangle_area([2, 4]) == 4

    def test_an_empty_histogram_has_zero_area(self):
        assert largest_rectangle_area([]) == 0

    def test_a_single_bar_is_its_own_rectangle(self):
        assert largest_rectangle_area([5]) == 5

    def test_a_flat_histogram_uses_the_full_width(self):
        assert largest_rectangle_area([1, 1, 1, 1]) == 4

    def test_a_histogram_of_all_zero_height_bars_has_zero_area(self):
        assert largest_rectangle_area([0, 0, 0]) == 0

    def test_a_decreasing_histogram(self):
        assert largest_rectangle_area([6, 5, 4, 3, 2, 1]) == 12

    def test_an_increasing_histogram(self):
        assert largest_rectangle_area([1, 2, 3, 4, 5, 6]) == 12


class TestRandomStressAgainstBruteForce:
    def test_many_random_histograms_match_a_direct_brute_force_scan(self):
        """The core correctness property: the monotonic-stack
        approach's area must match a brute-force reference that
        checks every possible contiguous range of bars directly
        (tracking the minimum height within each range as it
        expands) - the only way to be confident the stack-based
        shortcut never misses the true optimal rectangle, including
        ones that span bars of very different heights."""
        rng = random.Random(1)
        for _ in range(300):
            n = rng.randint(0, 12)
            heights = [rng.randint(0, 10) for _ in range(n)]
            assert largest_rectangle_area(heights) == _brute_force(heights)
