"""Graph theory: a network with two stations.

Modulo 11 there are exactly two supersingular elliptic curves (up to
isomorphism over the algebraic closure), with j-invariants 0 and 1728 = 1.
Join them by their p-isogenies and count the edges: the resulting 2x2 matrix
has eigenvalues p + 1 and a_p.

The neighbours of a curve j0 are the roots X of the classical modular
polynomial Phi_p(X, j0). We find that polynomial from its power sums, which
are integer polynomials in j, using the q-expansion of the j-function.
"""

LEVEL = 11
STATIONS = (0, 1728)  # j-invariants; modulo 11 these are 0 and 1


def _multiply(a: list[int], b: list[int], size: int) -> list[int]:
    out = [0] * size
    for i, x in enumerate(a[:size]):
        if x:
            for k in range(min(len(b), size - i)):
                out[i + k] += x * b[k]
    return out


def _q_times_j(size: int) -> list[int]:
    """Coefficients of q * j(q) = E4^3 / prod (1 - q^n)^24."""
    e4 = [1] + [
        240 * sum(d**3 for d in range(1, n + 1) if n % d == 0) for n in range(1, size)
    ]
    out = _multiply(_multiply(e4, e4, size), e4, size)
    for n in range(1, size):
        for _ in range(24):
            for k in range(n, size):  # divide by (1 - q^n) in place
                out[k] += out[k - n]
    return out


def modular_polynomial_at(p: int, j_values: tuple[int, ...]) -> list[list[int]]:
    """Phi_p(X, j0) for each j0, as integer coefficients, highest power first."""
    degree = p + 1
    top = p * degree
    base = _q_times_j(top + 1)
    # powers[d][i] is the coefficient of q^(i - d) in j^d.
    powers = [[1] + [0] * top]
    for _ in range(top):
        powers.append(_multiply(powers[-1], base, top + 1))

    sums: list[list[int]] = [[] for _ in j_values]
    for m in range(1, degree + 1):
        # polar[d] is the coefficient of q^(-d) in the m-th power sum.
        polar = [0] * (p * m + 1)
        for d in range(m + 1):
            polar[p * d] += powers[m][m - d]
        for d in range(m // p + 1):
            polar[d] += p * powers[m][m - p * d]
        # Rewrite as a polynomial in j by removing the worst pole each time.
        totals = [0] * len(j_values)
        for d in range(p * m, -1, -1):
            c = polar[d]
            if c:
                for i in range(d + 1):
                    polar[d - i] -= c * powers[d][i]
                totals = [t + c * j**d for t, j in zip(totals, j_values)]
        for found, total in zip(sums, totals):
            found.append(total)

    polynomials = []
    for s in sums:  # Newton's identities: power sums -> coefficients
        coeffs = [1]
        for k in range(1, degree + 1):
            total = sum(coeffs[k - i] * s[i - 1] for i in range(1, k + 1))
            quotient, remainder = divmod(-total, k)
            if remainder:
                raise ArithmeticError("Newton's identities gave a non-integer")
            coeffs.append(quotient)
        polynomials.append(coeffs)
    return polynomials


def _multiplicity(coeffs: list[int], root: int) -> int:
    """How many times root is a root of the polynomial modulo 11."""
    count = 0
    while len(coeffs) > 1:
        quotient, carry = [], 0
        for c in coeffs:
            carry = (carry * root + c) % LEVEL
            quotient.append(carry)
        if quotient.pop():
            break
        coeffs = quotient
        count += 1
    return count


def edge_matrix(p: int) -> list[list[int]]:
    """Entry [i][k] counts the p-isogenies from station i to station k."""
    if p == LEVEL:
        raise ValueError("this network needs a prime other than 11")
    matrix = [
        [_multiplicity(poly, j % LEVEL) for j in STATIONS]
        for poly in modular_polynomial_at(p, STATIONS)
    ]
    if any(sum(row) != p + 1 for row in matrix):
        raise ArithmeticError("every station should have p + 1 outgoing edges")
    return matrix


def travel(p: int) -> tuple[int, list[str]]:
    """Return the eigenvalue that is not p + 1, with the working."""
    (a, b), (c, d) = edge_matrix(p)
    a_p = a + d - (p + 1)
    return a_p, [
        f"From station A:  {a} edges back to A, {b} to B",
        f"From station B:  {c} edges to A, {d} back to B",
        f"{p + 1} edges leave each station, so one eigenvalue is {p + 1}",
        f"The eigenvalues add up to the diagonal, {a} + {d} = {a + d}",
        f"So the other one is  {a + d} − {p + 1} = {a_p}",
    ]
