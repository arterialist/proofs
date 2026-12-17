# A fourth burst and a timing prediction

**17 December 2026 · A prospective software test on a public recording.** All 448 requested pair counts were recovered exactly from wide-window summaries. An empirical prediction about when counts reappear was closer than the chosen baseline on all 14 files in this test. The prediction lost on one of the three earlier groups when we checked them afterward.

## What was at stake

The [test plan](https://github.com/arterialist/proofs/blob/51f0e68e31e07eb4782806437bc602b0cfe61ed9/building-blocks/successor-and-division/predicting-the-recovery-edge.md) was committed before downloading the event files. We used all 14 detectors in the first [GRB 160625B trigger](https://gcn.nasa.gov/circulars/19581). We had previously looked at the public file listing. The choice of forecasts came from a [different burst](what-division-can-recover-about-time.md).

The two parts have different meanings.

1. An arithmetic identity predicts **exactly** what information survives. If the software works, the identity should hold on any finite record of this type.
2. A model predicts **approximately** how a particular detector behaves. A better fit to the selected counts in a new recording can still be wrong on other recordings.

Neither part takes RH as an input. Both grew out of asking which observations distinguish the hidden events that produced a count.

## Recovering the short separations

The files contain 13,066,595 recorded events. Of these 522,208 are in the last energy channel, PHA 127. For each such event we want to know how many events fall exactly 2, 4, 6, …, 32 microseconds before or after it. Add up the answers separately for each direction, lag and detector. Never form a pair across detectors.

The [window program](../../certificates/prime-birth/wide_windows.cpp) first turns timestamps into runs of constant counts in sliding windows of 128, 130, 256 and 258 microseconds. It then calculates sums of products of those counts. The [decoder](../../certificates/prime-birth/wide_window_replay.py) combines four sums for each answer using [the wide-window identity](the-short-gap-between-wide-windows.md#1-four-readings). It receives no original timestamps. A separate routine enumerates pairs from the original times to check each answer.

**All 448 answers agreed**, including zeros. All 1,792 input sums were at least 65,536 and the largest was 5,340,653. Keeping only each sum's remainder on division by 65,536 also returned every answer. The largest individual output was 348. This last test works here because all the answers fit in 16 bits, as checked against the full results. A larger count could wrap silently.

The measurement uses **every** two-microsecond placement of each window. Having one stream of nonoverlapping coarse bins would be insufficient. It also uses four readings per target instead of one direct lag counter. The reason to consider this method is access to existing sliding counts or to hardware that supports these window products. A speed or resource advantage on a real instrument remains untested.

## Predicting when pulses reappear

Fermi's [instrument paper](https://iopscience.iop.org/article/10.1088/0004-637X/702/1/791) describes a recovery period after an event. The last channel has a longer one. See also the [discussion of peak finding and dead time](https://gammaray.msfc.nasa.gov/gbm/publications/preprints/tgf_fluence_tierney_preprint.pdf#page=2). We measured four heights near these two changes.

| Separation, microseconds | 2 | 4 | 6 | 8 | 10 | 12 | 14 | 16 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| NaI before | 130 | 983 | 1,141 | 1,282 | 1,258 | 1,313 | 1,283 | 1,221 |
| NaI after | 0 | 0 | 0 | 0 | 189 | 1,200 | 1,200 | 1,210 |
| BGO before | 52 | 445 | 486 | 487 | 487 | 503 | 546 | 478 |
| BGO after | 0 | 0 | 0 | 0 | 74 | 381 | 472 | 462 |

Counts are numbers of pairs, including background. The primary group comprised the twelve sodium iodide detectors (NaI), with 9,540,039 events in total. The secondary group comprised the two bismuth germanate detectors (BGO), with 3,526,556. These are simultaneous observations of the same burst.

Divide each directional count by its mean over the eight offsets from 18 to 32 microseconds, separately for that direction and sample. For example, the 189 NaI pairs at 10 microseconds after an overflow give a relative height of $189/(9725/8)$, or about 0.1555.

We compared two predictions in a simplified model. Suppose the true pair intensity jumps from zero to a constant at delay $\tau$ and the start phase within the tick is uniform. For delay $x$ ticks the chance of a recorded separation $j$ is $(1-|j-x|)_+$. Integrating this weight from $\tau$ to infinity gives the relative height. For the before direction we treated the earlier event as ordinary. The model omits effects including pile-up, energy dependence, changes in intensity and the possibility that the preceding pulse was itself in the last channel.

* The baseline puts the [documented durations](https://agupubs.onlinelibrary.wiley.com/doi/full/10.1029/2017JA024837) of 2.6 and 10.4 microseconds into this model. These four calculated predictions are ours.
* The alternative uses threshold locations of 1.5 and 5.5 recorded ticks, chosen from earlier data. It is a model of the **recorded shape**.

| Quantity | Before at 2 µs | Before at 4 µs | After at 10 µs | After at 12 µs |
| --- | ---: | ---: | ---: | ---: |
| Baseline | .245 | .955 | .320 | .980 |
| Half-tick prediction | .125 | .875 | .125 | .875 |
| NaI observed | .1053 | .7965 | .1555 | .9871 |
| BGO observed | .1038 | .8887 | .1536 | .7907 |

The prespecified score was the sum of squared errors over these four values, with lower better.

| Sample | Baseline | Half-tick | Reduction | Individual files favoring half-tick |
| --- | ---: | ---: | ---: | ---: |
| NaI, primary | .071742 | .020052 | 72.0% | 12 / 12 |
| BGO, secondary | .087874 | .008563 | 90.3% | 2 / 2 |

The primary prediction passed. The result is quite specific. At 12 microseconds in the main sample the baseline was much closer, .980 against .9871, while the half-tick prediction was .875. The two detector groups also differed appreciably at that lag. A single shifted step is an imperfect account.

## How general was this result?

After scoring, we applied the same rule to three earlier sets, using the same n1, n2 and n5 files as in the [direction test](a-test-of-time-direction-in-detector-records.md). This is a retrospective check.

| Burst | Baseline | Half-tick | Lower error |
| --- | ---: | ---: | --- |
| GRB 170817A | .018150 | .042077 | Baseline |
| GRB 090510 | .070356 | .044463 | Half-tick |
| GRB 211211A, used to motivate the alternative | .065412 | .006564 | Half-tick |

The 2017 counterexample matters. Its relative height at 10 microseconds after an overflow was about .283, compared with .155 in the new NaI sample. These comparisons do not determine whether rate, signal mixture, electronics or counting variability explains the difference. We have no claim that a documented dead time has changed, no probability of generalization from these four bursts, and no inference about fundamental time asymmetry in nature.

The useful result for an instrument is a **candidate check of short-time behavior** from a specified type of summary. Testing real faults, cost, allowable jitter and variation between observing modes would be essential before using it as a diagnostic.

## Files and reproduction

[Summary scores](../../certificates/prime-birth/wide_windows.csv) · [All window readings and direct answers](../../certificates/prime-birth/wide_window_readings.csv) · [Retrospective scores](../../certificates/prime-birth/wide_window_controls.csv) · [Retrospective readings](../../certificates/prime-birth/wide_window_control_readings.csv) · [File hashes](../../certificates/prime-birth/gbm_160625945.sha256)

Use Python 3.10 or later, assertions enabled, and a C++17 compiler. The 14 version 00 files are listed in the [NASA archive](https://heasarc.gsfc.nasa.gov/FTP/fermi/data/gbm/bursts/2016/bn160625945/current/). For n2, n3 and nb the primary download returned 404 at the time of the test. We used the [HEASARC cloud mirror](https://heasarc.gsfc.nasa.gov/docs/archive/cloud.html) for these three. As a cross-check, n0 had the same digest from both sources. All 14 files passed the whole-file FITS checksum, detector, trigger, time convention and ordering checks. The maximum rounding adjustment was below 0.028 tick.

~~~sh
clang++ -O3 -std=c++17 certificates/prime-birth/wide_windows.cpp -o /tmp/windows
python3 certificates/prime-birth/wide_window_replay.py /tmp/fermi --exe /tmp/windows --fetch \
  --readings /tmp/readings.csv > /tmp/scores.csv
cmp /tmp/readings.csv certificates/prime-birth/wide_window_readings.csv
cmp /tmp/scores.csv certificates/prime-birth/wide_windows.csv
python3 certificates/prime-birth/wide_window_replay.py /tmp/fermi --exe /tmp/windows --fetch \
  --prior --readings /tmp/prior.csv > /tmp/control.csv
cmp /tmp/prior.csv certificates/prime-birth/wide_window_control_readings.csv
cmp /tmp/control.csv certificates/prime-birth/wide_window_controls.csv
~~~

The replay first compares 2,880 small window products against literal sums, including empty records, ties and negative times. The two scores and their ordering are computed with exact fractions before rounding for display. The empirical 16-bit stress test was an additional check, with no performance claim for unseen records.
