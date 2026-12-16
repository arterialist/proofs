# Changing scale in the product count

**17 December 2026 · Fixed design for a synthetic experiment.** Recorded after deriving the three predicted signatures and checking the product counter independently on small inputs, before running the classification trials in [the script](scale_probe_experiment.py). An earlier exploratory list of possible systems used different small primes. It favored deleting 2, so the fixed design removes 2, 3, 5 as controls outside the candidate pool. No classification rule was fitted to data.

All 15 ordinary primes from 7 to 61 inclusive are candidates. In each of 24 systems, choose three of the 15 uniformly for removal, four others for replacement by their square roots and retain eight. Use the seeds in the script. All these finite prescriptions can be completed to infinite systems of density one with identical interior zeta zeros. The prefix density is at most $(4/15)\prod_{p=7,11,13,17}(1+p^{-1/2})<1$. Use [Pavlenkov, Proposition 4.3](https://arxiv.org/pdf/2611.37453) to fill the missing log density with roots of primes larger than the square of the largest queried cutoff. The tail does not affect any reading. The simulation generates only the finite part needed.

Draw 512 cutoffs uniformly from the grid of spacing $2^{-24}$ in $[2^{52},2^{53})$. For each $x$ observe the count of products at $x$ and, for every candidate $p$, at $px$ and $\sqrt p\,x$. Test the first 32, 128 and 512 cutoffs, respectively. Each cutoff requires 31 readings. Include independent additive Gaussian noise of standard deviation 0, 0.5 and 2 in count units, sharing the underlying draws across noise strengths. The small check independently enumerates exponent vectors in squared coordinates. The main product counts use integer square roots and inclusion-exclusion. All data are synthetic.

For each column remove a fitted intercept and straight line against $x$. Compute its correlation with the similarly processed base column. Take the two correlations at $p$ and $\sqrt p$ in that order, and choose the nearest predicted pair in Euclidean distance.

| Decision | First correlation | Second correlation |
|---|---:|---:|
| Retain | $1/p$ | $0$ |
| Remove | $-(p-1)/(2p)$ | $0$ |
| Replace by a square root | $1/p$ | $(p+1)/(2p)$ |

Use the stated order for ties. The classifier is not given the numbers in each class. No adjustment for the noise level is made to the centers. Report correct labels out of 360, full lists out of 24, and confusion counts from all nine conditions. Always retaining would get 192 labels and no complete lists. These are repeated measurements of the same 24 systems. They are not independent replications across conditions.

This is a test of a mathematical model in which the category choices, allowed observations, presence of the three control deletions and absence of additional changes within range are built in. It is not a claim about physical measurements or a universal reconstruction method.
