"""Numerical checks for the midpoint-polygon article.

The pseudo-random seed makes the output reproducible.
"""

from __future__ import annotations

import random
from collections.abc import Sequence

Point = tuple[float, float]


def midpoint_polygon(points: Sequence[Point]) -> list[Point]:
    """Return the cyclic polygon whose vertices are consecutive midpoints."""
    return [
        ((x0 + x1) / 2, (y0 + y1) / 2)
        for (x0, y0), (x1, y1) in zip(points, points[1:] + points[:1])
    ]


def centroid(points: Sequence[Point]) -> Point:
    """Return the arithmetic centroid of an ordered polygon."""
    n = len(points)
    return tuple(sum(point[k] for point in points) / n for k in (0, 1))  # type: ignore[return-value]


def signed_area(points: Sequence[Point]) -> float:
    """Return the signed shoelace area."""
    doubled = sum(
        x0 * y1 - x1 * y0
        for (x0, y0), (x1, y1) in zip(points, points[1:] + points[:1])
    )
    return doubled / 2


def main() -> None:
    random.seed(20260725)
    maximum_error = 0.0
    for number_of_vertices in range(3, 9):
        for _ in range(4):
            polygon = [
                (random.uniform(-4, 4), random.uniform(-4, 4))
                for _ in range(number_of_vertices)
            ]
            before = centroid(polygon)
            after = centroid(midpoint_polygon(polygon))
            maximum_error = max(
                maximum_error,
                abs(before[0] - after[0]),
                abs(before[1] - after[1]),
            )

    triangle = [(0.0, 0.0), (4.0, 0.0), (1.0, 3.0)]
    ratio = abs(signed_area(midpoint_polygon(triangle)) / signed_area(triangle))

    print("24 polígonos verificados")
    print(f"error máximo del baricentro: {maximum_error:.3e}")
    print(f"razón de áreas triangular: {ratio:.12f}")

    assert maximum_error < 1e-12
    assert abs(ratio - 0.25) < 1e-12


if __name__ == "__main__":
    main()
