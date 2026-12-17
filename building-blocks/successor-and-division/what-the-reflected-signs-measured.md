# What the reflected signs measured

**17 December 2026 · Synthetic results.** The real zeta frequencies gave the smaller statistic in **24 out of 24** matched tests, exceeding our advance target of 20. The effect survived using only about one in seven signs in 22 of the 24 comparisons. The sparse readings at that rate also had large numerical errors.

### What was being compared?

In one trial, add up 100,000 rotations viewed along a single random direction. Keep just the up/down signs of the bends. Compare each piece of the recording with itself in reverse, repeat after moving the center by half a tick, and measure how the combined score varies across centers. See [the definition](reflecting-a-one-bit-recording.md#1-the-observable). For the control we keep the same random draws and move every frequency to a random point within its original band. This preserves coarse counts while changing detailed positions.

The [plan published before running the test](https://github.com/arterialist/proofs/blob/c8558c240af905917b4d06718064406509fe07b0/building-blocks/successor-and-division/a-test-of-reflected-signs.md) specified the main comparison at resolution 4096 and length multiplier 1. Full zeta scores there ranged from 123.95 to 130.29. Control scores ranged from 164.45 to 179.09. Even the ranges were separate. The inputs are synthetic signals. We did not classify previously unseen laws of physics.

### Resolution and length matter

The first two score columns are means over 24 directions. The next two are the [limiting prediction](zero-spacings-and-the-power-of-bends.md) after the sign correction, and the [finite-grid prediction](a-test-of-reflected-signs.md) using the actual 100,000 frequencies. The latter retains the two leading pairings. The three error columns give mean absolute deviations of the individual trials from the corresponding predictions. For controls we use the finite prediction with each trial's own scrambled frequencies.

| Resolution | Length | Zeta | Control | Limit | Finite | Zeta error vs limit | Zeta error vs finite | Control error vs finite | Zeta smaller out of 24 |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 256 | 0.5 | 93.60 | 122.64 | 107.71 | 96.66 | 14.65 | 7.11 | 14.02 | 24 |
| 256 | 1.0 | 125.74 | 164.34 | 124.31 | 128.77 | 7.71 | 8.81 | 16.91 | 24 |
| 256 | 2.0 | 207.20 | 251.48 | 179.67 | 212.79 | 27.53 | 15.17 | 19.97 | 24 |
| 256 | 4.0 | 376.30 | 418.97 | 307.00 | 386.93 | 69.31 | 27.14 | 27.04 | 24 |
| 1024 | 0.5 | 99.57 | 131.31 | 107.71 | 98.99 | 8.14 | 2.52 | 5.87 | 24 |
| 1024 | 1.0 | 127.26 | 170.39 | 124.31 | 127.37 | 3.59 | 2.82 | 6.46 | 24 |
| 1024 | 2.0 | 203.95 | 251.69 | 179.67 | 205.00 | 24.27 | 4.61 | 9.30 | 24 |
| 1024 | 4.0 | 366.67 | 419.04 | 307.00 | 368.65 | 59.67 | 10.04 | 14.45 | 24 |
| 4096 | 0.5 | 100.56 | 132.50 | 107.71 | 100.73 | 7.14 | 0.90 | 2.53 | 24 |
| 4096 | 1.0 | 127.06 | 171.68 | 124.31 | 126.90 | 2.78 | 1.31 | 3.40 | 24 |
| 4096 | 2.0 | 200.60 | 251.20 | 179.67 | 200.64 | 20.92 | 2.28 | 4.85 | 24 |
| 4096 | 4.0 | 357.67 | 411.25 | 307.00 | 357.50 | 50.68 | 3.85 | 6.14 | 24 |

The variants reuse directions and data. The table has 24 matched trials per setting, not 288 independent tests. Its strongest warning is the long-window result. At resolution 4096 and length 4 the full scores average 357.67. The conjectural limit is 307.00, over 50 units away. The finite prediction is 357.50. A reader of these short records can measure a genuine spectral feature while giving a misleading impression of the limit. The measurements do not decide pair correlation.

### Cost of reading fewer bits

At the main setting the full grid used 272,559 signs. We selected the [four independent lists of sites](how-many-bits-to-test-zero-statistics.md) in advance of inspecting each trace, sharing signs where they overlapped. The two rates use the same underlying uniform draws. The table shows average **distinct** readings, with deviations relative to the corresponding full score.

| Mask probability | Bits read | Fraction | Mean zeta score | Mean control score | Zeta absolute deviation | Control absolute deviation | Negative scores | Zeta smaller |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| $p=N^{-1/4}/2$ | 38,002 | 13.94% | 128.68 | 175.19 | 26.48 | 25.51 | 0/48 | 22/24 |
| $4p$ | 128,495 | 47.14% | 129.04 | 174.38 | 2.95 | 3.79 | 0/48 | 24/24 |

The sparse estimate is unbiased over masks at fixed input. This does not force small errors in individual readings. At the lower rate even the zeta scores ranged from 31.06 to 194.15. The experiment used a dense simulation to emulate scheduled reads, with the schedule known at the reader. It did not measure hardware costs.

### Reproducing the test

The [program](../../certificates/prime-birth/reflect_signs.py) uses [the original input check and control generator](../../certificates/prime-birth/one_projection.py). It takes the second difference of each sinusoid algebraically, omitting a positive common scale. A Taylor expansion about the nearest Fourier bin through degree 16 then synthesizes both the bends and the finite correlations. The largest direct-sum discrepancy at the checked sites, divided by the greater of one and the largest absolute value of that series, was below $1.90\cdot10^{-11}$.

All mirror positions can be evaluated using convolutions. The full convolution at twice the center counts all pairs reflected there. Subtract the two corners where the points are too far apart. In each triangular corner, the diagonal is immediate. Each strict pair first splits into opposite halves in exactly one dyadic interval. A convolution of those halves counts all such pairs at once. The resulting work on $m$ grid sites is $O(m\log^2 m)$, with $O(m)$ temporary storage. We checked all centers of nine small examples in three orientations each, and five positions in every convolution on the large runs against direct integer products.

Using NumPy 2.4.6 and SciPy 1.17.1 with assertions enabled, the [576 rows](../../certificates/prime-birth/reflection_trials.csv) reproduced byte for byte in a second run. Floating-point ties may depend on platform. Supply [Odlyzko's compressed file](https://www-users.cse.umn.edu/~odlyzko/zeta_tables/zeros1.gz).

~~~sh
python3 certificates/prime-birth/verify_pair_weights.py
python3 certificates/prime-birth/reflect_signs.py /tmp/zeros1.gz > /tmp/reflection.csv
cmp /tmp/reflection.csv certificates/prime-birth/reflection_trials.csv
~~~
