"""Analysis: expand the modular form eta(z)^2 * eta(11z)^2 as a series in q.

As a product, the form is q * prod_{n>=1} (1 - q^n)^2 * (1 - q^(11n))^2.
"""


def q_expansion(limit: int) -> list[int]:
    """Coefficients of q^0, q^1, ..., q^limit."""
    series = [0] * (limit + 1)
    if limit >= 1:
        series[1] = 1  # the leading factor q
    for n in range(1, limit + 1):
        for step in (n, n, 11 * n, 11 * n):
            # Multiply by (1 - q^step) in place, highest power first.
            for k in range(limit, step - 1, -1):
                series[k] -= series[k - step]
    return series


def _pretty(series: list[int]) -> str:
    superscripts = str.maketrans("0123456789", "⁰¹²³⁴⁵⁶⁷⁸⁹")
    out = ""
    for n, c in enumerate(series):
        if c == 0:
            continue
        sign = ("−" if c < 0 else "") if not out else (" − " if c < 0 else " + ")
        size = "" if abs(c) == 1 else str(abs(c))
        out += sign + size + "q" + ("" if n == 1 else str(n).translate(superscripts))
    return out


def travel(p: int) -> tuple[int, list[str]]:
    """Return the coefficient of q^p, with the working."""
    series = q_expansion(p)
    return series[p], [
        "Start with  q · ∏ (1 − qⁿ)² (1 − q¹¹ⁿ)²",
        f"Multiply out:  {_pretty(series)} + …",
        f"Read off the number in front of q^{p}:  {series[p]}",
    ]
