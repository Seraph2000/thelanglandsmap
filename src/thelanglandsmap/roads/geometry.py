"""Geometry: count the points on y^2 + y = x^3 - x^2 - 10x - 20 modulo p."""


def affine_points(p: int) -> list[tuple[int, int]]:
    """All solutions (x, y) modulo p, found by trying every pair."""
    return [
        (x, y)
        for x in range(p)
        for y in range(p)
        if (y * y + y - (x**3 - x * x - 10 * x - 20)) % p == 0
    ]


def travel(p: int) -> tuple[int, list[str]]:
    """Return a_p = (p + 1) - (number of points), with the working."""
    points = affine_points(p)
    total = len(points) + 1  # the extra one is the point at infinity
    a_p = p + 1 - total
    return a_p, [
        f"Solutions mod {p}:  " + " ".join(f"({x},{y})" for x, y in points),
        f"Add the point at infinity:  {len(points)} + 1 = {total} points",
        f"A 'typical' curve would have {p} + 1 = {p + 1}",
        f"The difference:  {p + 1} − {total} = {a_p}",
    ]
