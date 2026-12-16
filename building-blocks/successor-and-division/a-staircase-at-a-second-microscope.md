# Can a program find the steps on a second microscope?

**17 December 2026 · Transfer test.** A microscope records a tilted, blurred version of a staircase. One can use the order in which the steps appear to estimate the unit that repeats. The same question about reading discrete events from a continuous curve arose in [the arithmetic experiment](what-a-finer-ruler-revealed.md). This part uses elementary geometry and a Fourier transform. It needs no theorem about primes.

## Data and disclosure

The [NIST AFM-Staircase examples](https://github.com/usnistgov/AFM-Staircase/tree/8be9b873a1235f2d37fc7234bd1d5c23a91b3eae#7-example-a) provide two pairs of real microscope scans of stepped silicon carbide. The NIST demonstration uses selected terrace interiors. The [program here](../../certificates/prime-birth/staircase_recovery.py) attempts to select interiors by itself. Its inputs are the arrays, units and orientation. No terrace annotation or reference height goes into its estimator.

We used A to develop the program, including testing different trim fractions, the cutoff for using partly visible end terraces and the formula for the height. We read the documentation for **both** examples, including the instruments, scan sizes, nominal heights and published calibration results. Both pairs and both lists of marked interiors were downloaded and hashed. We kept the B numeric arrays and B annotation values out of development and will commit this protocol and the program before reading or scoring them. This is an internal transfer check with known targets.

## Rules fixed for the test

1. Follow the documented axis and units, without calibration correction or cropping. Average the rows and the two scan directions. Subtract a quadratic trend in the pixel coordinate.
2. Find the strongest Fourier component in integer bins from 4 through 50. Refine its frequency by maximizing amplitude within half a bin. Let its period be $p$ pixels. Infer the upward or downward orientation from the skew of the differences.
3. The primary method locates sharp local resets, using minimum spacing $0.53p$ and height at least 0.37 times the 97.7th percentile of the oriented, median-centered differences. The comparison uses a regular grid with the phase and period of the fitted Fourier component.
4. Keep partial end terraces if the observed length is at least $0.55p$, extrapolating the missing boundary one period. In each terrace, remove 30% at either end, require at least three pixels and take the mean location of the remaining pixels as its center. Fit a line on each interior. Subtract the mean of these slopes, orient the profile consistently, then regress mean interior heights on consecutive terrace numbers. The slope in nanometers estimates the common step. Selecting interiors and estimating the step are separate tasks.
5. Report hits, proposed centers and total marked interiors. One hit means a distinct NIST interval contains a proposed center, inclusive of its ends. The primary goals on B are to hit at least 90% of the marked intervals with at most one extra center, and to estimate the nominal step within 1% relative error. A failed fit counts as a failure. Compare both methods on each score. Also report the spread of adjacent differences, separate trace and retrace fits, and trims of 25% and 35%. These checks do not replace the primary setting.

On A, both methods hit 17 of 17 interiors with 17 centers. For the local and regular methods the estimates are 0.755050 and 0.756712 nm respectively against 0.75576 nm. Settings chosen on A can flatter these scores.

## Scope

Even perfect agreement with the marked interiors says little about absolute vertical accuracy. The differences between successive terraces are correlated, and the nominal value is a reference for calibration. Our single slope is different from NIST's assessment of linearity over several step separations. These results cannot supply a traceable calibration, uncertainty budget or instrument endorsement. The purpose is to test automatic feature selection on a different microscope.

Run with Python, NumPy and SciPy. The program checks all file digests against the pinned public revision. Omit `--fetch` to use local files only.

```sh
python3 certificates/prime-birth/staircase_recovery.py /tmp/nist-stairs --fetch
```
