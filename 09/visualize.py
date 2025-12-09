"""Generate a visual of the input."""

import sys
import drawsvg as draw

points: list[tuple[int, int]] = []
max_bound = 2

for line in sys.stdin:
    x, y = map(int, line.strip().split(","))
    max_bound = max(max_bound, x + 2, y + 2)
    points.append((x, y))

d = draw.Drawing(
    1000, 1000, origin="top-left", viewBox=f"0 0 {max_bound} {max_bound}"
)
d.append(draw.Rectangle(0, 0, max_bound, max_bound, fill="#000000"))

for i, (x1, y1) in enumerate(points):
    x2, y2 = points[(i + 1) % len(points)]
    sx, mx = min(x1, x2), max(x1, x2)
    sy, my = min(y1, y2), max(y1, y2)

    d.append(
        draw.Rectangle(
            sx,
            sy,
            max(mx - sx + 1, max_bound / 1000),
            max(my - sy + 1, max_bound / 1000),
            fill="green",
        )
    )

for i, (x1, y1) in enumerate(points):
    d.append(
        draw.Rectangle(
            x1,
            y1,
            max(1, max_bound / 1000),
            max(1, max_bound / 1000),
            fill="red",
        )
    )

if len(sys.argv) == 1:
    d.save_svg("visualization.svg")
else:
    d.save_svg(sys.argv[1])
