"""Finite error bars for reconstructing prime-power steps from optimal counters.

No optimization over all machines is performed. We enclose its value using
proved inequalities in the accompanying draft. The only transcendental input
is a rigorous interval for natural log, from a positive rational series.
Python 3.10+ only. No third-party packages.
"""

from array import array
from bisect import bisect_right
from fractions import Fraction as F
from functools import cache
from math import isqrt

SCALE = 10**18
GRID = 1 << 12
TERMS = 20
LOG2_ERROR = TERMS + 1


def grid_value(j):
    """Round down log(j/GRID) on [1,2], with an error < LOG2_ERROR units."""
    assert GRID <= j <= 2 * GRID
    # z = (j-GRID)/(j+GRID) is in [0,1/3].
    # Sum 2*z**k/k over odd k by rounding each term down.
    # The remaining tail is < 1 unit by the asserted geometric bound.
    assert 2 * SCALE * 9 < 8 * (2*TERMS+1) * 3**(2*TERMS+1)
    return sum(2 * SCALE * (j-GRID)**k // (k * (j+GRID)**k)
               for k in range(1, 2*TERMS, 2))


LOGS = [grid_value(j) for j in range(GRID, 2*GRID+1)]


def log_lower(n):
    """Lower bound for SCALE * log(n), error < log_error(n) integer units."""
    h = n.bit_length()-1
    j, a = divmod(GRID*n, 1 << h)
    d = j << h
    # n = 2**h * (j/GRID) * (1+a/d), 0 <= a/d < 1/GRID.
    # x - x^2/2 <= log(1+x); retain also x^3/3 - x^4/4.
    t = a*(12*d**3 - 6*a*d*d + 4*a*a*d - 3*a**3)
    return h*LOGS[-1] + LOGS[j-GRID] + SCALE*t // (12*d**4)


def log_error(n):
    return n.bit_length()*LOG2_ERROR + 2 + SCALE // (5*GRID**5)


def logs(n):
    x = log_lower(n)
    return F(x, SCALE), F(x+log_error(n), SCALE)


