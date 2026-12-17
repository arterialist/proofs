#!/usr/bin/env python3
"""Two-dimensional frequency certificate for the delay-bound spectrum.

Use python-flint 0.9.0 and Python 3.10+ with assertions enabled. Only a
finite difference box is tested. No global independence is assumed.
"""

from flint import acb, acb_series, arb, ctx

H1, H2 = 2048, 7


def frequency(j):
    rho = acb.zeta_zero(j)
    assert rho.real == arb(0.5)
    s = 1-rho
    derivative = acb_series([rho, 1], prec=2).zeta()[1]
    assert abs(derivative) > 0
    b = (1-acb(2)**(-s))*s.gamma()*(1+s).zeta()/(rho*derivative)
    print("Ordinate", j, rho.imag, "absolute coefficient", abs(b))
    return rho.imag, b


def main():
    ctx.prec = 160
    g1, b1 = frequency(1)
    g2, b2 = frequency(2)
    # By conjugation (m,n) and (-m,-n) have the same test.
    ctx.prec = 96
    minimum = arb(1000)
    count = 0
    for m in range(H1):
        for n in range(1 if m == 0 else 1-H2, H2):
            if (m, n) in ((1, 0), (0, 1)):
                continue
            d = m*g1+n*g2
            assert abs(d) > 0
            value = abs(acb(arb(0.5), d).zeta())
            assert value > 0, (m, n, d, value)
            count += 1
            minimum = min(minimum, value.lower())
    assert count == ((2*H1-1)*(2*H2-1)-1)//2-2
    print("Other differences up to sign:", count)
    print("Smallest zeta modulus lower bound:", minimum)
    ctx.prec = 160
    result = 4*(abs(b1)*(arb.pi()/(H1+1)).cos()+abs(b2)*(arb.pi()/(H2+1)).cos())
    print("Lower bound from the tensor product:", result)
    assert result > arb("1.860014e-10")


if __name__ == "__main__":
    main()
