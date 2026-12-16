# When products correct errors

**17 December 2026 · Exact combinatorial bound and two synthetic tests.** Suppose a sensor measures how many products have arrived by each whole number. The [Fourier calculation](one-noisy-record.md) suggests looking for the signal of every possible building block and also the signal of its participation in products. That second source of evidence can correct the first. The experiments below are controlled simulations. They use a specific arithmetic model, known cutoff positions and deliberately chosen interference.

## What the simple test actually does

For each of 15 small prime labels, there are three options. Keep the prime, remove it, or substitute its square root. The input to the reader is one list of noisy product counts up to the chosen cutoff, with no individual product labels or arrival times. All methods use **exactly the same input** for each comparison.

Fit the slope by matching the total of all readings, as in [§5 of the Fourier note](one-noisy-record.md#5-recovering-the-lists). Denote the complex amplitude after subtraction at $1/\sqrt w$ cycles per reading by $F(w)$. The replacement test at $w=p$ asks whether $-\Im F(p)>1/(8\pi)$. The same criterion at $w=pq$ for distinct primes should detect **both** replacements together. A deletion has a different signature, including at $w=p^2q$ when $q$ is replaced. The threshold uses the prior $\alpha\ge1/2$ from a single deletion. The decoder does not get the counts of changed primes.

The baseline reads the single-prime signals. The pair method counts votes from products with other primes. Its majority threshold uses the number of individual replacement detections. See the [recorded design](../../certificates/prime-birth/integer-readings-design.md) at [f91de2c](https://github.com/arterialist/proofs/commit/f91de2cfb9dcb3dc94a0c3e9ed08b03bd08dc4d1) for full details. There are 16 random lists with seven replacements and one deletion each. A double positive is a conflict and is counted as wrong.

### First comparison

The entries are correct prime decisions out of 240, followed in parentheses by entire lists correct out of 16. Each column uses a prefix of the same records. The second number is the more demanding test.

| Errors in counts | 4,096 single | 4,096 pair | 65,536 single | 65,536 pair | 1,048,576 single | 1,048,576 pair |
|---|---:|---:|---:|---:|---:|---:|
| None | 126 (0) | 59 (0) | 229 (8) | 219 (1) | 240 (16) | 240 (16) |
| Gaussian, SD 1 | 129 (0) | 57 (0) | 229 (8) | 220 (1) | 240 (16) | 240 (16) |
| Gaussian, SD 8 | 27 (0) | 20 (0) | 182 (1) | 204 (0) | 240 (16) | 240 (16) |
| Target individual signals | 72 (0) | 53 (0) | 167 (0) | 218 (0) | 176 (0) | 240 (16) |
| Also damage five pair signals | 74 (0) | 47 (0) | 167 (0) | 205 (0) | 176 (0) | 224 (0) |

In those row orders, conflict counts at 4,096 were 51, 50, 119, 72, 69 for the baseline and 92, 92, 156, 102, 90 for the pair method. At 65,536 they were 5, 5, 23, 5, 5 and 10, 10, 19, 11, 8 respectively. At 1,048,576 both methods had no conflicts.

The targeted case uses Gaussian errors of standard deviation 2 plus coherent waves meant to erase one replacement and the deletion, and to make two kept primes look changed. This is a deliberately unfavorable case for using only the single signals. At the largest size, the extra comparisons restored every list. Directing additional interference at five pair signals involving one particular replacement caused a miss on that label in each list. Short records make even the ordinary pair method unreliable. Information is spread over many more frequencies, and those frequencies must be resolved.

## A way to calculate the protection in advance

For every nonempty subset $S$ of the candidate primes with $|S|\le j$, read one bit indicating whether all primes in $S$ appear replaced. This is the complement of a pooled test for the presence of a nonreplacement, a form of [group testing](https://arxiv.org/abs/1902.06002). The novelty question here, if any, concerns how the arithmetic produces such observations. Minimum-distance correction itself is classical.

If the true replaced set $R$ has $k\ge1$ elements, the **closest other valid bit string**, allowing competitors of any size, differs in exactly
$$
 d_j(k)=\sum_{i=0}^{j-1}\binom{k-1}{i}
$$
places. In fact a competitor missing even one member of $R$ misses all the tests involving it and up to $j-1$ of the other members. Removing just that member attains the distance. A strict superset turns on at least $\sum_{i=0}^{j-1}\binom{k}{i}$ tests by considering an added member. These cases exhaust the alternatives.

For seven replacements, using singles, pairs and triples gives distance $1+6+15=22$. Hence any ten erroneous **replacement bits** still leave the true set uniquely closest. With eleven errors a tie is possible, by flipping half the differing bits along a shortest change. With just singles and pairs the corresponding distance is seven. These statements concern the replacement part of the task. Deletions are read separately. A specified number of added sinusoids need not cause exactly that many wrong bits in a finite record.

### Second comparison

We chose the third-order method after seeing the lost prime and committed the [follow-up design](../../certificates/prime-birth/integer-code-design.md) at [63e9566](https://github.com/arterialist/proofs/commit/63e9566ca7caee0a2433d27c8c5765ef33d24ce3) before computing triple results. For every case compare the previously used pair vote to minimum-distance decoding over all 32,768 candidate replacement sets using subsets up through size two or size three. For these two decoders, the deletion vote uses the decoded replacements. A tie means abstention on the entire list and counts as zero correct decisions.

The follow-up uses the longest prefix. The last condition also cancels five genuine triple lines involving the same prime. Each entry reports correct decisions, fully correct lists and whole-list abstentions in that order.

| Set of 16 lists | Interference | Wrong bits among 575 | Pair vote | Closest through pairs | Closest through triples |
|---|---|---:|---:|---:|---:|
| Original | None | 0–1 | 240 / 16 / 0 | 240 / 16 / 0 | 240 / 16 / 0 |
| Original | Through five pairs | 7–8 | 224 / 0 / 0 | 224 / 0 / 0 | 240 / 16 / 0 |
| Original | Plus five triples | 12–13 | 224 / 0 / 0 | 224 / 0 / 0 | 0 / 0 / 16 |
| Fresh | None | 0–1 | 240 / 16 / 0 | 240 / 16 / 0 | 240 / 16 / 0 |
| Fresh | Through five pairs | 7–8 | 224 / 0 / 0 | 224 / 0 / 0 | 240 / 16 / 0 |
| Fresh | Plus five triples | 12–13 | 224 / 0 / 0 | 224 / 0 / 0 | 14 / 0 / 15 |

The transition is understandable from the distance. Removing one replacement changes 22 bits. The severe test targets one single, five pairs and five triples involving that prime, exactly halfway toward its removal. Another planted bit involves a kept prime. Finite leakage occasionally breaks the tie. The 31 abstentions out of 32 in this condition are informative. Lower-order voting still reports a decision but misses a prime each time.

## Reproduction and interpretation

From the repository root, with Python 3.10+ and NumPy, run the two scripts with assertions enabled.

```sh
python3 certificates/prime-birth/integer_readings.py
python3 certificates/prime-birth/integer_code.py
```

The [first script](../../certificates/prime-birth/integer_readings.py) places products in integer bins using square roots followed by exact integer inequalities. It checks cumulative totals separately by the subset floor formula at a grid of cutoffs. Both programs use 20 Taylor terms around the nearest FFT bin. Since the centered phase argument is at most $\pi/2$, the real-axis integral remainder for the complex exponential is bounded by $(\pi/2)^{20}/20!$ times the mean absolute residual before floating point errors. Selected direct complex sums differed by less than $5\cdot10^{-11}$ here. The [second script](../../certificates/prime-birth/integer_code.py) also checks the nearest alternative distance over the full codebook for each true set. These runs used Python 3.11.7 and NumPy 2.4.6.

The arithmetic here supplies the structure of the measurements. The cost of using that structure includes 360 frequencies in the first experiment and 815 in the follow-up, versus 30 for the baseline alone. The follow-up additionally searches an exponential number of hypotheses. This is a demonstration of a mechanism. It does not establish that any particular sensor has these product signals, that the method is competitive for large candidate sets, or that the same protection holds for unknown timing errors. The [separate acoustic test](can-you-hear-a-missing-prime.md) measures a much simpler effect on real recordings.
