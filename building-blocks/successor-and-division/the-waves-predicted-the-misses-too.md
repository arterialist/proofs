# The waves predicted the misses too

**17 December 2026 · Computational results.** [Recorded test](https://github.com/arterialist/proofs/commit/4805fefa) · [Proposed infinite formula](an-exact-expansion-of-the-grid-count.md) · [Original integer readings](what-the-integer-grids-revealed.md)

## What changed

We initially expected at least four of the ten main peaks of the four-dimensional count to land near different zeta zeros. Only three did. This test asked a more demanding question. Could the known zero locations predict the **actual values of the count** and even reproduce its misleading peaks?

Using the first 100 positive zero heights, their negative partners and a smooth correction computed independently of the grid readings, the calculation reproduced **all 30 peak locations in their original order** on the discrete frequency grid across dimensions two, three and four. In four dimensions it recovered the same three successful matches and the same seven misses, with the first zero coming in second. The original target still failed. A short measurement can merge and displace real waves and generate additional peaks. Its ten largest local maxima are poor substitutes for a decomposition of the signal.

## Relative errors

The quantity being reconstructed is $S_d(M)/M^{d^2+1/(2d)}$, a small signed difference after removing the smooth trend, not the much larger unfiltered number of lattices. Each entry below is the Euclidean norm of the prediction error divided by the norm of the measured values. For each dimension, the left number omits the real residues and the right includes those through exponent $-12$. The 897 log readings use the actual rounded indices in predicting phases. No amplitude, phase or background constant was fitted.

| Positive zeros | 2D waves only | 2D corrected | 3D waves only | 3D corrected | 4D waves only | 4D corrected |
|---:|---:|---:|---:|---:|---:|---:|
| 3 | .37926 | .07300 | .05030 | .04401 | .24210 | .24208 |
| 10 | .37478 | .008659 | .02346 | .002518 | .03764 | .03763 |
| 30 | .37458 | .001514 | .02332 | 9.85e-5 | .001014 | 3.55e-4 |
| 100 | .37456 | **1.09e-4** | .02332 | **1.14e-6** | .000950 | **5.36e-7** |
| 300 | .37456 | 7.58e-6 | .02332 | 1.19e-8 | .000950 | 3.94e-10 |

The three 100-wave errors were below the .01 target. The real correction matters. Even with 300 positive zeros the wave-only estimate in two dimensions misses by about 37% on this interval. Its leading omitted term after scaling is $-3.5 M^{-5/4}$.

The sparse test uses all recorded powers $M=m^d\ge2$, giving 8,102, 402 and 89 readings respectively. It includes small indices outside the log test.

| Positive zeros | 2D waves only | 2D corrected | 3D waves only | 3D corrected | 4D waves only | 4D corrected |
|---:|---:|---:|---:|---:|---:|---:|
| 3 | .17094 | .07271 | .05231 | .03871 | .19596 | .19595 |
| 10 | .15609 | .01006 | .03401 | .002032 | .03202 | .03157 |
| 30 | .15588 | .001769 | .03393 | 9.64e-5 | .003401 | 3.08e-4 |
| 100 | .15588 | 1.16e-4 | .03393 | 1.12e-6 | .003381 | 5.64e-7 |
| 300 | .15588 | 8.70e-6 | .03393 | 1.30e-8 | .003381 | 4.50e-10 |

## Predicting the shortfalls

Here are the predicted four-dimensional frequencies, multiplied by four as in the original experiment, using 100 positive zeros.

| Position in group | 1 | 2 | 3 | 4 | 5 |
|---:|---:|---:|---:|---:|---:|
| First five | 21.07076 | 14.15557 | 24.83208 | 48.75605 | 29.98626 |
| Next five | 43.68777 | 40.36824 | 33.92552 | 9.87884 | 37.00575 |

Every entry is in the same FFT bin as the [measured value](../../certificates/prime-birth/lattice_peaks.csv), well inside the prescribed 0.06 tolerance. This is agreement on a finite search grid, not pointwise equality of continuous Fourier transforms. On a longer interval the 100-wave model gives these counts of distinct matches within 0.30 among the strongest ten.

| Log interval | Two dimensions | Three | Four |
|---|---:|---:|---:|
| 4 to 18 | 8 | 6 | 3 |
| 4 to 32 | 8 | 8 | 9 |
| 4 to 60 | 9 | 8 | 9 |

The last entry exceeded the target of six. These two long rows were originally diagnostic extrapolations. A [separate inversion](far-beyond-the-last-grid.md) checks the fourth dimension without supplying any zeros to the count calculation.

## Reproduction and limits

The [reconstruction](../../certificates/prime-birth/rebuild_lattice_signal.py) uses python-flint 0.9.0 at 176 bits to isolate 300 consecutive positive zeros, check nonvanishing of their first derivatives and compute the residues. It checks relative precision above 90 bits for each coefficient before converting to ordinary floating point for the finite superposition. In [the coefficient table](../../certificates/prime-birth/lattice_waves.csv), positive term numbers are positive zero indices, while nonpositive term numbers enumerate real residues within each dimension. A complex term must be paired with its conjugate, so the real wave amplitude is twice the modulus. The first zero has raw frequencies about 7.06736, 4.71158 and 3.53368.

A [separate numerical check](../../certificates/prime-birth/check_lattice_residues.py) integrates the original transform around small circles at all 28 retained negative real poles and at seven nonreal ones per dimension, using mpmath, the beta function and 32 quadrature points. All 49 residues agreed within relative difference $3.8\times10^{-24}$. Six predicted removable singularities in dimensions three and four also gave integrals below $10^{-20}$ in magnitude. This cross-check tests the implementation of the residue formulas. It does not bound the omitted infinite sum.

From `certificates/prime-birth` with NumPy, python-flint and mpmath installed, run

```sh
python3 rebuild_lattice_signal.py > /tmp/lattice_waves.csv
diff -u lattice_waves.csv /tmp/lattice_waves.csv
python3 check_lattice_residues.py
```

The new calculation is deliberately an inverse test using known zeros, following the forward test without zero inputs. The two readings of the same identity explain the finite counts. This does not demonstrate a new way to compute zeta zeros faster or any mechanism in real crystals.
