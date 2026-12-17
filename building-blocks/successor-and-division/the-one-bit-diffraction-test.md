# The one-bit diffraction test

**17 December 2026 · Simulated device, fixed exposures and thresholds.** A detector with a high threshold could recover a useful estimate of relative strengths and overlap from a prime mask. With a lower adjustable threshold a much simpler random mask was more accurate. These findings support a possible application when only strong peaks can be measured.

## What was measured?

We placed 140,336 identical openings along a line of 2,097,152 locations. One pattern used the primes between $X=2^{21}$ and $2X$. The other placed the same number of openings at randomly chosen odd labels. A smooth waveform illuminated each pattern. The ideal sensor kept just a bit at each of 16,777,216 directions. A bit is one when the computed intensity is above the chosen threshold.

The [advance plan](can-an-on-off-detector-measure-wave-power.md) in commit `e3cba770` specifies three inputs plus all normalized sums and differences. The detector was asked to estimate the nine energies and the matrix of overlap of the three inputs. For a prime mask, the [mathematical estimate](measuring-overlap-with-a-brightness-threshold.md) of total energy is twice the threshold times the fraction of bright directions. The matrix uses the difference between the power estimates of a sum and a difference. The estimation rule sees no field shapes.

## The main comparison

The energy column is the median absolute relative error across nine fields. The matrix column is relative Frobenius error over all nine entries, which gives more influence to the strongest signal. Each of the two lower thresholds uses the separate random-field estimator specified in the plan.

| Openings | Threshold | Energy error | Matrix error | Energy error, reduced readout | Matrix error, reduced readout |
|---|---:|---:|---:|---:|---:|
| Prime | 2,048 | 11.75% | 3.32% | 11.75% | 3.32% |
| Random | 2,048 | 92.10% | 97.26% | 95.22% | 98.48% |
| Random | 12.944 | 0.44% | 1.64% | 0.60% | 1.74% |
| Random | 2.589 | **0.29%** | **0.32%** | **0.41%** | **0.65%** |

At the same high threshold a random pattern produces too few bright readings for the prime rule. At the middle setting the random method performed well in aggregate while **overestimating the weakest energy by 114%**. The lowest threshold did well even there. The best random result requires detectable intensities almost 800 times lower than the high threshold. All of these comparisons use the normalization of the simulation. No gain, background or power budget for a laboratory apparatus was measured.

The true and reconstructed overlap matrices for the high-threshold prime case are

$$
 G=\begin{pmatrix}
 0.0400&0.0794&0.0575\\
 0.0794&0.4500&0.6728\\
 0.0575&0.6728&2.7000
 \end{pmatrix},\qquad
 \widehat G=\begin{pmatrix}
 0.0503&0.0757&0.0566\\
 0.0757&0.4927&0.6633\\
 0.0566&0.6633&2.7847
 \end{pmatrix}.
$$

The weakest energy was overestimated by 25.7%. A single matrix error does not represent every entry.

## The finite prediction and the choice of pixels

A separate model predicted hit counts knowing the test fields, by adding the widths of peaks at reduced fractions. This was a forecast of detector behavior. It could not be used to estimate an unknown field. See the [code](../../certificates/prime-birth/binary_apertures.py) and [full readings](../../certificates/prime-birth/binary_aperture_tests.csv).

| Field | Energy | Blind estimate | Hits | Predicted hits using shape |
|---|---:|---:|---:|---:|
| 1 | 0.0400 | 0.0503 | 206 | 203 |
| 2 | 0.4500 | 0.4927 | 2,018 | 2,015 |
| 3 | 2.7000 | 2.7847 | 11,406 | 11,431 |
| 1 + 2 | 0.3244 | 0.3374 | 1,382 | 1,379 |
| 1 − 2 | 0.1656 | 0.1860 | 762 | 764 |
| 1 + 3 | 1.4275 | 1.5952 | 6,534 | 6,479 |
| 1 − 3 | 1.3125 | 1.4819 | 6,070 | 6,092 |
| 2 + 3 | 2.2478 | 2.3677 | 9,698 | 9,652 |
| 2 − 3 | 0.9022 | 1.0410 | 4,264 | 4,337 |

Every sum and difference is divided by $\sqrt2$. The finite model improved the absolute hit-fraction prediction on all nine inputs, exceeding the planned seven. Its mean absolute error was $1.55\times 10^{-6}$ compared with $2.08\times10^{-5}$ for the limit. Doubling the Fourier mesh in the model changed the prediction by at most $1.11\times10^{-11}$. Changing the readout grid from $4X$ to $8X$ changed a blind prime energy estimate by at most 0.00831. These are different error sources.

The prime readout retained 474,434 directions, or **2.828%**, selected in advance by divisibility rules. Across the nine exposures they contained **all 42,340 hits**. The full spectrum was computed to check this. We did not reduce the simulation cost by 97%. The equal-sized random readout sampled uniformly, and used the observed hit fraction within that sample. The random comparison at high threshold is also shown for completeness.

## Why a background check matters

Independently flipping one dark bit in 10,000 to bright adds expected bias between 0.40932 and 0.40960 in the full prime readout. The standard deviation of the added error is about 0.0100. In the reduced readout, bias is between 0.01130 and 0.01158 and the standard deviation is about 0.00167. This is still important for a true energy of 0.04. These numbers are calculated from the [binomial noise model](measuring-overlap-with-a-brightness-threshold.md#4-what-noise-would-do), without drawing new data.

## Reproduce

From `certificates/prime-birth`, use Python 3.11, SciPy 1.17.1 and NumPy 2.4.6.

```sh
python3 binary_apertures.py > /tmp/binary.csv
diff -u binary_aperture_tests.csv /tmp/binary.csv
python3 check_binary_apertures.py
```

The [audit](../../certificates/prime-birth/check_binary_apertures.py) also computes the true matrix by integrating products directly. The [grating controls](how-ordinary-gratings-compared.md) test whether the same result needs primes at all.