def prime_list(n):
    sieve = bytearray(b"\x01")*(n+1)
    for p in range(2, isqrt(n)+1):
        if sieve[p]:
            sieve[p*p::p] = bytes((n-p*p)//p+1)
    return array("I", (i for i in range(2, n+1) if sieve[i]))


class Bank:
    def __init__(self, n):
        self.n = n
        self.ps = prime_list(n)
        self.err = log_error(n)
        self.prefix = [0]
        total = 0
        copies, extra = 0, 0
        for p in self.ps:
            value = log_lower(p)
            total += value
            self.prefix.append(total)
            q = p
            while q <= n // p:
                extra += value
                copies += 1
                q *= p
        self.h_lo = F(total+extra, SCALE)
        self.h_hi = self.h_lo + F((copies + len(self.ps))*self.err, SCALE)

    def weight(self, k):
        start = bisect_right(self.ps, self.n//k)
        size = len(self.ps) - start
        w = self.prefix[-1] - self.prefix[start]
        return F(w, SCALE), F(w + self.err*size, SCALE)

    @cache
    def groups(self, t, den):
        """Partition p>N/t in log widths <= 1/den and record integer bounds."""
        lo = bisect_right(self.ps, self.n//t)
        ps, s = self.ps, self.prefix
        n = len(ps)-lo
        mean = (s[-1]-s[lo])//n
        var_sum = 0
        diffs = []
        i = lo
        while i < len(ps):
            # The ratio between any two elements is <= 1 + 1/den.
            j = bisect_right(ps, ps[i]+ps[i]//den, lo=i)
            size = j-i
            avg = (s[j]-s[i])//size
            gap = max(0, abs(avg-mean)-self.err-1)
            var_sum += size*gap*gap
            # Pair smallest with largest, etc. Ignore the middle if odd.
            mid = size//2
            spread = s[j] - s[j-mid] - (s[i+mid]-s[i]) - mid*self.err
            diffs.append((size, max(0, spread)))
            i = j
        assert var_sum > 0
        width = logs(t)[1]
        dev = F(1, n) + F((mean+self.err+1)*SCALE, var_sum)*width
        return width, dev, diffs

    def check_rounding(self, t, den, margin):
        """Margin is a lower bound on both r and 1-r in both mixtures."""
        width, dev, diffs = self.groups(t, den)
        if margin <= dev:
            return F(0)
        # Round each available tilt down to avoid adding many unrelated
        # denominators to the same Fraction.
        spare = (margin-dev)*SCALE//1
        res = sum(max(0, spare - (SCALE+size-1)//size)*spread
                  for size, spread in diffs)
        return F(res, SCALE**2)/width

    def k_power_factors(self, k):
        for p in self.ps:
            if p > k:
                return
            q = p
            while q <= k:
                yield q, p
                q *= p

    def point(self, k, alpha, den):
        """Return certified intervals for v and its offset from one step."""
        assert 2 <= k and (k+1)**3 <= self.n and self.n > 2*k
        z = self.n*alpha
        eps = F(1, den)
        w_lo, w_hi = self.weight(k+1)
        b_lo = b_hi = defect = F(0)
        for q, p in self.k_power_factors(k):
            lo, hi = logs(p)
            b_lo += lo
            b_hi += hi
            slack = z - self.weight(q)[1]
            if slack <= 0:
                return None
            defect += 2*hi/slack
        # r0=(z-b-eps)/w; r1=(z-H+w-eps)/w. The last is the smaller.
        margin = min((z-self.h_hi+w_lo-eps)/w_hi, 1-(z-b_lo-eps)/w_lo)
        if margin <= 0:
            return None
        ratio = self.check_rounding(k+1, den, margin)
        if ratio < 1:
            return None
        # -eps <= v(H-b) - (z-b) <= defect*C. C <= b+eps.
        error = max(eps, defect*(b_hi+eps))
        v_lo = (z-b_hi-eps)/(self.h_hi-b_lo)
        v_hi = (z-b_lo+defect*(b_hi+eps))/(self.h_lo-b_hi)
        assert 0 < v_lo < v_hi < 1
        return (k, z, v_lo, v_hi, error, den, ratio, defect)


def estimate_h(a, u, b, v):
    return a + (1-u)*(b-a)/(v-u)


def log_jump(large, z, v, old_z, u):
    return (z-v*large)/(1-v) - (old_z-u*large)/(1-u)


def possible_gain(lo, hi, k):
    """Prove every value exp(x), lo<=x<=hi, rounds to the same integer."""
    assert lo <= hi
    for g in range(1, k+1):
        if logs(2*g-1)[1]-logs(2)[0] < lo and hi < logs(2*g+1)[0]-logs(2)[1]:
            return g
    return None


def decode(intervals):
    """Uses only budgets and probability intervals. No sieve or lcm input."""
    (_, a, u0, u1), (_, b, v0, v1), *targets = intervals
    assert a < b and u1 < v0
    # The extrapolated value at probability one increases with the first
    # probability and decreases with the second one.
    lo = estimate_h(a, u0, b, v1)
    hi = estimate_h(a, u1, b, v0)
    assert b < lo < hi
    prev = low = high = F(0)
    result = []
    for k, z, left, right in targets:
        assert 0 <= high < left < right < 1 and prev < z < lo
        small = log_jump(hi, z, right, prev, low)
        large = log_jump(lo, z, left, prev, high)
        result.append((possible_gain(small, large, k), small, large))
        prev, low, high = z, left, right
    return result


def propagation(bank, points, delta):
    # This bound applies without knowing which of the gains 1,...,k occurs.
    # tau = v(H-b) - (z-b) lies in [-eps,+defect*(b+eps)].
    def errors(pt):
        k, z, lo, hi, _, den, _, defect = pt
        eps = F(1, den)
        b = sum(logs(p)[1] for _, p in bank.k_power_factors(k))
        return eps + delta*bank.h_hi, defect*(b+eps) + delta*bank.h_hi

    a, b, *targets = points
    left_a, right_a = errors(a)
    left_b, right_b = errors(b)
    gap = b[2] - a[3] - 2*delta
    ca, cb = 1-a[2]+delta, 1-b[2]+delta
    assert gap > 0
    h_down = (cb*left_a + ca*right_b)/gap
    h_up = (cb*right_a + ca*left_b)/gap
    upper = lower = odds = F(0)
    rows = []
    for pt in targets:
        k, z, lo, hi, _, den, ratio, _ = pt
        down, up = errors(pt)
        v = hi+delta
        assert lo-delta > 0 and v < 1
        change = v/(1-v) - odds
        err_lo = up/(1-v) + lower + change*h_up
        err_hi = down/(1-v) + upper + change*h_down
        lower, upper = down/(1-v), up/(1-v)
        odds = (lo-delta)/(1-lo+delta)
        # Gain in [1,k]. Nearest-integer test in the worst case g=k.
        ok = (err_lo < logs(2*k)[0]-logs(2*k-1)[1] and
              err_hi < logs(2*k+1)[0]-logs(2*k)[1])
        rows.append((k, err_lo, err_hi, ok))
    return rows


# Parameters chosen to give inexpensive interval certificates. A target
# (k,h,d) means alpha=1-1/k+h/(100*k*(k+1)), bin width at most 1/d.
TARGETS = (
    (2, 5, 30000), (3, 20, 10000), (4, 20, 5000), (5, 20, 3000),
    (6, 5, 2300), (7, 25, 1300), (8, 15, 1100), (9, 20, 750),
    (10, 5, 700), (11, 25, 450), (12, 5, 450), (13, 30, 275),
)


def run():
    from math import lcm

    size = 1 << 24
    bank = Bank(size)
    assert len(bank.ps) == 1077871
    params = [(2, F(52, 100), 25000), (2, F(64, 100), 4000)]
    params += [(k, 1-F(1, k)+F(h, 100*k*(k+1)), den) for k,h,den in TARGETS]
    points = [bank.point(*params_i) for params_i in params]
    assert all(pt is not None for pt in points)
    assert all(pt[6] > 1 for pt in points)
    delta = F(1, 1 << 40)
    reports = [(k,z,lo-delta,hi+delta) for k,z,lo,hi,*_ in points]
    decoded = decode(reports)
    bounds = propagation(bank, points, delta)
    print("k  certified log interval  gain  all possible integers through k safe?")
    for (g, l, u), (k, down, up, ok) in zip(decoded, bounds, strict=True):
        print(f"{k:2} [{float(l): .7f}, {float(u): .7f}]", g, ok)

        if k <= 12:
            assert g == lcm(*range(1, k+1))//lcm(*range(1, k))
            assert ok == (k <= 11)
        else:
            assert k == 13 and g is None and not ok
    print("Gains through 12 determined. First unresolved gain in this test: 13.")


if __name__ == "__main__":
    run()
