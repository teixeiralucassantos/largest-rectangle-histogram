# largest-rectangle-histogram

The largest rectangle in a histogram, built entirely from scratch,
via a monotonic stack: finds the single largest rectangle that
fits entirely within a bar chart's silhouette, in O(n) time.

## Decisions worth knowing

- **A monotonic increasing stack of bar indices tracks, implicitly,
  each bar's nearest shorter neighbor on both sides.** When a new
  bar is shorter than the one on top of the stack, that taller bar
  can never extend any further right - its maximal rectangle is
  now fully determined, bounded on the right by the current
  position and on the left by whatever's left on the stack. This
  resolves every bar's maximal rectangle in a single O(n) pass,
  rather than scanning outward from each bar individually (which
  would cost O(n²)).
- **A sentinel bar of height 0 is appended to the end of the
  histogram.** Without it, any bars still on the stack when the
  real input ends would need a separate cleanup pass to resolve -
  the sentinel, being shorter than every real bar, naturally
  triggers that same resolution logic for everything still on the
  stack, so the same loop handles both the main scan and the
  final cleanup.
- **The width of a resolved rectangle is `i` if the stack becomes
  empty, or `i - stack[-1] - 1` otherwise** - the span from just
  after the new stack top (or from the very start, if nothing
  shorter remains) up to the current position. Everything in that
  span was at least as tall as the bar being resolved until this
  point, which is exactly the widest rectangle that bar's height
  could support.

## Usage

```python
from largest_rectangle_histogram import largest_rectangle_area

largest_rectangle_area([2, 1, 5, 6, 2, 3])  # 10
```

## Tests

`pytest` (9 tests) plus an end-to-end demo: the classic textbook
example with an ASCII visualization, a building-heights scenario, a
direct performance comparison against brute force on a 3000-bar
histogram (roughly 680x faster while agreeing on the exact area),
degenerate cases (flat histogram, a zero-height bar), and 300
random histograms matching a direct brute-force scan.

- `test_many_random_histograms_match_a_direct_brute_force_scan`
  and the demo's larger-scale version are the strongest available
  correctness checks - confirming the monotonic-stack shortcut
  never misses the true optimal rectangle, including ones spanning
  bars of very different heights.

## Known limitations

- Assumes every bar has width 1 and non-negative height; a
  histogram with varying bar widths would need a different (though
  related) approach.
- This finds only the single largest rectangle's area, not its
  specific position (which bars it spans) - reporting the actual
  boundaries would need minor bookkeeping added to the resolution
  step, but isn't provided here.
