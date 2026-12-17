"""Check constants in zero-spacings-and-the-power-of-bends.md by exact arithmetic."""
from fractions import Fraction as F
from math import comb, factorial


def spline(n, x):
    # n-fold convolution of the indicator of [-1/2,1/2], from finite differences.
    return sum(
        F((-1) ** j * comb(n, j), factorial(n - 1))
        * max(F(0), x + F(n, 2) - j) ** (n - 1)
        for j in range(n + 1)
    )


def laurent(power, j):
    if abs(j) > power:
        return 0
    return (-1 if j % 2 else 1) * comb(2 * power, power + j)


def verify():
    # K is the fourth convolution. It is even, so K*K gives the two overlaps.
    assert spline(4, 0) == F(2, 3)
    a, b = 10, 3
    d, e = a * a + b * b, a * b
    i0, i1 = spline(8, 0), spline(8, 1)
    assert (i0, i1) == (F(151, 315), F(397, 1680))
    A = d * i0 + 2 * e * i1
    assert A == F(83701, 1260)
    b_j = [d * laurent(4, j) + e * (laurent(4, j - 1) + laurent(4, j + 1))
           for j in range(6)]
    assert b_j[0] + 2 * sum(b_j[1:]) == 0
    for power in (2, 4, 6):
        assert sum(j**power * x for j, x in enumerate(b_j)) == 0
    line = [j**7 * b_j[j] for j in range(1, 6)]
    assert line == [-3164, 144896, -4374, -2146304, 2343750]
    margin = abs(line[-1]) - sum(map(abs, line[:-1]))
    assert margin == 45012 > 0
    print(f"K*K at 0 and 1 = {i0}, {i1}")
    print(f"A = {A}")
    print(f"Mellin coefficients on Re s=1, before phases = {line}")
    print(f"dominance margin = {margin}")


if __name__ == "__main__":
    verify()
