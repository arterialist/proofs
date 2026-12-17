# What a bit reveals about loss in a microwave cavity

**17 December 2026 · Replay of experimental data.** In 100 previously unused sweeps from [Min Zhou's microwave measurements](https://doi.org/10.13016/hozi-03g2), a simple reader identified which of two acquisition campaigns produced each one. It needed just **810 signs of bends**. Counting how often two neighbors agreed got 100 of 100 right. Comparing the sequence with its mirror image got 98. Both readers got 50 when we shuffled the signs.

This is evidence for a compact way to recognize these two experimental settings. The measurements came from one apparatus and two dates. The experiments changed the loss, and other differences could be present too. No new hardware ran in the experiment here. No claim of general microwave loss estimation, random-matrix universality or a use of RH in an instrument follows.

## 1. What the reader sees

In the [published experiment](https://anlage.umd.edu/AnlagePubs/1.5085653.pdf#page=4), Zhou, Ott, Antonsen and Anlage measured the wave reflected from a microwave cavity as they swept the input frequency. In the high-loss case microwave absorbers covered part of the perimeter. They moved metal objects inside the cavity to produce many different configurations. Both campaigns include measurements with a nonlinear diode attached to the port. We used this common setup.

Imagine tracing the real component of the reflection with a pencil. At three equally spaced frequencies, did the slope increase or decrease? Keep just that sign. We use six bands, 4–5 GHz through 9–10 GHz. In the final test the first frequency in each band is the first shared site on the two acquisition grids. Subsequent sites are spaced by 7 MHz. A bend compares two successive changes of 28 MHz each, so neighboring bends overlap.

A streaming implementation uses 143 real samples for 135 signs in each band, or 858 real inputs in total. Count adjacent agreements **within each band**, never across a boundary. There are $6\cdot134=804$ such pairs. In the frozen rule, at least 638 agreements mean high loss. Thus a running counter of ten bits, a last sign and control of band boundaries suffice at the reader. A device extracting signs first would need to resolve real values and retain the last eight of them. Our [standalone reader and encoder](../../certificates/prime-birth/read_microwave.py) use only standard Python.

The longer calculation uses the [mirror statistic](reflecting-a-one-bit-recording.md) originally designed to measure a property of an arithmetic spectrum. Greater loss can shorten the persistence of a wave, which could broaden fluctuations in a sweep across frequencies. The initial test shows why that idea alone is insufficient.

## 2. The original test and its failures

We [fixed this comparison](https://github.com/arterialist/proofs/blob/001fdbb537022e7549fd7c7978865c9218a3b2e2/building-blocks/successor-and-division/a-test-on-microwave-reflections.md) before reading the diode sweep responses. It used file indices 100–109, real-valued inputs resampled onto the same frequency grid, a bend stride of 4 MHz and a power of +5 dBm at the device. The archive filenames give the power before a 35 dB increase, according to the [data description](https://api.drum.lib.umd.edu/server/api/core/bitstreams/edde9bc9-e167-4556-bb7c-0f25362322b0/content). We use filename powers in the tables.

The mirror comparison met the advance criterion of 9 out of 10 matched indices. It missed index 100. Adjacent agreement went in the opposite direction in every pair at the main setting. At a 1 MHz stride **both** rules went in the opposite direction for every power. At the −40 dBm label even the main 4 MHz test failed in every pair. A prediction about an order can fail even when the groups are easy to distinguish.

Each mean cell gives low / high. Each ordering cell gives correct out of 10 same-index comparisons / correct out of all 100 cross comparisons. A tie counts half. Reused sweeps make these comparisons dependent.

| Stride, MHz | File dBm | Mirror means | Orderings | Agreement means | Orderings |
|---:|---:|---:|---:|---:|---:|
| 4 | -40 | 168.77 / 51.37 | 0 / 0 | 0.884 / 0.567 | 0 / 0 |
| 4 | -30 | 182.18 / 221.11 | 9 / 98 | 0.910 / 0.701 | 0 / 0 |
| 4 | -20 | 182.37 / 574.20 | 10 / 100 | 0.920 / 0.856 | 0 / 0 |
| 4 | -10 | 181.79 / 801.84 | 10 / 100 | 0.921 / 0.931 | 9 / 89 |
| 4 | -5 | 184.47 / 950.14 | 10 / 100 | 0.920 / 0.929 | 10 / 100 |
| 1 | -40 | 127.88 / 28.81 | 0 / 0 | 0.683 / 0.595 | 0 / 0 |
| 1 | -30 | 357.13 / 29.50 | 0 / 0 | 0.796 / 0.604 | 0 / 0 |
| 1 | -20 | 511.57 / 50.72 | 0 / 0 | 0.867 / 0.624 | 0 / 0 |
| 1 | -10 | 549.11 / 198.31 | 0 / 0 | 0.892 / 0.661 | 0 / 0 |
| 1 | -5 | 536.05 / 214.10 | 0 / 0 | 0.889 / 0.675 | 0 / 0 |
| 2 | -40 | 221.53 / 26.85 | 0 / 0 | 0.803 / 0.524 | 0 / 0 |
| 2 | -30 | 310.43 / 51.45 | 0 / 0 | 0.889 / 0.561 | 0 / 0 |
| 2 | -20 | 336.28 / 277.32 | 0 / 9 | 0.922 / 0.665 | 0 / 0 |
| 2 | -10 | 346.32 / 865.69 | 10 / 100 | 0.939 / 0.810 | 0 / 0 |
| 2 | -5 | 352.42 / 1124.41 | 10 / 100 | 0.938 / 0.822 | 0 / 0 |

Randomly permuting each band's signs is a useful check. Results for the primary stride follow in the same format.

| File dBm | Shuffled mirror means | Orderings | Shuffled agreement means | Orderings |
|---:|---:|---:|---:|---:|
| -40 | 28.31 / 29.44 | 8 / 79 | 0.530 / 0.498 | 0 / 0 |
| -30 | 28.24 / 29.35 | 8 / 84 | 0.536 / 0.499 | 0 / 0 |
| -20 | 27.39 / 29.85 | 10 / 98 | 0.528 / 0.508 | 0 / 0 |
| -10 | 28.32 / 29.39 | 8 / 82 | 0.526 / 0.505 | 0 / 3 |
| -5 | 28.20 / 28.99 | 8 / 66 | 0.520 / 0.509 | 1 / 7.5 |

At −30 dBm the shuffled mirror scores still gave 84 out of 100 orderings. Shuffling retains unequal counts of the two signs. This is one reason to check what clue an apparent success is using.

## 3. How we chose the second test

The low-loss sweeps have 224,001 points spaced by 0.0625 MHz. The high-loss sweeps have 128,001 points spaced by 0.109375 MHz. Both start at 4 GHz. To eliminate interpolation differences we used their common lattice of step 0.4375 MHz, every seventh point on one grid and every fourth on the other. This is an elementary least-common-multiple calculation, the same operation as in [the remainder question](when-fair-observation-counts-are-primes.md).

We examined eleven strides on indices 100–109 and also repeated the experiment after imposing nearly equal counts of both signs within each band by splitting at the median. At −30 dBm, 3.5 MHz gave just 2 of 100 predicted orderings for raw mirrors, zero for balanced mirrors. At 5.25 MHz both gave all 100. At 28 MHz both readers ordered all 100 pairs at each of the five powers with either sign convention. In that setting even the scores pooled across all powers separated the campaigns. The [complete exploratory table](../../certificates/prime-birth/common_grid_scores.csv) includes all 1,100 rows.

We chose 28 MHz using these results. We then rounded the midpoints between the highest low-loss and lowest high-loss scores to **56.62** for the mirror rule and **0.79229** for agreement. These choices used the initial sample only. This [dated plan](https://github.com/arterialist/proofs/blob/8bb67725d53a98865327762ccb5e322e6e1edfe0/building-blocks/successor-and-division/an-810-bit-test-and-a-distance-estimate.md) fixed everything before fetching the response values at indices 110–119. Both methods used unbalanced signs and a strict greater-than threshold. Each reader classified one sweep at a time without being told the power.

## 4. Results on the next 100 sweeps

The cells are correct low-loss / correct high-loss classifications, each out of ten per row. Unlike Section 2 these are actual label predictions using the thresholds.

| File dBm | Mirror | Agreement | Shuffled mirror | Shuffled agreement |
|---:|---:|---:|---:|---:|
| −40 | 9 / 10 | 10 / 10 | 10 / 0 | 10 / 0 |
| −30 | 9 / 10 | 10 / 10 | 10 / 0 | 10 / 0 |
| −20 | 10 / 10 | 10 / 10 | 10 / 0 | 10 / 0 |
| −10 | 10 / 10 | 10 / 10 | 10 / 0 | 10 / 0 |
| −5 | 10 / 10 | 10 / 10 | 10 / 0 | 10 / 0 |
| **Total** | **48 / 50** | **50 / 50** | **50 / 0** | **50 / 0** |

The mirror score exceeded the target of 90 correct. Its two mistakes both came from low-loss index 114, at the two lowest powers. The agreement scores on the low side reached 633 of 804 and on the high side started at 638. Two high-loss sweeps, indices 115 and 117 at filename power −5 dBm, were exactly at the first accepted count. Thus the error-free result has almost no safety margin on that side. Both shuffled readers called every sweep low loss.

These are **100 sweeps across ten new indices per campaign**, with repeated powers. They are not 100 independent cavities. The high-loss campaign also had its own instrument settings, resolution and date. Matching drive powers and using shared frequencies addresses two concerns but does not isolate the cause of every difference. For this task we would choose the agreement counter over the mirror computation.

## 5. Sensitivity to measurement and transmission errors

This analysis came **after** the held-out comparison. The [stress checker](../../certificates/prime-birth/microwave_counter.py) independently selects the 858 sites in integer frequency coordinates and runs the streaming encoder. It checks equality of all 81,000 signs with the array implementation.

First round each real input to a multiple of $2^{-b}$, with ties to the nearest even integer in scaled units. Leave the decision rule unchanged and take a zero bend as positive. For $b=4,6,8,10,12,14$ the counts correct out of 100 were respectively **98, 74, 96, 99, 100, 100**. Rounding affects the number of ties. The isolated success at four fractional bits does not establish robustness to coarse acquisition.

Next flip the transmitted signs independently with probability $p$. Let $A$ be the clean agreement count. A pair is toggled only when one of its two bits changes. Therefore
$$
 \mathbb E[A_{\rm received}\mid A]=402+(A-402)(1-2p)^2.
$$
The known-rate variant moves the real threshold $804\cdot0.79229$ by that same affine map. The pairs overlap. We used a dynamic program tracking the last received sign and count so far, resetting only the last sign at band boundaries. The resulting probabilities use floating-point arithmetic. We checked the recurrence against exhaustive enumeration of all 256 corruptions of a short example and its expected counts against the formula above on every sweep.

| Bit flip probability | Expected correct out of 100, fixed | Expected correct, known-rate threshold |
|---:|---:|---:|
| 0 | 100.00 | 100.00 |
| 0.1% | 98.31 | 99.05 |
| 0.5% | 94.31 | 98.17 |
| 1% | 91.43 | 97.26 |
| 2% | 85.97 | 95.64 |
| 5% | 63.55 | 91.26 |
| 10% | 50.00 | 84.52 |

The noise model is a calculation on the recorded signs. It does not describe unknown drift or errors clustered in frequency. The [per-file values](../../certificates/prime-birth/microwave_stress.csv) include the probability of a correct decision for each rate.

## Reproduce

The [initial test](../../certificates/prime-birth/microwave_reflections.py), [common-grid study](../../certificates/prime-birth/common_microwave_grid.py), [frozen test](../../certificates/prime-birth/classify_microwave_sweeps.py) and [counter check](../../certificates/prime-birth/microwave_counter.py) use Python with NumPy 2.4.6 and SciPy 1.17.1. The optional fetch flag downloads about 583 MB of byte ranges from [the public archive](https://drum.lib.umd.edu/items/705f24a4-31f0-442a-a9a1-b30f1807b525). Keep assertions enabled. The programs verify SHA-256 of the directory and each range, and headers and CRCs for the selected files. They load only the numeric arrays. A second local run reproduced all four tables exactly.

~~~sh
python3 certificates/prime-birth/microwave_reflections.py /tmp/zhou --fetch > /tmp/initial.csv
python3 certificates/prime-birth/common_microwave_grid.py /tmp/zhou > /tmp/shared.csv
python3 certificates/prime-birth/classify_microwave_sweeps.py /tmp/zhou --fetch > /tmp/test.csv
python3 certificates/prime-birth/microwave_counter.py /tmp/zhou > /tmp/stress.csv
cmp /tmp/initial.csv certificates/prime-birth/microwave_readings.csv
cmp /tmp/shared.csv certificates/prime-birth/common_grid_scores.csv
cmp /tmp/test.csv certificates/prime-birth/microwave_holdout.csv
cmp /tmp/stress.csv certificates/prime-birth/microwave_stress.csv
~~~

The [initial readings](../../certificates/prime-birth/microwave_readings.csv) and [held-out results](../../certificates/prime-birth/microwave_holdout.csv) are derived scores. For a different question where a convincing-looking wave estimate missed its physical target, see [the wall-distance test](how-far-away-is-the-wall.md).
