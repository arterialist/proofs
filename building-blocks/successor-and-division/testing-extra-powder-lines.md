# Testing extra powder lines

**17 December 2026 · Follow-up plan.** The [first simulation](a-powder-test-with-six-peaks.md) passed 509 of 512 at width 0.08 but only 1 of 512 at width 0.5. The 12 known lines have two close pairs, 75/76 and 107/108. We learned from the rank calculation that any eight of the twelve give rank six. This plan comes after those tests and before fitting fresh samples.

Use all twelve lines, with the same random metrics and relative line areas specified in the first plan, realized as independent expected areas from 400 to 600 counts per line. Simulate a profile of independent Poisson counts with a flat expected background of three per 0.02 bin. Use Gaussian lines with width 0.5 on the squared-length scale. The first test uses 512 samples and NumPy seed 170629. A second with seed 170630 multiplies signal **and** background by four. Give the fitting procedure the width, background and reference cell. Hide the areas and metric.

Compare the original six narrow-window centroids, a joint Poisson fit to the first six peaks, a joint fit to the eight isolated lines and one to all twelve. Each joint fit can use the physical six-parameter model and a separate fitted amplitude for every included peak. Report the metric error in Frobenius norm, the fraction below 0.001 and the number improving on each comparison method.

My predictions are that the twelve-line fit beats the original centroid median by at least a factor two, beats the six-line fit in median error and succeeds on at least 90% at four times the counts. I expect a smaller improvement over the eight isolated lines, and no guarantee on the hardest trials. Account for twice as many peaks when comparing six against twelve. Include a comparison with equal **overall expected** counts by increasing the six-line exposure, and mention any cases where the extra lines do not pay off.

For a mismatch check use a third set, seed 170631, fourfold exposure, and true widths independently varying by up to 20% per line. Still fit the same common width. This test is exploratory. None of the profiles represent a measured material or actual instrument.
