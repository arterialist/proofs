"""A finite-state counter audit and a full-input comparison. Python 3.10+."""

from itertools import product

from which_remainder import COVER, draw, ticket_table


def audit_machines():
    # Enumerate all update maps and starting states, keeping full state output.
    total = 0
    for n in range(1, 6):
        for transition in product(range(n), repeat=n):
            for start in range(n):
                trajectory = [start]
                for _ in range(4 * n):
                    trajectory.append(transition[trajectory[-1]])
                anchor = trajectory[n-1]
                period = trajectory.index(anchor, n) - (n-1)
                assert 1 <= period <= n
                for offset in range(n-1, 2*n):
                    for gap in range(1, 2*n+1):
                        assert (trajectory[offset] == trajectory[offset+gap]) == (
                            gap % period == 0)
                total += 1
    assert total == 16739
    assert max(COVER) + 999 < 1 << 64
    print(total, "machines with start states checked. Cover fits at offset 999.")


def poly_eval(x, z, p=997):
    """Evaluate the base-p digits of x at z, with the least digit constant."""
    result, power = 0, 1
    while x:
        x, digit = divmod(x, p)
        result = (result + power * digit) % p
        power = (power * z) % p
    return result


def audit_full_input():
    p, size = 997, 1 << 16
    assert p**6 < 1 << 64 < p**7
    assert all(p % d for d in range(2, 32))
    # Each argument receives floor or ceil(size/p) equally likely indices.
    # Use the first six arguments receiving 66 each as roots of a monic
    # polynomial. Its representatives in [0,p) are the digits of one input.
    masses = [0] * p
    for i in range(size):
        masses[i * p // size] += 1
    roots = [z for z, w in enumerate(masses) if w == 66][:6]
    assert max(masses) == 66 and len(roots) == 6
    coeffs = [1]
    for z in roots:
        buf = [0] * (len(coeffs) + 1)
        for j, a in enumerate(coeffs):
            buf[j] -= z * a
            buf[j+1] += a
        coeffs = [a % p for a in buf]
    witness = sum(v * p**i for i, v in enumerate(coeffs))
    assert 0 < witness < 1 << 64
    misses = sum(poly_eval(witness, i * p // size) == 0 for i in range(size))
    assert misses == 396
    print(f"Full-input polynomial: {misses}/{size}. Witness vs 0: {witness}")


def audit_one_tick():
    table = ticket_table(1000)
    gap = 18405028076209187317
    assert gap + 999 < 1 << 64
    # Run each distinct counter rather than simulating 2**64 identical ticks.
    for period in table[0]:
        x = 0
        for i in range(4000):
            assert x == i % period
            x += 1
            if x == period:
                x = 0
    assert sum((999 + gap) % draw(table, i) == 999 % draw(table, i)
               for i in range(65536)) == 2921
    print("All 168 counters checked. Witness at offset 999: 2921/65536.")


if __name__ == "__main__":
    audit_machines()
    audit_full_input()
    audit_one_tick()
