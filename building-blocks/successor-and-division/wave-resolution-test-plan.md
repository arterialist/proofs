# A test at more than one resolution

**17 December 2026 · Plan recorded before computing the results.** Our question is whether merging in an idealized one-dimensional flow makes a measurable prediction about which arithmetic transitions a tilted ruler can see. The limit laws below are drafts, and the finite samples have no guaranteed rate of convergence.

## Two measurements

List the successive positions on the upper boundary of the profile, allowing all linear tilts. Let $l_i$ denote the gaps between these contacts, in units of the chosen observation scale. For cutoff $r$ compare
$$
 N(r)=\sum_i {\bf1}_{l_i>r},\qquad B(r)=\sum_i\min(1,l_i/r).
$$
The second sum is the length lying within distance $r/2$ of the contacts, divided by $r$, on the union of these gaps. It has the interpretation of counting occupied cells after averaging over the choice of grid origin, up to endpoint conventions. Use gaps whose left endpoint lies in the designated observation window. Keep the same window as the cutoff changes.

The [proposed size law](a-size-law-for-merged-waves.md) predicts a limiting ratio $N/B=1-H$. It also predicts $N(r/16)/N(r)$ and $B(r/16)/B(r)$ both approaching $16^H$ in the continuum model, in terms of the ratios of intensities. The second ratio and $N/B$ at the finer cutoff will be the primary comparisons. Report the first ratio too. They need not be close at the available resolutions.

| Model | $H$ | Finer / coarser | $N/B$ |
| --- | ---: | ---: | ---: |
| Primes under the additional hypothesis on zero frequencies | 1/2 | 4 | 1/2 |
| No repeated prime factor | 1/4 | 2 | 3/4 |
| No prime factor used three times | 1/6 | $16^{1/6}\simeq1.59$ | 5/6 |
| Independent acceptance with the squarefree density | 1/2 | 4 | 1/2 |

## Scales and controls

* Use the interval from $2^{26}$ to $2^{27}$ for the main arithmetic sample. Use cutoffs $1/32$ and $1/512$ as the primary pair. Include a full table of powers of two to see the failure when the cutoff approaches the tick spacing.
* For $k=2,3$ count integers free of $k$th powers. For scale $L$ integrate the centered count in the form $\mu x-N_k(x)$, with $\mu=1/\zeta(k)$, then subtract $a_L x^2/(2L)$, where $a_L^2$ is the asymptotic count variance from [Gorodetsky, Mangerel and Rodgers, Proposition 1.9 and Theorem 1.14](https://arxiv.org/pdf/2112.12234#page=5). Take $L=2^{16}$ for the primary comparison and also $2^{12},2^{14}$. Use $a_L^2=L\mu(1-\mu)$ for the independent control, with the same squarefree $\mu$. Measure distances in units of $L$.
* For primes use [Suzuki's distance](where-the-rotations-change-direction.md) on logarithmic time, subtracting $\sqrt{\log(1/h)/h}\,s^2/2$ at time $s$. Use $h=2^{-10}$ as the primary scale, plus $2^{-12},2^{-14}$. Measure distances in units of $h$. An affine offset has no effect on these measurements.
* Include simulated integrated fractional Brownian profiles with parabolic penalty and the three specified values of $H$. These are controls for the continuum model sampled on a finite grid. Compare a finer and a coarser grid. Use guard regions on both sides of every window and check for boundary effects. Record the seeds and computational details.

The sample near $10^8$ is a single deterministic stretch. It is not the limiting sampling procedure of the theory. In particular the prime result requires sampling very long logarithmic intervals before shrinking $h$, and the count result uses a scale growing more slowly than every positive power of the starting range. A numerical match would be evidence about the usefulness of a finite approximation, with no power to establish a conjecture about the zeros or a physical law of nature.
