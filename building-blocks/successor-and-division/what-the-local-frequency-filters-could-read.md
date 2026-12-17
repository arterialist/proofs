# What the local frequency filters could read

**17 December 2026 · Finite test of a proposed equivalence.** The [advance prediction](https://github.com/arterialist/proofs/blob/74029934152e35d86402be8835e53d4546969c4c/building-blocks/successor-and-division/a-test-of-local-frequency-filters.md) was that a correction for finite sampling would reduce the mean absolute error of a reader given just a sparse set of bend signs. It did. At the main setting the error fell from **0.01686 to 0.00633**, a reduction of about 62%. The correction helped 21 of the 24 individual projections there.

The question was whether the reader could estimate a property of the **actual finite list of frequencies**. In the primary experiment the corrected mean was 0.81105, the direct calculation from that list gave 0.81205, and the prediction for the limiting random-matrix model was 0.78022. The difference matters. Agreement with the first calculation does not establish the limiting law.

## 1. The recording

Use one unknown Gaussian direction to look at the first 100,000 positive zeta frequencies. Read only the signs of bends at a random subset of grid sites. Frequency heights $R$ from 256 to 8192 give different resolutions. We used the same signs for all filters at each resolution in one trial. The reader was given the times and the known model constants. It did not consult the list of primes or zeta zeros. We used a uniformly spaced grid of analysis frequencies as specified in the plan.

For the one-lobe filter we weight the middle of the recording most. For the two-lobe filter we weight two separated regions and use a quarter-turn phase difference. We use each filter at two strengths, specified by its energy. The [argument under review](all-local-spacings-from-one-bit-observations.md) uses a complete family of windows as the height grows. Testing four windows cannot verify it. These frequencies have also been used before. The 24 directions and schedules were new.

## 2. Reader errors

Raw is the mean of the cosine before the exponential correction. Limit rule uses the asymptotic correction from [equation (1)](all-local-spacings-from-one-bit-observations.md#2-the-schedule-and-the-statistic). Finite rule uses the [calibration](one-bit-per-bend.md#1-the-observation-and-the-answer) and the actual Bernoulli mask variance. Zero is the reference mean calculated directly from the measured spectrum. The three error columns are mean **absolute** errors across the 24 trials. The last column counts trials in which the finite rule beats the limit rule. Bit counts are rounded averages.

| Height | Lobes | Energy | Bits | Raw | Limit rule | Finite rule | Zero | Raw error | Limit error | Finite error | Better / 24 |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 256 | One | 0.25 | 1218 | 0.50601 | 0.80163 | 0.83155 | 0.83265 | 0.32665 | 0.08774 | 0.05749 | 18 |
| 256 | One | 1.0 | 1218 | 0.06378 | 0.37190 | 0.46596 | 0.48914 | 0.42537 | 0.38082 | 0.14479 | 24 |
| 1024 | One | 0.25 | 6047 | 0.50744 | 0.80380 | 0.82014 | 0.82187 | 0.31443 | 0.03619 | 0.02451 | 17 |
| 1024 | One | 1.0 | 6047 | 0.07825 | 0.48537 | 0.48283 | 0.46458 | 0.38633 | 0.12163 | 0.06706 | 17 |
| 4096 | One | 0.25 | 29017 | 0.50683 | 0.80283 | 0.81752 | 0.81477 | 0.30793 | 0.01425 | 0.00860 | 15 |
| 4096 | One | 1.0 | 29017 | 0.06856 | 0.41972 | 0.45166 | 0.44890 | 0.38034 | 0.05899 | 0.03322 | 18 |
| 8192 | One | 0.25 | 62725 | 0.50240 | 0.79580 | 0.81105 | 0.81205 | 0.30964 | 0.01686 | 0.00633 | 21 |
| 8192 | One | 1.0 | 62725 | 0.06555 | 0.39943 | 0.43250 | 0.44303 | 0.37748 | 0.05074 | 0.02071 | 23 |
| 256 | Two | 0.25 | 1218 | 0.50698 | 0.80207 | 0.83029 | 0.83228 | 0.32530 | 0.07590 | 0.04787 | 17 |
| 256 | Two | 1.0 | 1218 | 0.07628 | 0.50383 | 0.49797 | 0.48463 | 0.40835 | 0.26731 | 0.14480 | 20 |
| 1024 | Two | 0.25 | 6047 | 0.51095 | 0.80967 | 0.82573 | 0.82138 | 0.31043 | 0.04440 | 0.03028 | 18 |
| 1024 | Two | 1.0 | 6047 | 0.06896 | 0.42262 | 0.46397 | 0.46003 | 0.39107 | 0.16710 | 0.09019 | 20 |
| 4096 | Two | 0.25 | 29017 | 0.50768 | 0.80380 | 0.81863 | 0.81427 | 0.30659 | 0.02128 | 0.01516 | 13 |
| 4096 | Two | 1.0 | 29017 | 0.06665 | 0.40048 | 0.44466 | 0.44443 | 0.37778 | 0.07770 | 0.04496 | 19 |
| 8192 | Two | 0.25 | 62725 | 0.50270 | 0.79539 | 0.81064 | 0.81155 | 0.30886 | 0.01832 | 0.00888 | 19 |
| 8192 | Two | 1.0 | 62725 | 0.06890 | 0.41012 | 0.43825 | 0.43860 | 0.36969 | 0.04867 | 0.02629 | 17 |

The finite rule reduced mean absolute error in all 16 settings. These are correlated comparisons. There were individual failures. For example the two-lobe filter at height 256 and energy 1 gave −0.12506 on seed 240615, outside the range of the quantity being estimated. We kept it. Applying an exponential multiplier to a noisy reading amplifies its uncertainty.

## 3. Separate reference calculations

The table separates four quantities. Zero uses the finite list. Prime uses only ordinary primes and the leading constant from [the proposed criterion](all-local-spacings-from-short-prime-sums.md#2-statement-of-the-test). Powers restores the prime powers, and in the smooth term replaces 1 by $\log(x/(2\pi))/\log R$. Sine uses the [limiting determinant](all-local-spacings-from-short-prime-sums.md#2-statement-of-the-test). The final column is the absolute difference between the first and third means at the precision in the saved table.

| Height | Lobes | Energy | Bins | Zero | Prime | Powers | Sine | Difference |
|---:|---|---:|---:|---:|---:|---:|---:|---:|
| 256 | one | 0.25 | 910 | 0.83265458 | 0.77977848 | 0.83265448 | 0.78021897 | 1.02e-7 |
| 256 | one | 1.0 | 910 | 0.48914447 | 0.37537235 | 0.48914423 | 0.37874551 | 2.42e-7 |
| 1024 | one | 0.25 | 4538 | 0.82186856 | 0.77981517 | 0.82186856 | 0.78021897 | 3.40e-9 |
| 1024 | one | 1.0 | 4538 | 0.46457778 | 0.37566374 | 0.46457777 | 0.37874551 | 7.90e-9 |
| 4096 | one | 0.25 | 21730 | 0.81476593 | 0.77985309 | 0.81476593 | 0.78021897 | 2.00e-10 |
| 4096 | one | 1.0 | 21730 | 0.44890173 | 0.37591193 | 0.44890173 | 0.37874551 | 3.00e-10 |
| 8192 | one | 0.25 | 47000 | 0.81204518 | 0.77986610 | 0.81204518 | 0.78021897 | 1.00e-10 |
| 8192 | one | 1.0 | 47000 | 0.44302543 | 0.37603663 | 0.44302543 | 0.37874551 | 0.00e+0 |
| 256 | two | 0.25 | 910 | 0.83227964 | 0.77944300 | 0.83227785 | 0.77957568 | 1.79e-6 |
| 256 | two | 1.0 | 910 | 0.48462877 | 0.37233707 | 0.48462456 | 0.37377855 | 4.21e-6 |
| 1024 | two | 0.25 | 4538 | 0.82137994 | 0.77944293 | 0.82137989 | 0.77957568 | 5.66e-8 |
| 1024 | two | 1.0 | 4538 | 0.46003286 | 0.37282642 | 0.46003273 | 0.37377855 | 1.28e-7 |
| 4096 | two | 0.25 | 21730 | 0.81427166 | 0.77947697 | 0.81427166 | 0.77957568 | 2.00e-9 |
| 4096 | two | 1.0 | 21730 | 0.44443082 | 0.37301282 | 0.44443082 | 0.37377855 | 4.50e-9 |
| 8192 | two | 0.25 | 47000 | 0.81155478 | 0.77949501 | 0.81155478 | 0.77957568 | 4.00e-10 |
| 8192 | two | 1.0 | 47000 | 0.43859759 | 0.37314719 | 0.43859759 | 0.37377855 | 8.00e-10 |

The near match between the first and third columns of calculated means is a numerical check of the explicit formula, which already connects the two inputs. The prime-only expression can lie close to the limiting sine answer even at quite modest heights. For these particular windows the statistics are dominated by low moments. Two further questions matter before using them as a sensitive test. How far are they from the readings for independent phases? Which configurations of distinct prime products first distinguish those laws?

## 4. Numerical checks

The [implementation](../../certificates/prime-birth/local_frequency_filters.py) uses the existing [frequency simulator](../../certificates/prime-birth/reflect_signs.py) to synthesize bends. At selected times the maximum discrepancy from direct summation, scaled by the larger of one and the maximum series magnitude, was below $8.5\cdot10^{-12}$. At the first direction of each resolution the Fourier calculation on the retained signs was checked at four frequencies per shape against direct sums.

The zero computation uses cubic interpolation of $|\widehat w|^2$ on a fine grid and direct summation around each zero. Doubling the transform resolutions and increasing the radius in mean gaps from about 128 to 256 changed any reference mean by less than $1.3\cdot10^{-9}$. For the determinant, factor the sinc kernel through the unit frequency interval. The transformed kernel there is the Fourier transform of $1-\exp(-|\widehat w|^2)$ evaluated at frequency differences. We used Gauss–Legendre quadrature on that interval and trapezoidal integration in the original variable. Doubling the quadrature order from 72 to 144, halving the trapezoidal step and doubling its cutoff changed the answer by less than $2\cdot10^{-7}$. We give extra digits for reproducing the comparison. They are not certified enclosures. The [reference table](../../certificates/prime-birth/local_frequency_targets.csv) records these changes and the largest pointwise deviation of the prime-power exponent from the finite-zero exponent.

Using NumPy 2.4.6 and SciPy 1.17.1, both that table and [all 384 trial rows](../../certificates/prime-birth/local_frequency_trials.csv) reproduced byte for byte on a second local run. Supply [Odlyzko's file](https://www-users.cse.umn.edu/~odlyzko/zeta_tables/zeros1.gz). Keep assertions enabled.

~~~sh
python3 certificates/prime-birth/local_frequency_filters.py /tmp/zeros1.gz --targets /tmp/targets.csv > /tmp/local.csv
cmp /tmp/targets.csv certificates/prime-birth/local_frequency_targets.csv
cmp /tmp/local.csv certificates/prime-birth/local_frequency_trials.csv
~~~
