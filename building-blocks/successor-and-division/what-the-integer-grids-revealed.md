# What the integer grids revealed

**17 December 2026 · Numerical experiment with predictions [recorded in advance](https://github.com/arterialist/proofs/blob/e77a8569692f954a17dac79376f98e11c310f509/building-blocks/successor-and-division/a-spectrum-from-integer-lattice-counts.md).** We knew the first few zero locations and had seen two plane experiments. The [mathematical argument](the-same-zero-in-every-dimension.md) predicts a change of speed across dimensions. This run tests visibility on a finite interval. One of the six main targets failed.

## The simple result

In each dimension think of the index as the number of original cells covered by a new cell. We count all integer grids of that index after removing uniformly enlarged copies. At prime indices the count is as small as it can possibly be. To study the less obvious variation, we combine counts at several scales to cancel the smooth background. We then look for waves in the result, on a scale where every doubling of the index takes the same amount of space.

The first positive zeta zero has height about 14.134725. The test asked whether we could find its wave among the three most prominent peaks and recover that height to within 0.20 after multiplying the frequency by dimension. The following numbers come from the primary grid, 32 readings per unit of natural log index. Frequencies are in radians per unit.

| Dimension | Raw frequency | Multiply by dimension | Rank by size | Distinct matches in top ten | Target |
|---:|---:|---:|---:|---:|---:|
| 2 | 7.067049 | 14.134099 | 1 | 8 | at least 6 |
| 3 | 4.710855 | 14.132565 | 1 | 6 | at least 5 |
| 4 | 3.538894 | 14.155575 | 2 | **3** | **at least 4** |

All three first-wave tests passed. The fourth dimension had a larger peak at 21.07076 on the multiplied scale, near the second zero. The scale and smooth filter were chosen from the theory, so this experiment tests that quantitative prediction. It does not infer an unknown dimension from raw observations.

## Full primary score

The columns below are the top peaks in descending order. Each entry shows dimension times frequency, with the matched zero number in parentheses when the distance is at most 0.30. A dash indicates a miss. The first ten positive zero heights are in the search range $(8,50)$. The peak separation rule of 0.9 prevents two matches to a single ordinate.

| Rank | Two | Three | Four |
|---:|---:|---:|---:|
| 1 | 14.1341 (1) | 14.1326 (1) | 21.0708 (2) |
| 2 | 25.0131 (3) | 21.0539 (2) | 14.1556 (1) |
| 3 | 21.0155 (2) | 32.9131 (5) | 24.8321 (3) |
| 4 | 30.4495 (4) | 17.3493 — | 48.7560 — |
| 5 | 32.8855 (5) | 10.9572 — | 29.9863 — |
| 6 | 12.0141 — | 37.5749 (6) | 43.6878 — |
| 7 | 16.2571 — | 30.5753 (4) | 40.3682 — |
| 8 | 47.9983 (9) | 24.5422 — | 33.9255 — |
| 9 | 43.3503 (8) | 9.5490 — | 9.8788 — |
| 10 | 40.8806 (7) | 40.8330 (7) | 37.0058 — |

Doubling the sampling rate gave identical match counts and locations to the displayed precision. Shortening the log interval from $[4,18]$ to $[8,18]$ reduced the scores from 8, 6, 3 to 8, 3, 2 at both rates. This is consistent with the loss of resolution on the multiplied axis. A fixed range of log index covers a smaller span of log root as the dimension rises. Padding with zeros fills in a plotted line without extending that range. The estimates from a short measurement can contain interference, sidelobes and other transients. A theoretical pole is not a guarantee of a prominent local maximum.

## Exact part and numerical part

[The integer program](../../certificates/prime-birth/lattice_measure.cpp) starts with a sieve generated internally. For prime powers it uses the coefficient recurrence from the triangular count,
$$
 B_j(p^e)=B_{j-1}(p^e)+p^{j-1}B_j(p^{e-1}),\qquad
 A_d(p^e)=B_d(p^e)-{\bf1}_{e\ge d}B_d(p^{e-d}).
$$
Multiplicativity gives the remaining counts. Each count is checked for equality with the prime lower bound against the sieve classification for **all** indices from 1 to 65,659,969 in all three dimensions, treating one separately. This is an internal consistency check. A [separate check](../../certificates/prime-birth/verify_lattice_counts.py) using diagonal tuples and subtraction of all scaled copies matched 1,200 counts through index 400. For 72 of those counts, indices 1 through 24 in all three dimensions, we also enumerated the actual triangular matrices and checked their greatest common divisors. A direct expansion over subsets checked all 415 recorded readings at indices at most 400.

We accumulate arbitrary-precision integer sums of powers of the index weighted by the counts. Expanding the polynomial kernel at requested endpoints gives $S_d(M)$ exactly. No zero list, zeta constant or prime table enters. Floating point chooses the rounded observation indices for the log grid, then reappears only for normalization and spectrum analysis. Some neighboring requested observations round to the same small integer. The separate power samples use exact integer indices throughout.

[The 11,287 records](../../certificates/prime-birth/lattice_profiles.csv) include 897 requested log readings per dimension and these additional samples of the sparse criterion. The latter are kept as exact integers before dividing by $m^{d^3}$. The Fourier test above uses only the log readings.

| Dimension | All roots from one through | Largest power index |
|---:|---:|---:|
| 2 | 8,103 | 65,658,609 |
| 3 | 403 | 65,450,827 |
| 4 | 90 | 65,610,000 |

This shows the cost of a direct experiment on the sparse sequence. Ninety observations in four dimensions reach virtually the full index limit. No finite table tests an eventual inequality for every exponent.

## Reproduce

Run from `certificates/prime-birth` using a C++17 compiler with 128-bit integers, a 64-bit unsigned long, GMP and gmpxx, Python 3, NumPy and mpmath. Provide include and library paths for GMP if installed outside the compiler search path.

```sh
c++ -O3 -std=c++17 lattice_measure.cpp -lgmpxx -lgmp -o /tmp/grids
/tmp/grids > /tmp/lattice_profiles.csv
cmp /tmp/lattice_profiles.csv lattice_profiles.csv
python3 verify_lattice_counts.py /tmp/grids
python3 read_lattice_spectrum.py > /tmp/lattice_peaks.csv
diff -u lattice_peaks.csv /tmp/lattice_peaks.csv
python3 score_lattice_peaks.py
```

[Extraction](../../certificates/prime-birth/read_lattice_spectrum.py) uses the [same peak finder](../../certificates/prime-birth/find_remainder_peaks.py) for both rates, both intervals and all three dimensions. The [peak table](../../certificates/prime-birth/lattice_peaks.csv) is frozen before [comparison with the zeros](../../certificates/prime-birth/score_lattice_peaks.py). Floating point libraries can give slightly different last digits. Two full integer runs gave byte-identical tables on the test machine.
