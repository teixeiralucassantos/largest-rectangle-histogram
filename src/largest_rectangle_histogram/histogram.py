"""The largest rectangle in a histogram, built from scratch, via a
monotonic stack: for each bar, the widest rectangle it could anchor
(as the shortest bar in that rectangle) extends exactly as far left
and right as neighboring bars stay at least as tall - a monotonic
increasing stack of bar indices is what finds each bar's nearest
shorter neighbor on both sides in a single O(n) pass, rather than
scanning outward from every bar individually (which would be
O(n^2))."""

from __future__ import annotations

__all__ = ["largest_rectangle_area"]


def largest_rectangle_area(heights: list[int]) -> int:
    """The area of the largest rectangle that fits entirely within
    the histogram described by `heights` (bars of width 1 each)."""
    # A sentinel bar of height 0 is appended so that every real bar
    # still on the stack at the end gets properly resolved by the
    # same loop logic, without needing a separate cleanup pass
    # after the main scan finishes.
    extended_heights = heights + [0]
    stack: list[int] = []  # indices of bars with increasing heights
    max_area = 0

    for i, height in enumerate(extended_heights):
        while stack and extended_heights[stack[-1]] > height:
            bar_height = extended_heights[stack.pop()]
            # The rectangle using `bar_height` as its height
            # extends from just after the new stack top (or from
            # index 0, if the stack is now empty) up to the current
            # position - everything in that range was taller than
            # or equal to `bar_height` until this point, which is
            # exactly what makes it the widest rectangle this bar
            # height could support.
            width = i if not stack else i - stack[-1] - 1
            max_area = max(max_area, bar_height * width)
        stack.append(i)

    return max_area
