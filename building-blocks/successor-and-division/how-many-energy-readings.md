# How many total-energy readings reveal the individual modes?

**17 December 2026 · Mathematical model and simulation, for review.** The question here is what aggregate measurements can identify. We derive a sample-size law for a calibrated, noninteracting oscillator model. The result requires neither RH nor a proposed connection between zeta zeros and physical energy levels. We also test what happens when the model is wrong.

## 1. The same counting problem in different units

Give each [building block](what-the-two-counts-determine.md) $q$ an energy $E_q=\log q$. Products of the blocks become sums of energies. The number of states through energy $E$ is exactly $N_Q(e^E)$ if each mode admits $0,1,2,\ldots$ excitations independently. Subtract the ground energy. The partition function at inverse temperature $s$ is
$$
\sum_{\text{states}}e^{-s E}=\prod_q(1-e^{-s E_q})^{-1}=Z_Q(s)
$$
where the sum converges. This is the classical [bosonic Riemann gas correspondence](https://arxiv.org/abs/1306.5415). In that idealized gas the one-particle energies are logarithms of primes. The zeta zeros are **not** those energies.

One consequence of [the inverse theorem](what-the-two-counts-determine.md) is a limit to how much two such gases can differ. If both counts of all states follow a multiple of $e^E$ to accuracy $O(e^{\beta E})$, and the partition functions have the same zeros to the right of $\beta$, then on a band of width $\log 2$ starting at large $E$ all but $O_\epsilon(e^{(2\beta+\epsilon)E})$ modes can be paired at resolution $e^{-K E}$, for each fixed $K>0$. Partners just outside the band are allowed. The proof uses (2) of that note directly with log-bin width $e^{-K E}$. When $\beta<1/2$ this is a vanishing fraction for a spectrum with about $e^E/E$ modes in that band.

A molecule has finitely many vibrational degrees of freedom. That exponential asymptotic model would be inappropriate for an ordinary molecule. The following is a **separate finite observation problem** using the same product structure. Experiments on [statistical mode reconstruction from photon counts](https://www.nist.gov/publications/full-statistical-mode-reconstruction-light-field-photon-number-resolved-measurement) establish that a related measurement question occurs in practice. The experimental paper uses different optical data, includes losses and does not test the theorem below.

## 2. A sharp order of sample size

Take equally spaced energy units. There are $g_j$ independent boson modes at energy $j\ge1$, with $g_j$ nonnegative integers. Write $r\in(0,1)$ for the known thermal weight of one energy unit. Each excitation of a mode at $j$ adds $j$ units and has weight $r^j$. An observation gives only the **total** number of energy units. Assume equilibrium, independent observations, exact readout through $M$ with one optional overflow bin and no missing or false events. Write
$$
\prod_{j\ge1}(1-z^j)^{-g_j}=\sum_{m\ge0}a_m z^m,\qquad
p_m=\Pr(\text{total}=m)=p_0 a_m r^m,\qquad
p_0=\prod_{j\ge1}(1-r^j)^{g_j}.
$$
The nonnegative integer $a_m$ counts all ways to make the same energy. Modes above $M$ can affect $p_0$ but cannot affect $a_0,\ldots,a_M$. The latter data determine $g_1,\ldots,g_M$ recursively. At $m$ subtract the count from all earlier modes. The residue is $g_m$, since there is just one $m$-excitation in any state at $m$ using such a mode. This is the inverse Euler transform, or the finite power-series version of the original idea.

Fix $r$, a lower bound $p\in(0,1)$ for $p_0$, an integer $B\ge1$ or $+\infty$ bounding each $a_j$ for $j\le M$, and $0<\delta\le1/8$. Let $S^*$ be the fewest independent shots permitting recovery of **the entire vector** $(g_1,\ldots,g_M)$ with probability at least $1-\delta$ for every model in this class.

**Theorem.** For all sufficiently large $M$ depending on $r,p$, uniformly in $B$ and $\delta$,
$$
\boxed{\quad S^*\asymp_{r,p} r^{-M}\min(B,r^{-M})\log(1/\delta).\quad} \tag{1}
$$
The comparison constants are independent of $M,B,\delta$. Thus uncertainty about how many states fit in one energy bin can change the exponent of the measurement cost. This is a worst-case result. The lower-bound examples use many modes at *one* energy. The theorem does not assign their difficulty to every molecule.

### Upper bound

Put $z=r^M$. Use empirical frequencies $\hat p_j$. Round $\hat p_j/(\hat p_0 r^j)$ to the nearest integer for each $1\le j\le M$, then invert the integer sequence. Count a zero denominator or invalid vector as failure.

First let $B\le z^{-1}$. Sufficient simultaneous events are
$$
|\hat p_0-p_0|\le p_0/(8B),\qquad
|\hat p_j-p_j|\le p_0 r^j/8 \quad (1\le j\le M).
$$
On these events the ratio error is at most $2/7$ because $a_j\le B$. By the Bernoulli Bernstein inequality, the probability of a violation is at most $2\exp(-S p_0/(134 B^2))$ for zero and $2\exp(-S p_0 r^j/(134 B))$ at $j$. To see the constants, a bin of mass $v$ has deviation tail bounded by $2\exp(-S t^2/(2v+2t/3))$ and here $v\le p_0 B r^j$ for $j\ge1$. Write $L=S p z/(134 B)$. The sum of failure probabilities is at most
$$
2e^{-L}+2\sum_{k\ge0}\exp(-L r^{-k})
\le 2e^{-L}\left(1+\frac1{1-\exp(-L(r^{-1}-1))}\right),
$$
using $r^{-k}\ge1+k(r^{-1}-1)$. This proves the upper bound in this case.

For larger $B$ use the vector of bins including overflow. The expected Euclidean norm of the frequency error is at most $1/\sqrt S$ by summing variances. Changing one shot changes the norm by at most $\sqrt2/S$. The bounded differences inequality gives, with probability at least $1-\delta$,
$$
\|\hat p-p_{\rm vector}\|_2\le(1+\sqrt{\log(1/\delta)})/\sqrt S.
$$
If this is at most $p^2 z/8$, all ratio errors are strictly below $1/2$, by $\hat p_0\ge 7p_0/8$, $p_j\le1$ and $r^j\ge z$. This proves the remaining upper bound.

### Lower bound with all individual readings available

Take $b=\min(B,z^{-1})$, $c=\min(1/4,\log(1/p)/4)$ and $g=\lfloor cb\rfloor$. Compare systems with just $g$ or $g+1$ modes at energy $M$. Both satisfy the given bounds for $z\le c$, since $g+1\le B$ for finite $B$ and
$$
-(g+1)\log(1-z)\le 2z(g+1)\le4c\le\log(1/p).
$$
The number $k$ of quanta per shot has the negative binomial law
$$
P_g(k)=\binom{g+k-1}{k}(1-z)^g z^k\quad(g\ge1),
$$
with $P_0$ a point mass at zero. For $g\ge1$ the likelihood ratio is exactly $(1-z)(1+k/g)$. Its mean under $P_g$ is 1 and its variance is $z/g$ by $\operatorname{Var}_g k=gz/(1-z)^2$. Thus
$$
D_{\rm KL}(P_{g+1}\|P_g)\le\chi^2(P_{g+1},P_g)=z/g\le 2z/(cb).
$$
For $g=0$ use the reverse divergence $-\log(1-z)\le2z\le2z/(cb)$.

For two laws $P,Q$ the maximal testing error is at least $\exp(-S D_{\rm KL}(P\|Q))/4$ with $S$ shots. Indeed their affinity $\sum\sqrt{P Q}$ is at least $\exp(-D_{\rm KL}/2)$ by Jensen, is multiplicative for products, and for affinity $a$ the total variation is at most $\sqrt{1-a^2}$ by Cauchy–Schwarz. The average testing error is at least $(1-\sqrt{1-a^2})/2\ge a^2/4$. Exact recovery would distinguish the two alternatives, so
$$
S^*\ge \frac{cb}{2z}\log\frac1{4\delta}.
$$
This proves (1). The lower bound already holds for full exact readings, before pooling overflow.

## 3. A detector example

Take $z=0.001$ and at most 5% error under each hypothesis.

* For no mode versus one at the specified energy, reporting a mode upon observing any excitation uses 2,995 shots. The chance of missing it is $0.999^{2995}\le0.05$.
* For 1,000 versus 1,001 modes of that same energy, the divergence is at most $10^{-6}$, so **every** procedure requires at least 1,609,438 shots. A simple test with 12 million shots splits at the midpoint of the two expected summed occupation counts. Its two error probabilities computed from negative binomial tails are approximately 0.04163 and 0.04171.

The first number is a sufficient sample size. The second is a necessary lower bound in a harder experiment. Neither is a performance claim for a physical detector.

## 4. A recovery rule that can abstain or reject the model

If $H_m$ of the shots reach total $m$, condition on $H_0+H_m$. For each $m$ the count $H_m$ then has binomial odds $a_m r^m$. Form exact two-sided binomial intervals with individual error probability $\delta/M$ and convert to integer intervals for $a_m$. A union bound gives simultaneous coverage at least $1-\delta$, despite the shared ground count. Process in increasing order. If an interval contains exactly one integer at least as large as the count forced by the earlier modes, accept it. If more than one remains, report ambiguity. If none remains, report incompatibility. A failure of the physical assumptions need not always be detected. The guarantee against an incorrect certified prefix is for data from the stated model at a fixed sample size.

The [program](../../certificates/prime-birth/thermal_readings.py) uses numerical beta quantiles. With $M=4200$, $r=e^{-1/800}$, fixed seed and 95% simultaneous coverage, it simulates independent oscillators at 1595, 3657 and 3756 energy units. These are rounded from [empirical water band origins](recovering-vibrations-from-energy-levels.md). The simulation with 1,000 shots stops as ambiguous at 3190, and those with 10,000 and 100,000 recover the whole requested prefix.

In a separate stress test use a Boltzmann weight on each of the 86 available rounded water levels including the ground state, once per level. In 100,000 simulated draws the procedure rejects the independent oscillator model at 3190. A 1595 mode would demand at least one state there. The observed bending overtone rounds to 3152. This mismatch is precisely the kind of effect excluded by the theorem. These samples are artificial. The stress test ignores rotational populations, selection rules and omitted states.

From the repository root run the following, using the [data check](recovering-vibrations-from-energy-levels.md#5-reproducing-the-checks) first for the optional water comparison.

~~~sh
python3 certificates/prime-birth/thermal_readings.py
python3 certificates/prime-birth/thermal_readings.py --water /path/to/data-cache
~~~

**Practical assessment.** The observation model can inform feasibility calculations for a device that measures calibrated total excitation energy of independent modes with known discrete spacings. Unknown temperature, unresolved bins, dark counts, losses, missing states and interactions change the inverse problem. Ordinary absorption lines measure transitions and their intensities, which are different data. No claim of improved laboratory performance or direct technological consequence of RH follows from this calculation.
