# A cutoff test using real pulsar candidate measurements

**17 December 2026 · Protocol set after reading the documentation and running synthetic tests, before looking at the data scores.** The [HTRU2 data](https://archive.ics.uci.edu/dataset/372/htru2) are from [Lyon, 2015](https://doi.org/10.24432/C5DK6R) and [Lyon, Stappers, Cooper, Brooke and Knowles, 2016](https://academic.oup.com/mnras/article/459/1/1104/2608953). The catalogue has 17,898 candidate observations. The 1,639 positive examples carry human-supplied labels. Several observations can concern the same underlying source.

Test **each** of the eight scalar measurements in CSV order. Use decreasing order for class 1 on columns 1, 2, 7 and 8 and increasing order on 3, 4, 5 and 6. Equivalently negate columns 1, 2, 7 and 8 and predict the positive class for high scores throughout. Fix a false alarm cost of 1 and missed-positive costs of 1 or 10. These illustrative penalties are fixed for every fold. No feature selection, tuning on the catalogue or claims about survey operations.

## Exact comparison

Choose a threshold minimizing the cost of errors in the training set. The two policies accept as many or as few positive predictions as possible among all minimizing thresholds. At a score absent from training, these policies use the two extremes of the gap between consecutive training scores. A common score is indivisible. Evaluate the average of both policies where a single number is needed.

1. Delete each observation in turn, directly minimize on the others and count false positives and false negatives of each policy. A presorted table can be reused.
2. Compare the four totals with the two-pass formula in both C++ and Python, and for unit costs the summary over adjacent score intervals. The required agreement is exact on all 16 tasks. Report illustrative wall time of both C++ kernels excluding input and sorting.
3. Independently enumerate all binary label sequences and tied orderings through length seven, for four cost pairs. Check against literal refits and for unit costs all two-block splits that do not separate ties.

## A separate statistical experiment

Do the corrections suggested by [optimizing a clock design](../../building-blocks/successor-and-division/four-design-costs-and-the-prime-count.md) help estimate the cost on fresh draws?

Use the catalogue as a discrete population. For each of 128, 512 and 2,048 rows draw 1,024 training samples with replacement, using the same draws across the 16 tasks. The target for each fit is its expected cost on an independent draw from the catalogue, which can be computed exactly by applying its two extreme cutoffs to the whole population. Divide by the population mean of the class weights to keep the two cost ratios comparable. This measures resampling behavior for that population. It gives no estimate of transfer to a new sky survey.

Compare four estimates made on each training sample.

* The training loss $F$.
* $F+2D$, as for a smooth optimization with expected training bias proportional to $1/n$.
* $F+4D/(3(2^{2/3}-1))$, suggested by a Brownian objective with parabolic drift.
* The exact leave-one-out score, whose training size is one smaller.

Here $D$ is $F$ minus the average training loss on the two halves of each of eight random equal splits. Use the fixed seed in the script. The two half-sample corrections are hypotheses, with no claim of exactness. For average bias subtract a zero-mean control from each signed error. This is the sample loss at the population-optimal left threshold minus that threshold's known population loss. The control only affects the scoring of biases. The four predictions never see it.

Primary comparison is the mean absolute value of the estimated bias across the 48 cells of feature, penalty and size. Also report root mean squared prediction error across all individual fits without the control, and the same two scores at each training size. Shared draws and shared observations limit independence. A low average bias need not imply good predictions on individual fits.

## Reproduction

Requires Python 3.10 or later, NumPy and a C++17 compiler. Download the [UCI archive](https://archive.ics.uci.edu/static/public/372/htru2.zip) without unpacking. Its SHA-256 is checked. From the repository root choose a new directory as below. The output CSV must be a new file.

~~~sh
d=$(mktemp -d)
curl --fail --location https://archive.ics.uci.edu/static/public/372/htru2.zip --output "$d/htru2.zip"
python3 certificates/prime-birth/threshold_replay.py
c++ -std=c++17 -O3 -Wall -Wextra certificates/prime-birth/direct_cutoffs.cpp -o "$d/direct"
python3 certificates/prime-birth/pulse_cutoffs.py "$d/htru2.zip" --direct "$d/direct" --simulate --save "$d/scores.csv"
~~~

A run without an archive uses only simulated data for a smoke test. The actual archive is external. Its source measurements and labels are unchanged. Credit the HTRU collaboration and the Parkes Observatory, and see the archive for the authors' acknowledgments. The [data license](https://creativecommons.org/licenses/by/4.0/) is CC BY 4.0.
