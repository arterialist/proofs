# A grating control for the detector

**17 December 2026 · Additional test after the nine-field data.** In the [binary aperture comparison](can-an-on-off-detector-measure-wave-power.md) the prime mask recovered the three-by-three matrix to 3.32% relative error, the matched high-threshold random mask to 97.26%, and the lower of the random thresholds to 0.32%. We have seen all nine fields and their power estimates. This follow-up tests two possible reasons for the first high-threshold advantage.

## What if the random openings came in a repeating pattern?

Use the same $X=2^{21}$ positions, 140,336 open sites, grid of $8X$ points, nine fields and high threshold 2,048. Test four approximately periodic gratings. For $D=128,1024,8192,65536$ repeats, the spatial period is $X/D$. Choose consecutive columns of a random permutation of the residue classes modulo that period. Fill the first $\lfloor140336/D\rfloor$ chosen columns completely. Open the remaining required number of sites uniformly within the next column, without replacement. Use a separate NumPy default generator with seed $260620+D$ per pattern. Include a nearly equally spaced array at positions $\lfloor jX/140336\rfloor$ for $0\le j<140336$ from the start.

## What if local divisibility matters more than primality?

Also use a random sample of the same size from positions whose labels avoid divisibility by every prime up to 31, then 127, then 251. Use seeds 260651, 260747 and 260871 respectively. These leave many composites. The last design is meant to pass almost the same strong rational directions as the prime pattern for these fields, using only a few local rules. We predict that at least one such design will give **below 10%** relative matrix error with the unchanged counting formula $2\lambda f$. Failure to beat individual prime openings would not erase that result.

## How to compare fairly

Retain the original prime and random patterns. Give **every** pattern the same calibration procedure. Take just $\sin^{10}(\pi z)$ rescaled to unit squared norm. For this single known shape record the high-threshold hit counts as power varies over $2^{j/16}$ for integers $-160\le j\le64$. Treat the mean of all the log powers giving a tied count as its calibrated log power. Interpolate linearly in count between these values, clipping out-of-range readings to the calibrated ends. Do not use the actual nine fields to construct the curves. Calibration offers a competing readout for the gratings which need not obey the prime power law. Record results of both calibrated and uncalibrated methods for every pattern, on the full grid.

I expect the calibrated prime pattern to beat at least three of the four repeating random gratings by relative Frobenius error. I expect the equally spaced pattern to be sensitive to the field shape. Report the best result regardless of which pattern wins. The comparison is exploratory. These are additional masks on known signals, with no allowance for cost of calibration, correlated fabrication errors or instrument physics.
