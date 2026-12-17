#!/usr/bin/env python3
"""Finite checks in why-positive-probabilities-cost-extra-time.md.

Requires python-flint 0.9.0, with assertions enabled. The elementary contour
bounds are in the note. No statement about zeros above height 200 is used.
"""

from flint import acb, acb_series, arb, ctx

ctx.prec = 160
T = 200


def rectangles():
    # Cover real parts [-1/2,3/2] at height T by touching intervals.
    # All midpoints and radii are exact binary fractions.
    lower = arb(10000)
    for j in range(512):
        part = arb((j+0.5)/256-0.5, 1/512)
        assert part.contains(j/256-0.5)
        assert part.contains((j+1)/256-0.5)
        value = abs(acb(part, T).zeta())
        assert value > 1
        lower = min(lower, value.lower())
    print("Horizontal zeta lower bound:", lower)


def zeros():
    number = int(arb(T).zeta_nzeros().unique_fmpz())
    assert number == 79
    latest = arb(0)
    pairs = []
    for j in range(1, number+1):
        rho = acb.zeta_zero(j)
        assert rho.real == arb(0.5)
        assert latest < rho.imag < T
        latest = rho.imag
        deriv = acb_series([rho, 1], prec=2).zeta()[1]
        assert abs(deriv) > 0
        s = 1-rho
        pairs.append((s, s.gamma()*(1+s).zeta()/(rho*deriv)))
    print("Pairs of simple zeros:", number)
    return pairs


def estimate(x, pairs):
    a = arb(x)
    residues = [(v*acb(a)**(-s)).real for s, v in pairs]
    main = 2*arb(2).zeta()/a
    result = main-2*sum(residues)
    high = arb(T)
    error = 1000*(a.sqrt()*(-high).exp() + a**(-arb(1.5)))
    print("Argument:", x)
    print("Real pole:", main)
    print("First pair:", -2*residues[0])
    print("Other pairs:", -2*sum(residues[1:]))
    print("Sum before contour error:", result)
    print("Contour error bound:", error)
    return result+arb(0, error.upper())


def main():
    rectangles()
    pairs = zeros()
    a, b = 349*10**17, 351*10**17
    fa, fb = estimate(a, pairs), estimate(b, pairs)
    assert fa < arb("9.34974e-20") and fb > arb("9.37169e-20")
    bound = 2*(fb-fa)/(b-a)
    assert bound > arb("2.195e-39")
    print("Lower bound expression with interval errors:", bound)
    # Also verify the negative value used in the first version.
    assert estimate(10**22, pairs) < arb("-2e-22")


if __name__ == "__main__":
    main()
