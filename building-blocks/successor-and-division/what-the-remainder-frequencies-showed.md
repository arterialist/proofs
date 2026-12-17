# What the remainder frequencies showed

**17 December 2026 · Finite results.** We set the [first test](https://github.com/arterialist/proofs/commit/98b91afc) before computing the gap frequencies, then set the [plane test](https://github.com/arterialist/proofs/commit/9c211909) after seeing the first result. We already knew the early heights of the zeta zeros. The [transform calculation](from-forbidden-remainders-to-waves.md) explains the predictions. No zero heights enter the construction of these traces or the search for peaks. We use them to score the results.

## One change of rule slowed the wave by a third

Take a square grid. Choose a repeating subgrid of given cell area measured in original cells. First forbid any square larger than one from dividing its vertical spacing. Then change that one rule to forbid cubes. In both experiments we count the permitted grids and remove a known smooth background. The strongest wave slowed from **7.06552** to **4.70779** radians per unit of log area. The measured ratio was **0.666305** against a prediction of $2/3$ with tolerance 0.015. At twice the sampling rate the ratio was 0.666160.

In a different experiment, we just counted how many remainders are allowed at each prime for two numbers a given gap apart. Both types of measurement revealed several of the same frequencies. The remainders have strong extra features that could be mistaken for new frequencies.

## What the detector saw

The log interval is 4 through 18. We took the ten highest separated peaks in the prescribed range after multiplying the angular frequency by two for the gap and square tests and three for the cube test. We required a distance of at most 0.20 to a known height, except for cubes where it was 0.25. A match can be used only once. This is a descriptive test of known signals. There is no independence assumption or statistical significance estimate.

| Test | First peak after multiplying | Matches at 32 per unit | At 64 per unit | Minimum target at 32 |
|---|---:|---:|---:|---:|
| Gaps divisible by five | 14.10956 | 7 | 7 | 6 |
| All gaps | 14.12183 | 8 | 8 | diagnostic |
| Square rule | 14.13103 | 9 | 9 | 8 |
| Cube rule | 14.12336 | 8 | 9 | 6 |

The first-peak target was 14.134725 within 0.12 for restricted gaps and within 0.15 for both plane rules. Each passed. Here are all the primary peaks including misses, with the matching positive zero number in parentheses.

| Rank | Multiples of five | All gaps | Square rule | Cube rule |
|---:|---:|---:|---:|---:|
| 1 | 14.110 (1) | 14.122 (1) | 14.131 (1) | 14.123 (1) |
| 2 | 21.055 (2) | 21.037 (2) | 21.025 (2) | 21.008 (2) |
| 3 | 24.979 (3) | 24.995 (3) | 32.931 (5) | 25.044 (3) |
| 4 | 9.057 — | 9.081 — | 37.592 (6) | 30.515 (4) |
| 5 | 32.925 (5) | 32.904 (5) | 25.001 (3) | 32.706 (5) |
| 6 | 43.310 (8) | 30.465 (4) | 30.437 (4) | 49.899 (10) |
| 7 | 11.784 — | 37.564 (6) | 48.041 (9) | 37.625 (6) |
| 8 | 30.446 (4) | 40.792 (7) | 40.933 (7) | 40.994 (7) |
| 9 | 37.543 (6) | 47.949 (9) | 43.295 (8) | 17.451 — |
| 10 | 27.280 — | 11.885 — | 16.251 — | 10.925 — |

Among zero numbers one through ten the respective missing sets were $\{7,9,10\}$, $\{8,10\}$, $\{10\}$ and $\{8,9\}$. Doubling the rate added number eight for the cube rule. Full values at both rates are in the [gap](../../certificates/prime-birth/remainder_peaks.csv) and [plane and all-gap](../../certificates/prime-birth/grid_peaks.csv) tables.

### Controls and failures

The constant control has the same average density of weights as the restricted gaps. At $10k$ the average of the nonconstant weight is $8C_2/3$ times the product of $1+1/(p(p-2))$ over primes other than two and five. This follows by averaging the positive divisor expansion, with summable majorant after division by the divisor. The product cancels the factors of $C_2$ except the factor $15/16$ at five, giving $5/2$. Replacing every weight at a multiple of ten by $5/2$ and subtracting its own background left just **0.552%** of the maximum amplitude in the tested band, 0.553% at the higher rate.

We compared the three unmatched locations in the first experiment. The numbers below are the largest amplitudes within radius 0.20 divided by the largest in the same radius around 14.135, at the primary rate.

| Test | Near 9.057 | Near 11.784 | Near 27.280 |
|---|---:|---:|---:|
| Multiples of five | 0.30543 | 0.21453 | 0.14421 |
| All gaps | 0.29054 | 0.05783 | 0.02568 |
| Square | 0.00313 | 0.02634 | 0.00642 |
| Cube | 0.00431 | 0.12760 | 0.08737 |

The square rule had smaller ratios in all three intervals, exceeding the target of two. Removing the divisibility condition changes the whole signal by the exact dilation formula in [Section 2](from-forbidden-remainders-to-waves.md#2-removing-a-possible-cancellation). The factors $1+p^{-1-s}$ in that calculation suggest checking the neighborhoods of odd multiples of $2\pi/\log p$ on the doubled axis. For two and five these include 9.065, 27.194 and 11.712. This is a **post hoc** observation. Those factor zeros lie on the boundary $\Re s=-1$ of the stated product argument. The comparison does not establish isolated poles there or identify the cause of each peak.

The scaled restricted signal has root mean square 4.239, 3.085, 1.965 and 1.088 on $[4,8)$, $[8,12)$, $[12,16)$ and $[16,18]$. At twice the rate the values were 4.244, 3.080, 1.955 and 1.086. Even after the predicted scaling there is substantial finite variation.

## Independent arithmetic checks

* The [first signal generator](../../certificates/prime-birth/remainder_frequencies.py) evaluates both the direct weighted kernel and a sum grouped by divisors. The largest difference after magnification was $4.346\times10^{-7}$ over 897 readings. The [other generator](../../certificates/prime-birth/grid_frequencies.py) checked the two grid formulas by enumerating the allowed triangular matrices up through 512. The largest absolute discrepancy of the unnormalized sums at the checked endpoints was $2.22\times10^{-15}$.
* A [fixed point program](../../certificates/prime-birth/check_remainder_moments.cpp) separately evaluated 40 readings, ten per signal, including the largest index. With stride $l=1,2,10$ as appropriate, $n=\lfloor x\rfloor$, $b=\lceil\log_2\lfloor n/l\rfloor\rceil$ and $k=\lfloor n/(lc)\rfloor$, it accumulates the integer parts of $2^{96-bj} c^j \sum_{a=1}^k a^j$ divided by the weight denominator for $0\le j\le3$. Each summand before division is bounded by $k 2^{96}$ because $kc\le2^b$. The total is below $2^{127}$ by the harmonic series estimate and $n\le2^{26}$.
* The [high-precision comparison](../../certificates/prime-birth/check_remainder_moments.py) recomputes the twin prime constant using log zeta with small primes removed and combines the four moments at 95 decimal digits. For the fixed point truncation alone, bounding each discarded fraction by one and using the absolute coefficients gives a maximum bound of $1.21\times10^{-13}$ after scaling. The largest discrepancies against the recorded traces were $1.43\times10^{-9}$ for the multiples, $4.79\times10^{-10}$ for all gaps, $1.48\times10^{-9}$ for squares and $1.62\times10^{-9}$ for cubes. This is a numerical cross-check, without a formal error bound on the entire floating point pipeline.

## Reproduce

From `certificates/prime-birth` with Python 3, NumPy, Numba, mpmath and a C++17 compiler with 64-bit long and 128-bit integer support, run the following. The peak finders and checks use the adjacent committed tables. Compare local outputs first. Different platforms may change the last digits.

```sh
python3 remainder_frequencies.py > /tmp/remainder_trace.csv
python3 grid_frequencies.py > /tmp/grid_profiles.csv
diff -u remainder_trace.csv /tmp/remainder_trace.csv
diff -u grid_profiles.csv /tmp/grid_profiles.csv
python3 find_remainder_peaks.py > /tmp/remainder_peaks.csv
python3 find_grid_peaks.py > /tmp/grid_peaks.csv
diff -u remainder_peaks.csv /tmp/remainder_peaks.csv
diff -u grid_peaks.csv /tmp/grid_peaks.csv
python3 score_remainders.py
c++ -O3 -std=c++17 check_remainder_moments.cpp -o /tmp/moments
python3 check_remainder_moments.py /tmp/moments
```

[Gap readings](../../certificates/prime-birth/remainder_trace.csv) · [Grid readings](../../certificates/prime-birth/grid_profiles.csv) · [Peak finder](../../certificates/prime-birth/find_remainder_peaks.py) · [Other profiles](../../certificates/prime-birth/find_grid_peaks.py) · [Scoring](../../certificates/prime-birth/score_remainders.py)
