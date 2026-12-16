"""Controlled scale comparison in generalized prime systems, Python 3.10+.

All product counts and the initial removal of a fitted straight line use
integers. Noise, correlations and the classification use floating point.
See scale-probe-design.md for the pre-run specification.
"""
from argparse import ArgumentParser
from itertools import accumulate
from math import fsum, gcd, isqrt, sqrt
from random import Random

PROBES = (7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61)
BATCHES = (32, 128, 512)
NOISE = (0.0, 0.5, 2.0)
ROUNDS = 24
X = 2**52
DEN = 2**24
STATES = ("ordinary", "removed", "root")
C30 = tuple(accumulate(int(gcd(n, 30) == 1) for n in range(30)))


def subsets(values):
    out = [1]
    for v in values:
        out += [v*u for u in out]
    return out


def coprime30(y):
    a, b = divmod(y, 30)
    return 8*a+C30[b]


def count_table(deleted, roots):
    """Include the fixed deletions 2,3,5 with three more specified here."""
    a, b, c = deleted
    ab, ac, bc, abc = a*b, a*c, b*c, a*b*c
    scales = tuple(v*DEN**2 for v in subsets(roots))

    def count(t_squared):
        # t_squared is the numerator after squaring the cutoff t, over DEN**2.
        total = 0
        for div in scales:
            y = isqrt(t_squared // div)
            total += (coprime30(y)
                      - coprime30(y//a) - coprime30(y//b) - coprime30(y//c)
                      + coprime30(y//ab) + coprime30(y//ac) + coprime30(y//bc)
                      - coprime30(y//abc))
        return total
    return count


def acquire(xs, count):
    square = [n*n for n in xs]
    # N(x), then N(px) and N(sqrt(p) x) for each probe.
    return [[count(f*s) for s in square]
            for f in (1, *(u for p in PROBES for u in (p*p, p)))]


def residual(xs, ys):
    """Least-squares residual after removing a constant and a linear term."""
    n = len(xs)
    sx, sy = sum(xs), sum(ys)
    xx = n*sum(x*x for x in xs)-sx*sx
    xy = n*sum(x*y for x, y in zip(xs, ys))-sx*sy
    assert xx > 0
    return [((n*y-sy)*xx - (n*x-sx)*xy)/(n*xx) for x, y in zip(xs, ys)]


def dot(a, b):
    return fsum(x*y for x, y in zip(a, b))


def normalize(a):
    length = sqrt(dot(a, a))
    if not length:
        raise ValueError("constant residual")
    return [x/length for x in a]


def predict(p, first, second):
    centers = ((1/p, 0), (-(p-1)/(2*p), 0), (1/p, (p+1)/(2*p)))
    return min(range(3), key=lambda i: (first-centers[i][0])**2+(second-centers[i][1])**2)


def infer(xs, counts, errors, noise):
    """Uses only the queried cutoff locations, count columns and added noise."""
    data = []
    for col, err in zip(counts, errors):
        y = residual(xs, col[:len(xs)])
        if noise:
            # The projection is linear. This avoids adding small noise to a huge integer.
            xnorm = [x/(DEN*X)-1 for x in xs]
            z = residual(xnorm, err[:len(xs)])
            y = [a+noise*b for a, b in zip(y, z)]
        data.append(normalize(y))
    pairs = [(dot(data[0], data[2*i+1]), dot(data[0], data[2*i+2]))
             for i in range(len(PROBES))]
    return [predict(p, a, b) for p, (a, b) in zip(PROBES, pairs)], pairs


def check_counts():
    """Independent exponent-vector enumeration in squared coordinate units."""
    cutoff = 160
    removed = {2, 3, 5, 11, 29, 59}
    roots = {7, 13, 19, 31}
    ps = [p for p in range(2, cutoff+1) if all(p % i for i in range(2, isqrt(p)+1))]
    products = [1]
    for p in ps:
        if p in removed:
            continue
        b = p if p in roots else p*p
        for x in list(products):
            x *= b
            while x <= cutoff**2:
                products.append(x)
                x *= b
    count = count_table(sorted(removed - {2, 3, 5}), sorted(roots))
    assert len(products) == len(set(products))
    tests = list(range(0, cutoff**2, 71)) + products
    for t in tests:
        assert count(t*DEN**2) == sum(v <= t for v in products)
        if t:
            assert count(t*DEN**2-1) == sum(v < t for v in products)
    print(f"independent count check through {cutoff} on and between squared cutoffs passed")


def experiment():
    systems, readings, disturbances = Random(81091), Random(99173), Random(71473)
    totals = {(n, sig): [[[0]*3 for _ in range(3)], 0] for n in BATCHES for sig in NOISE}
    for trial in range(ROUNDS):
        draw = systems.sample(PROBES, 7)
        deleted, roots = draw[:3], draw[3:]
        truth = [1 if p in deleted else 2 if p in roots else 0 for p in PROBES]
        xs = [readings.randrange(X*DEN, 2*X*DEN) for _ in range(max(BATCHES))]
        counts = acquire(xs, count_table(deleted, roots))
        errors = [[disturbances.gauss(0, 1) for _ in xs] for _ in counts]
        for (n, sig), rec in totals.items():
            guess, pairs = infer(xs[:n], counts, errors, sig)
            if trial == 0 and n == max(BATCHES) and sig == 0:
                print("trial 1: p, reference, fitted correlations at p and sqrt(p), decision")
                for p, y, (a, b), g in zip(PROBES, truth, pairs, guess):
                    print(f"{p:2d}  {STATES[y]:8s}  {a:+.4f}  {b:+.4f}  {STATES[g]}")
            for y, g in zip(truth, guess):
                rec[0][y][g] += 1
            rec[1] += int(guess == truth)
    print("cutoffs, noise SD, correct labels, complete lists, confusion (truth rows, ordinary/removed/root)")
    for (n, sig), (table, exact) in totals.items():
        correct = sum(table[i][i] for i in range(3))
        assert [sum(row) for row in table] == [ROUNDS*i for i in (8, 3, 4)]
        print(f"{n:3d}  {sig:3.1f}  {correct:3d}/{ROUNDS*len(PROBES)}  {exact:2d}/{ROUNDS}  {table}")


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--check-only", action="store_true")
    args = parser.parse_args()
    check_counts()
    if not args.check_only:
        experiment()
