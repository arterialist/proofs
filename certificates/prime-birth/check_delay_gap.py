#!/usr/bin/env python3
"""Finite contour checks in why-positive-probabilities-cost-extra-time.md.

Requires python-flint 0.9.0, with assertions enabled. RH and analytic bounds
on the two vertical lines are explained separately in the note.
"""

from flint import acb, acb_series, arb, ctx

ctx.prec = 160
T = 200
X = arb(10)**22


def rectangles():
    # Cover real parts [-1/2,4/5] at height T by touching intervals.
    # All midpoints and radii here are exact binary fractions.
    lower = arb(10000)
    for j in range(333):
        part = arb((j+0.5)/256-0.5, 1/512)
        assert part.contains(j/256-0.5)
        assert part.contains((j+1)/256-0.5)
        value = abs(acb(part, T).zeta())
        assert value > 2
        lower = min(lower, value.lower())
    print("Horizontal zeta lower bound:", lower)


def main():
    assert 561**11 * 8**7 < 10**40
    rectangles()
    number = int(arb(T).zeta_nzeros().unique_fmpz())
    assert number == 79
    latest = arb(0)
    residues = []
    for j in range(1, number+1):
        rho = acb.zeta_zero(j)
        assert rho.real == arb(0.5)
        assert latest < rho.imag < T
        latest = rho.imag
        deriv = acb_series([rho, 1], prec=2).zeta()[1]
        assert abs(deriv) > 0
        s = 1-rho
        residues.append((s.gamma()*(1+s).zeta()*acb(X)**(-s)/(rho*deriv)).real)
    main_term = 2*arb(2).zeta()/X
    answer = main_term-2*sum(residues)
    print("Pairs of simple zeros:", number)
    print("Real pole:", main_term)
    print("First pair:", -2*residues[0])
    print("Other pairs:", -2*sum(residues[1:]))
    print("Sum before contour error:", answer)
    # Bounds from the paper, including a deliberately loose left tail.
    high = arb(T)
    left = 10**10*100*(high**2)*(-high).exp()
    horizontal = 1000*(-high).exp()
    right = 1000*X**(-arb(1.5))
    assert left+horizontal+right < arb("2e-30")
    assert answer+left+horizontal+right < arb("-2e-22")
    print("Certified upper limit at 10^22: -2e-22")


if __name__ == "__main__":
    main()
