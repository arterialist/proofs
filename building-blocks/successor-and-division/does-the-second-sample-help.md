# Does the second sample help?

**17 December 2026 · A prospective comparison on 256 new simulated views.** The one-bit reader uses a time shift close to $\log n$. A clock can only move by whole ticks, so there are usually two nearby shifts. Combining them reduced the squared score error by **29.0%** on the prespecified hard cases. It improved this group on every one of the 256 new trials.

## Why look between ticks?

In [the scalar test](what-one-projection-recovered.md), one direct trial in 64 missed a prime through 128. In [the one-bit test](the-one-bit-projection-experiment.md), one trial in 128 using the repeat rule missed a prime through 128. Both missed 109. The relevant delay lies about 38,431.522 ticks into these traces. Its expected feature gets divided almost evenly between ticks 38,431 and 38,432. At the nearer position the height factor is about .493, down from .667 for a perfect alignment. Correcting for this smaller factor amplifies the noise.

We made a [new plan](https://github.com/arterialist/proofs/blob/61d7dfcada23e9cc134264d791b6d4fd612e31d7/building-blocks/successor-and-division/when-the-echo-falls-between-samples.md) before generating 256 fresh views. All methods receive **exactly the same bits** in a trial.

| Method | What changes |
| --- | --- |
| A | Original nearest tick only |
| B | Combine the bracketing ticks, weighting by their expected heights |
| C | Also allow for the correlation between the two estimates |
| D | Use C with all available overlap and a correction for the known smooth background |

The first three use 73,817 bend comparisons at each queried lag. D uses all possible such comparisons given the length of the file. The approximate weights for C are based on the overlap between adjacent bends in the small-step limit. They need not be optimal. The [plan](when-the-echo-falls-between-samples.md) gives the formulas.

## The prospective score

Use the sum of squared deviations from the target $\Lambda(n)/\log n$. It is 1 on primes, $1/k$ on the $k$th power of a prime and zero otherwise. Score the 189 integers from 129 to 1,024 whose delays miss the nearest tick by at least 0.4 tick. This is a test of a group chosen by the grid alone.

| Method | Hard group | Other 707 in the range | 109 separately |
| --- | ---: | ---: | ---: |
| A | 2,501.125 | 6,158.601 | 4.049 |
| B | 1,776.273 | 5,924.679 | 2.936 |
| C | 1,773.311 | 5,749.867 | 2.927 |
| D | 1,688.325 | 5,467.582 | 2.719 |

The primary comparison was B against A in the first column. The improvement was much smaller for B in the other 707 cases, about 3.8%. At 109 alone B beat A in 143 of 256 trials. The two original misses do not prove that clock placement caused either individual error.

## Successful full classifications

Each entry gives the number of perfect traces out of 256 for the **direct rule / repeat rule**. Both decisions are fixed in advance. In particular, the repeat rule sets aside all higher powers of declared primes before applying its lower threshold.

| Method | Through 128 | Through 256 | Through 512 | Through 1,024 |
| --- | ---: | ---: | ---: | ---: |
| A | 194 / 255 | 89 / 250 | 3 / 153 | 0 / 1 |
| B | 216 / 256 | 113 / 253 | 4 / 206 | 0 / 10 |
| C | 217 / 256 | 116 / 255 | 6 / 212 | 0 / 12 |
| D | 233 / 256 | 158 / 256 | 14 / 219 | 0 / 6 |

Method D has the smallest squared error in all three groups and the most perfect trials through 512, yet C had more perfect repeat-rule trials through 1,024. Shifting the scores can help avoid misses while causing extra false alarms. Through 1,024, D made 701 false positives and 121 misses using repeats. C made 532 and 182. There is no single best procedure for all these aims.

## Reproduce

The [comparison script](../../certificates/prime-birth/compare_echo_readings.py) uses the [earlier synthesis](../../certificates/prime-birth/one_projection.py). The fixed and full-overlap comparisons count agreements by Fourier products, rounding to integer sums after checking the discrepancy is below $10^{-7}$. Every 32nd trial is also checked against direct decoding of the packed bits for method A, and against literal sign comparisons at seven lags for method D. The [full results](../../certificates/prime-birth/echo_trials.csv) and [first trace scores](../../certificates/prime-birth/echo_example.csv) are included. Use the same [zeros file](https://www-users.cse.umn.edu/~odlyzko/zeta_tables/zeros1.gz), NumPy 2.4.6 and SciPy 1.17.1.

~~~sh
python3 certificates/prime-birth/compare_echo_readings.py /tmp/zeros1.gz \
  --example /tmp/first.csv > /tmp/scores.csv
cmp /tmp/first.csv certificates/prime-birth/echo_example.csv
cmp /tmp/scores.csv certificates/prime-birth/echo_trials.csv
~~~

All three simulation programs were rerun. The six CSVs and the packed first record matched byte for byte in the same environment. Floating-point reconstructions elsewhere could vary. A better reading of this signal is evidence for respecting the overlap of the measurement windows. A benefit on a different kind of signal requires a separate test.
