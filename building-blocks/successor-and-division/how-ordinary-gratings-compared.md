# How ordinary gratings compared

**17 December 2026 · Follow-up on the same nine synthetic fields.** About 56% of the openings in one successful pattern were on composite numbers. Its only divisibility rule excluded multiples of the primes through 31. Choosing among those survivors at random nearly matched the all-prime pattern at the same high threshold. In this ideal experiment much of the signal can be attributed to avoiding **small** divisors.

## What changed

The first [one-bit test](the-one-bit-diffraction-test.md) used two masks. After seeing the nine original input fields and results, we fixed [additional controls](a-grating-control-for-the-detector.md) in commit `52b215cc`. The new tests retain the same nine exposures, 140,336 openings, 2,097,152 possible sites, 16,777,216 readout points, and threshold 2,048. There is no new test set of input fields.

The repeating patterns randomly choose columns of a regular array. They repeat each chosen residue class the number of times in the table, with any last partial column chosen at random. The equally spaced version rounds the ideal locations down. The sifted versions first exclude multiples of small primes, then randomly select the required number of sites. Because the labels exceed two million, all survivors are either primes or composites with no prime factor at or below the cutoff.

We report both the same rule for every mask and an alternative calibrated separately for each. For calibration we used one known sine-power shape at 225 strengths. We inverted the hit-count curve by interpolating in log energy, averaging ties and clipping outside the observed range. The true input shapes are absent from this calibration.

## Outcomes

Energy errors are medians of nine absolute relative errors. Matrix errors are relative Frobenius norms. All entries are percentages. Large errors are retained.

| Mask | Composite openings | Energy | Matrix | Calibrated energy | Calibrated matrix |
|---|---:|---:|---:|---:|---:|
| Prime | 0 | 11.75 | 3.32 | 4.92 | **1.54** |
| Random odd | 121,394 | 92.10 | 97.26 | 944.30 | 523.56 |
| Nearly equal spacing | 130,863 | 49.87 | 19.84 | 145.96 | 165.67 |
| Repeat 128 | 130,900 | 88.06 | 135.94 | 42.50 | 45.05 |
| Repeat 1,024 | 131,596 | 657.86 | 676.32 | 26.58 | 326.59 |
| Repeat 8,192 | 132,701 | 326.81 | 154.32 | 492.59 | 461.97 |
| Repeat 65,536 | 122,790 | 58.30 | 72.30 | 554.96 | 460.45 |
| Sift through 31 | 78,906 | 11.95 | 4.87 | 5.80 | 2.58 |
| Sift through 127 | 58,145 | 13.12 | 4.98 | 5.12 | 2.70 |
| Sift through 251 | 47,449 | 12.37 | 4.71 | 5.05 | 3.35 |

All three partial sieves met the planned target of matrix error below 10% with the unchanged counting formula. The calibrated prime pattern beat all four calibrated repeating gratings, against a target of three. On the two longest repeating patterns, five exposures each were outside the calibrated range. The other masks had no such clips. Inverting a nearly flat or highly shape-dependent hit-count curve can be unstable even within range.

The lower-threshold random method in the [earlier test](the-one-bit-diffraction-test.md#the-main-comparison) still gave a smaller matrix error of 0.32%. Different thresholds correspond to different detector capabilities. No optimum over all masks or all estimators follows from these comparisons. The nine input fields are related, we used only one draw per random pattern, and the camera grid was ideal.

## A direct reason for similarity

For a prime $p$ take the $p$ equally spaced roots of unity on a circle. They sum to zero. Remove the one corresponding to remainder zero and the average of the others is $-1/(p-1)$. Requiring the input positions to avoid multiples of $p$ can therefore produce a coherent wave at fractions with denominator $p$. Combining these rules for several primes multiplies the factors. This is the same mechanism that sets the sizes of the bright spots in the [arithmetic wave calculation](which-part-of-the-light-is-predictable.md#2-what-happens-near-a-fraction). It does not require excluding every possible divisor.

For a finite strip a large common period, the boundaries of the strip and random thinning complicate that argument. The result here is an empirical comparison. A [separate limiting law](how-much-light-survives-a-partial-sieve.md) describes a controlled asymptotic regime.

## Reproduce

Run from `certificates/prime-birth` with the same environment as the [original test](the-one-bit-diffraction-test.md#reproduce).

```sh
python3 grating_control.py --calibration /tmp/calibration.csv > /tmp/gratings.csv
diff -u grating_calibration.csv /tmp/calibration.csv
diff -u grating_control.csv /tmp/gratings.csv
```

The [program](../../certificates/prime-birth/grating_control.py) checks the previous counts for both original masks. The [calibration curves](../../certificates/prime-birth/grating_calibration.csv) and [per-field readings](../../certificates/prime-birth/grating_control.csv) include the failures.
