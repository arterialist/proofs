# Can we tell which way the recording runs?

**17 December 2026 · Design fixed before reading the third burst.** We found a pattern in the six files used to [test the counters](how-two-remainders-locate-two-events.md). In those files, 708 of the events in the highest energy channel had an event at most four ticks earlier in the same detector. None had an event within four ticks afterward. The order in each file determines the neighbors. Here each tick lasts two microseconds.

The [Fermi GBM instrument paper](https://iopscience.iop.org/article/10.1088/0004-637X/702/1/791) describes nominal dead times of 2.6 microseconds after a normal event and 10.4 after one reaching the overflow channel. We knew this when designing the test. A mark with a long recovery period should rarely be followed immediately by another recorded event. This is a question about **the detector record**, with no claim about the direction of time in the astronomical source.

## Held-back input

Use the [GRB 211211A trigger](https://gcn.nasa.gov/circulars/31210), identifier 211211549, from [NASA](https://heasarc.gsfc.nasa.gov/FTP/fermi/data/gbm/bursts/2021/bn211211549/current/). Use the same three sodium iodide detector IDs n1, n2 and n5, each handled separately, highest available TTE file version. Use every row including background, without time cuts. Report any data issues. We have not inspected times or channel counts for this trigger.

## Primary test

Round trigger-relative times to two-microsecond ticks as before. Form one bin for each consecutive pair of ticks by floor division by two. The algorithm receives counts per anonymous category in successive bins. Omit within-bin timing and event order. It receives no physical meaning, energy ordering, expected frequency or expected recovery period of a category.

Test each record both forward and reversed, with the category IDs permuted. For a bin index $b$, reversal gives $-b-1$. It preserves the grouping into frames of 8,192 bins (32.768 ms). Reverse runs test the procedure and do not count as independent samples. Category permutation and reversal are software controls. We know the original files' time order.

1. A row is flagged in the forward direction if the next bin is occupied, and in the reverse direction if the previous bin is occupied. Multiple events in that neighboring bin count as one flag per current row.
2. In a frame containing $n$ events of which $k$ are flagged and $m$ have a particular label, the expected flagged count for that label under uniform random assignment within the frame is $km/n$. Sum these expectations over all nonempty frames to obtain $\mu$. Sum actual flagged counts for that label to obtain $s$.
3. Score the deficit by $D=\mu-s+s\log(s/\mu)$ when $0<s<\mu$, by $\mu$ when $s=0$, and by zero otherwise. Search all 128 categories and both directions, taking the unique highest score. Its category is the predicted long-recovery channel. Its direction of deficit is the predicted direction of recording. A tie at the top is a failure.
4. **Prediction.** On each of the three new files the winning channel will map to 127 and the direction will be correct. In addition we predict that the smallest winning score on these three files exceeds $\log(3\cdot256/0.01)$. Score the two predictions separately. The second threshold is for a union bound under a within-frame random labeling model, not a probability of correctly identifying the channel.

Report the two earlier bursts separately. We selected the statistic after inspecting their gaps and adjacent-bin counts. As secondary checks, repeat using widths of 1, 4, 8, 16, 32 and 64 ticks, keeping the 32.768 ms frame fixed. Report all outcomes even if coarse resolution beats the chosen width. Also report results of a single random reassignment of labels within each frame, using a fixed pseudorandom generator initialized with 211211549 per file for the primary width. It is a diagnostic control. The analytic bound, not a single shuffle, measures chance behavior under the specified model.

This study asks whether an arithmetic measurement detects a known instrument signature in a separate recording. It cannot establish a unique physical cause of a deficit, recover unrecorded events, or measure thermodynamic entropy production.
