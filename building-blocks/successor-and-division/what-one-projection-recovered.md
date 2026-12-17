# What one projection recovered

**17 December 2026 · A prospective test of a synthetic signal.** If the zeta zeros were speeds of rotation, could someone recognize the primes from one random view of all the rotations at once?

**Yes, to a limit.** The first classifier got every number from 2 to 128 right in 63 of 64 independent views. For 16 views in which the exact speeds were scrambled, it never managed a perfect answer. At a larger limit, remembering that powers repeat made a striking difference. It raised the number of perfect records through 1,024 from zero to 46 out of 64, using the same samples.

## What the reader gets

The [plan](https://github.com/arterialist/proofs/blob/b9339a8cab4aaac286ed10b2f9dd5d215c6a7176/building-blocks/successor-and-division/a-test-of-one-random-view.md) specified a test before any of these views were generated. The frequencies had already been used in a [deterministic calculation](reading-a-thousand-steps-from-zeros.md). Here each of 100,000 rotations contributes an independently weighted sine and cosine with weights decaying like one over the square of its frequency. Their sum gives just **one number at each time**. The same random direction is used throughout one trial.

The reader gets 131,072 samples with step $1/8192$, covering almost 16 time units. In the primary experiment each value is rounded to the nearest multiple of $2^{-26}$. The reader is told the sampling grid, the model and the candidates $\log n$. It has no frequency list, Gaussian coefficients, seed or primality test. It uses differences of differences to measure which shifts tend to make bends point in opposite directions. The [theory](the-primes-in-one-random-projection.md) predicts a score near 1 for primes, $1/k$ for their $k$th powers, and 0 for all other integers.

| Number | Expected target | First trial score | Three-quarter decision |
| ---: | ---: | ---: | --- |
| 2 | 1 | .896 | Prime |
| 4 | .500 | .458 | Other |
| 6 | 0 | −.022 | Other |
| 7 | 1 | 1.004 | Prime |
| 8 | .333 | .421 | Other |
| 9 | .500 | .484 | Other |
| 12 | 0 | −.087 | Other |
| 281 | 1 | .724 | Missed prime |
| 823 | 1 | .527 | Missed prime |

The direct decision uses the same threshold, 0.75, everywhere. The other decision keeps track of **powers of primes it has already declared**. For instance, once 2 is declared it sets aside 4, 8, 16, … . For numbers still unmarked it uses the less stringent threshold of 0.5. It never corrects its decisions using the true labels. This rule rescued all eight missed primes in the first example.

## All planned comparisons

Each table entry is the number of traces giving **every label correctly** from 2 through the column limit. Each trace is decoded separately. The controls replace every frequency with an independent uniform draw in the same width-128 band, truncated at the extreme frequencies specified in the plan. Their weights use the same Gaussian draws with the new denominators.

| Samples | Rule | 128 | 256 | 512 | 1,024 |
| --- | --- | ---: | ---: | ---: | ---: |
| 26 fractional bits, 64 trials | Direct | 63 | 50 | 21 | 0 |
| 26 fractional bits, 64 trials | Repeats | 64 | 64 | 63 | 46 |
| 22 fractional bits, 64 trials | Direct | 63 | 49 | 23 | 0 |
| 22 fractional bits, 64 trials | Repeats | 64 | 64 | 63 | 46 |
| 18 fractional bits, 64 trials | Direct | 35 | 8 | 0 | 0 |
| 18 fractional bits, 64 trials | Repeats | 64 | 52 | 11 | 0 |
| Floating point, 64 trials | Direct | 63 | 50 | 22 | 0 |
| Floating point, 64 trials | Repeats | 64 | 64 | 63 | 46 |
| Scrambled, 26 fractional bits, 16 trials | Direct | 0 | 0 | 0 | 0 |
| Scrambled, 26 fractional bits, 16 trials | Repeats | 0 | 0 | 0 | 0 |

The direct rule's lone error through 128 was missing 109 on seed 20261225, with a score near .729. Over the 64 full records through 1,024 there were nine false positives and 428 misses at the main precision. With repeats, those totals became 16 false positives and six misses. Lowering the threshold helps detect real primes at the cost of more false positives. Small nonmonotonic changes between 22, 26 and unrounded trials can occur when rounding happens to move a decision across a threshold.

The control kept the number of frequencies in each broad band. It altered their fine positions as well as the associated inverse-square scaling. The signal from the exact positions matters in this comparison. This does not show that no other set of frequencies could pass, that the samples uniquely recover the hidden vector or that a natural physical signal contains the same numbers.

## Reproduction

The [code](../../certificates/prime-birth/one_projection.py) uses a uniform time grid and arbitrary input frequencies. To synthesize rapidly it rounds each frequency to a Fourier bin on a grid twice as long and expands the residual phase about the time midpoint through degree 16. The residual angle is bounded by $\pi/4$, so in exact arithmetic the Taylor remainder per exponential is at most $(\pi/4)^{17}/17!$. A separate calculation at eight time points of every record using the direct exponential sum differed by at most $6.6\cdot10^{-16}$. The correlation calculation uses zero padding on the shorter operand and only requested lags for which there is no wrap. At the primary precision, direct products agreed with the Fourier calculation within $10^{-10}$ in the unnormalized sums for every lag in the first example and its control.

Use the [Odlyzko file](https://www-users.cse.umn.edu/~odlyzko/zeta_tables/zeros1.gz) with its SHA-256 checked by the script. We used NumPy 2.4.6 and SciPy 1.17.1 with assertions enabled. Platform-dependent floating point can affect borderline decisions. The [trial scores](../../certificates/prime-birth/projection_trials.csv) include both types of mistakes. The [first example](../../certificates/prime-birth/projection_first.csv) includes the control as planned.

~~~sh
python3 certificates/prime-birth/one_projection.py /tmp/zeros1.gz --example /tmp/first.csv > /tmp/trials.csv
cmp /tmp/first.csv certificates/prime-birth/projection_first.csv
cmp /tmp/trials.csv certificates/prime-birth/projection_trials.csv
~~~

See the [next experiment](the-one-bit-projection-experiment.md) to remove the amplitude information. The algorithm here is a test of what the projection retained. Direct arithmetic is much faster.
