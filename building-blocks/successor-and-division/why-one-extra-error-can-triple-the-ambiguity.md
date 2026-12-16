# Why one extra error can triple the ambiguity

**17 December 2026 · Proposed limit theorem and simulations.** The argument uses independent observations, a single ordered score and a regular interior optimum. The statement concerns averages, with fixed costs and a fixed allowance in **total** cost. The arithmetic result in §§4–6 has not been independently reviewed. No priority is claimed.

## 1. A counting question

Imagine tuning a knob that separates a weak signal from noise. Several settings can get the same best score on the examples used to tune it. How many examples could switch sides if we changed from one winning setting to another?

With equal penalties, the proposed answer in this model is proportional to the cube root of the sample size. Allowing **one** extra error multiplies the leading mean by **three**. Two extra errors multiply it by **five**. These are ratios of expectations. They need not describe a particular sample.

Change the penalty for a miss from one to one and a half. The steps are now half as far apart. Change it to the square root of two, and two different cuts through distinct scores can never tie exactly. At positive allowance the limiting staircase becomes a straight line.

This is a concrete place where the choice of arithmetic operations matters. Moving a cutoff across an example adds one amount or subtracts another. A return to an old score requires a whole-number relation between the amounts. A smooth model of the optimum alone misses this distinction. We first use such a model to find a scale, then use the individual steps to find the pattern at that scale.

For context, the cube-root behavior of fitted thresholds is classical. See [Mohammadi and van de Geer, On Threshold-Based Classification Rules](https://www.jstor.org/stable/4356242), their [broader treatment of empirical risk minimization](https://www.jmlr.org/papers/v6/mohammadi05a.html) and [Marx, Calmon and Ustun on predictive multiplicity](https://proceedings.mlr.press/v119/marx20a.html). Our question is about the expected width of **all** nearly optimal cuts at fixed total cost slack. We supply the argument because convergence of the location of a minimizing threshold alone would not control a near-tie of two integer counts.

## 2. Model and statement

Take independent copies of $(U,Y)$ where $U$ is uniform on $[0,1]$, $Y\in\{0,1\}$, and $\Pr(Y=1\mid U=u)=\eta(u)$. A continuous score distribution can be put on this scale by its distribution function. The rule predicts 1 above a cutoff $t$ and 0 below, with both endpoint conventions allowed. A false positive costs $a>0$ and a false negative costs $b>0$. The population loss is
$$
 L(t)=a\int_t^1(1-\eta(u))\,du+b\int_0^t\eta(u)\,du .
$$
Assume a unique minimizer $\theta$ in $(0,1)$ and $\eta$ continuously differentiable on a neighborhood of $\theta$ with $\eta'(\theta)>0$. Thus $\eta(\theta)=a/(a+b)$. Write
$$
 c=(a+b)\eta'(\theta)/2,\quad
 A=\left(\mathbb E\!\sup_{v\in\mathbb R}(B(v)-v^2)\right)
        \left(\frac{(ab)^2}{c}\right)^{1/3},\qquad
 C=\frac{4A}{3ab},
$$
where $B$ is two-sided standard Brownian motion and the factor multiplying the expectation is deterministic. The Brownian mean is $2^{-1/3}\cdot0.9961930199\ldots$ by [Janson, Louchard and Martin-Löf, (1.7) and (2.5)](https://arxiv.org/pdf/1002.0497#page=2).

Fit by minimizing **total** sample loss, with minimum $T_n$. For $s\ge0$ include every cutoff with cost at most $T_n+s$. Let $W_{s,n}$ count the sample rows on which the included cutoffs do not all agree. Equivalently it is the difference between the largest and smallest included ranks. Write $V_{s,n}$ for the conditional probability a new uniform score would be classified differently by two such cutoffs, the length between the extreme cutoffs including any unobserved gaps. Intermediate cuts need not be included.

If $a,b$ are commensurate write $a=pg$, $b=qg$ with relatively prime positive integers $p,q$ and $g>0$. For irrational ratio put $g=0$. Define
$$
 \ell_g(s)=
 \begin{cases}
 g(2\lfloor s/g\rfloor+1),&g>0,\\
 2s,&g=0 .
 \end{cases}
$$

**Proposed theorem.** For every fixed $s\ge0$,
$$
 \boxed{\lim_{n\to\infty} n^{-1/3}\mathbb E W_{s,n}
 =\lim_{n\to\infty} n^{2/3}\mathbb E V_{s,n}
 =C\,\ell_g(s).} \tag{1}
$$
No Diophantine approximation hypothesis is needed for a fixed irrational ratio. There is no assertion of uniformity over ratios, which would be particularly problematic near a rational number. At $s=0$, $g=0$ the sample width is identically zero, since two distinct ranks would require a nontrivial cancellation of integer multiples of $a,b$. The unseen-score width can still be positive.

The proof has two parts. First compute the expected gain from fitting. Second identify how it is distributed across cost differences of order one. The second part requires a local argument because the first part rescales total cost differences by $n^{1/3}$.

## 3. The expected gain from optimizing

Let $F_n=\mathbb E T_n/n$, and $R_n$ be the expected population loss at a fitted cutoff, choosing equally between the extreme minimizers as in [the exact leave-one-out formula](the-width-of-an-optimal-cutoff.md#2-exact-answer-from-two-widths). We will use
$$
 F_n=L(\theta)-A n^{-2/3}+o(n^{-2/3}),\qquad
 R_n=L(\theta)+(A/3)n^{-2/3}+o(n^{-2/3}). \tag{2}
$$

Here are details including the expectation step. Let $C_n(t)$ denote the total empirical cost. With $d(t)=L(t)-L(\theta)$ put
$$
 D_n(t)=C_n(t)-C_n(\theta)-n d(t).
$$
Between scores the cost is constant. Its jumps from left to right are $J=bY-a(1-Y)$. Near $\theta$ we have $d(t)=c(t-\theta)^2+o((t-\theta)^2)$ and $\mathbb E(J^2\mid U=\theta)=ab$. Globally $d(t)\ge c_0(t-\theta)^2$ for some $c_0>0$ by compactness and uniqueness.

For any interval $I$ of length $r$ starting at $t_0$,
$$
 \mathbb E\sup_{t\in I}|D_n(t)-D_n(t_0)|^4
 \ll_{a,b} (nr)^2+nr. \tag{3}
$$
For a proof replace the expectations of the increments by a second independent sample and apply Jensen. The paired differences have unchanged law after independent random sign changes for each pair. Split the two signed sums with the fourth-power triangle bound. Conditional on a sample, sort its scores within $I$. The signed partial sums are a martingale. The fourth-moment maximal inequality and expansion of the final fourth moment give a constant times the square of the number in $I$. This count is binomial, proving (3). Endpoints and reversed directions work by the same argument.

On the local scale $t=\theta+v n^{-1/3}$, the process $n^{-1/3}D_n(t)$ converges on compact intervals to $\sqrt{ab}\,B(v)$ in the sense of convergence to a continuous limit. Indeed centered increments on disjoint score intervals have limiting covariances zero and limiting variances $ab$ times the lengths in $v$. These follow by integrating the conditional first and second jump moments, with the conditional mean vanishing at $\theta$. The normalized summands are bounded by $O(n^{-1/3})$, so the triangular array central limit theorem gives joint convergence. For the modulus of continuity, partition a fixed range of $v$ into blocks of length $\delta$. Equation (3) and a union bound put the probability of oscillations larger than a fixed tolerance inside a block or adjacent blocks at $O(\delta+n^{-2/3})$, with constant depending on the range and tolerance. This proves tightness for taking the maximum. Evaluating on the two sides of jumps changes each value by at most $O(n^{-1/3})$ almost surely since the scores are distinct.

For fixed $\lambda>0$ consider
$$
 H_n(\lambda)=n^{-1/3}\mathbb E\sup_t\{-D_n(t)-\lambda n d(t)\}.
$$
The preceding convergence and (3) give convergence of expected suprema on compact local intervals. For $R\le|v|\le2R$, $R\ge1$, the normalized drift is at least $\lambda c_0 R^2$. The fourth moment of the normalized supremum of the absolute centered term there is $O(R^2)$ by (3), truncating at the score boundaries. The expected positive excess above this drift is $O_\lambda(R^{-4})$. Summing dyadic shells justifies removing the compact truncation. Scaling Brownian motion and using its sign symmetry gives
$$
 \lim H_n(\lambda)=\mathbb E\sup_v\{\sqrt{ab}B(v)-\lambda c v^2\}
 =A\lambda^{-1/3}.
$$
At $\lambda=1$, $H_n(1)=n^{2/3}(L(\theta)-F_n)$. For the other expectation, evaluate the supremum at the selected minimizer for $\lambda=1$. This gives
$$
 H_n(\lambda)\ge H_n(1)-(\lambda-1)n^{2/3}(R_n-L(\theta)).
$$
Taking limits of the two difference quotients and then $\lambda\to1$ from opposite sides proves the second part of (2). This avoids differentiating an uncontrolled remainder. The limits in (2) hold for either extreme policy.


## 4. One extra observation fixes the normalization

For a new score $u$ let $G_n(u)$ be the minimum total cost on the old sample among thresholds predicting **0** at $u$, minus the corresponding minimum among thresholds predicting **1** there. Both sets include a constant rule. This signed difference compares two minima of the same prefix walk. At positive $G$ the old optimum predicts 1. At zero the two extreme policies disagree. Let $U$ be a fresh uniform score independent of the old sample, put $G=G_n(U)$, and let $\mu_n$ be the probability law of $G$. Then
$$
 \mathbb E V_{s,n}=\mu_n([-s,s]).
$$

On inserting the new row, the gap becomes $G-a$ if its label is 0, and $G+b$ if its label is 1. This is exact because every rule on one side of the comparison gains the same cost. Define $H(v)$ to be 1 for $v>0$, $1/2$ at 0 and 0 for $v<0$. Put $K_w(v)=H(v)-H(v-w)$ for $w>0$, the indicator of $[0,w]$ with half-weight endpoints. By exchangeability the expected cost on the inserted point after refitting is $F_{n+1}$. Before insertion it is $R_n$. Thus
$$
 R_n-F_{n+1}
 =\mathbb E\big[a(1-\eta(U))K_a(G)+ b\eta(U)K_b(-G)\big]
 =\big(4A/3+o(1)\big)n^{-2/3}. \tag{4}
$$
The last equality uses (2). Crucially the kernel in (4) lives at **fixed** cost differences, even though the training gain in total cost grows as $n^{1/3}$.

We use a localization observation several times. For any fixed $M$ and any fixed neighborhood of $\theta$, all cuts of total cost at most $T_n+M$ lie in that neighborhood except on an event of probability $O_M(n^{-2})$. Indeed outside the neighborhood the deterministic loss exceeds its minimum by a positive constant. Use (3) on the full interval and Markov's inequality. If $|G|\le M$, the new score must lie between two such cuts. In particular we may neglect the event that it lies outside the neighborhood at the same cost in probability.

Choose the neighborhood so $\eta$ and $1-\eta$ are bounded below there. Since the kernels in (4) are nonnegative and cover $[-b,a]$ even at the endpoints, we obtain $\mu_n([-b,a])=O(n^{-2/3})$.

## 5. Why the small gaps become translation invariant

For fixed bounded intervals $I$, allowing either type of endpoints and singletons, and any fixed shift $v$ in $a\mathbb Z+b\mathbb Z$, we claim
$$
 \mu_n(I+v)=(1+o(1))\mu_n(I)+o(n^{-2/3}). \tag{5}
$$
This is a local statement about probabilities. Weak convergence on the Brownian scale would not imply it.

**Removing a narrow strip.** Fix an open interval $J$ about $\theta$ of length strictly less than 1 with both label probabilities bounded away from zero there. Take $\delta=n^{-7/9}$. Restrict to $u$ in the part of $J$ at distance greater than $\delta$ from its endpoints. For the events in (5) this costs $O(n^{-2}+\delta)$ by localization. In computing the two minima restrict the left cut to $J$ at or below $u-\delta$ and the right cut to $J$ at or above $u+\delta$. We compare their costs **on the entire sample**. Write $\widetilde G_n(u)$ for the difference of these restricted minima.

We justify replacement of $G_n$ by $\widetilde G_n$ in each interval probability with error $O_I(\delta+n^{-2})$. This is important when the two costs have no common unit. Fix a real endpoint $d\ge0$. The event $G_n(u)\le d$ says that a cut predicting 0 at $u$ occurs within $d$ of the global minimum. Equivalently the rightmost such near-optimal cut reaches $u$. For $d>0$ the strict version uses cuts of excess strictly less than $d$. Negative endpoints follow by reflection and complement, and $G_n(u)<0$ by complementing $-G_n(u)\le0$. Ties at the fixed sample scores have zero probability for the independent $u$.

By localization we may restrict the relevant cuts to $J$. If no global minimizer remains after the strip is excluded, it contained a fixed extreme minimizer. For a fixed sample the independent uniform $u$ puts this event in a set of length at most $2\delta$. Otherwise the global minimum is unchanged. An endpoint event can change only if its corresponding extreme cut is within $\delta$ of $u$. That extreme depends on the sample and the endpoint, not on $u$. Its contribution is again $O(\delta)$. Taking differences of endpoint events proves the replacement assertion even at atoms. This argument uses finitely many extreme positions regardless of how many distinct cost levels fall in the tested interval.

**Randomizing the remaining difference.** Fix such a $u$ and condition on the indices and values of the observations in the part of $J$ outside the strip. The remaining observations are independent draws conditional on lying in the strip or outside $J$. Let their number be $m$. Except with exponentially small probability $m$ is at least a constant times $n$, uniformly in $u$, since the complement of $J$ has positive length.

Observations outside $J$ have identical cost at both restricted minima. An observation inside the strip contributes the same amount for every left cut and the same amount for every right cut. Thus, conditionally,
$$
 \widetilde G_n(u)=D-aN_0+bN_1,
$$
where $D$ is fixed by the exposed observations and $N_0,N_1$ count the two labels inside the strip. These counts have a multinomial distribution with $m$ trials. Each of the two probabilities is between positive constant multiples of $\delta$, and the remaining probability tends to one.

Condition also on $N_1$. Outside an exponentially unlikely event there are still $\gg n$ trials available and $N_0$ is binomial with success probability comparable to $\delta$. The probabilities at consecutive integers in its central range have ratio $1+O(\sqrt{\log n/(n\delta)})$. Indeed with $l$ trials and parameter $p$ this ratio at $j,j+1$ is $(l-j)p/((j+1)(1-p))$. Use $|j-lp|\le C_1\sqrt{lp\log n}$ and choose $C_1$ sufficiently large that the omitted region, including a one-step enlargement, has probability $O(n^{-4})$ by the binomial tail bound. Summing over the allowed integers compares any target set and its translate by $a$ with this relative error plus $O(n^{-4})$. Conditioning on $N_0$ instead gives the translate by $b$. Integrate over the conditioned data and $u$, and restore the removed strip. Since $\delta=o(n^{-2/3})$ and $n\delta/\log n\to\infty$, iterating any fixed finite collection of these shifts proves (5).

## 6. From translation invariance to the staircase

The measures $n^{2/3}\mu_n$ have uniformly bounded mass on compact sets. Indeed (4) supplies this on $[-b,a]$, and finitely many translates by $a$ cover any given compact interval, so use (5). Any subsequence has a further subsequence converging against continuous compactly supported test functions to a locally finite positive measure. By approximating tests with finite step functions, (5) makes that limit invariant under translation by $a$ and $b$.

For irrational ratio the subgroup is dense. By continuity of translated test integrals the limiting measure is translation invariant on the line, hence a constant multiple of length. For rational ratio the measures are supported on the closed lattice $g\mathbb Z$. Invariance by $a,b$ gives invariance by $g$ by Bézout's identity. Thus in either case the limit is $D_0\,\nu_g$, with
$$
 \nu_0=\text{Lebesgue measure},\qquad
 \nu_g=g\sum_{j\in\mathbb Z}\delta_{jg}\quad(g>0).
$$

We can pass to the limit in interval probabilities and the kernels of (4). For the continuous limit all boundaries have zero mass. For a lattice limit the test can be replaced by a continuous function agreeing at the lattice sites since **every** input measure is on that lattice. Also $\eta(U)$ can be replaced by $\eta(\theta)=a/(a+b)$ on bounded-gap events in the scaled limit, by localization, continuity and the compact mass bound. The integrals of $K_a(v)$ and $K_b(-v)$ against $\nu_g$ equal $a,b$ respectively in both cases. The half-weight endpoints are necessary. From (4),
$$
 4A/3=D_0\left(a(1-\eta(\theta))a+b\eta(\theta)b\right)=D_0 ab.
$$
This identifies every subsequential limit with $C\nu_g$. The mass of $[-s,s]$ under $\nu_g$ is $\ell_g(s)$, proving the assertion for the unseen score.

For the training width, insert one point as in §4. It lies in the disagreement region after fitting exactly when the new gap has absolute value at most $s$. Hence
$$
 \frac{\mathbb E W_{s,n+1}}{n+1}
 =\mathbb E\big[(1-\eta(U)){\bf1}_{|G-a|\le s}
                      +\eta(U){\bf1}_{|G+b|\le s}\big].
$$
Both translated intervals have $\nu_g$-mass $\ell_g(s)$, so the same limit follows. This completes the proposed proof of (1).


## 7. Numerical test

We [specified the predictions and experiment](https://github.com/arterialist/proofs/commit/aaaa6d033ada66e5d639cadd7fdb4ae5e8ee292d) before scoring. Use $\eta(u)=u$, $a=1$ and three fixed missed-signal costs $b$. Thus $\theta=1/(1+b)$ and $c=(1+b)/2$. The [C++ calculation](../../certificates/prime-birth/near_best_widths.cpp) orders the uniforms by normalized exponential spacings and uses integer comparisons for all costs. For $b=\sqrt2$ the sign of $4\sqrt2\,p-(4q+j)$ for integer count differences $p,q$ is decided by signs and squared integers. Approximating $\sqrt2$ by a decimal could create false ties.

For each sample size we simulated 32,768 independent data sets. Each cost and allowance uses the same observations within a data set. Here are **unscaled mean counts** when $a=b=1$, rounded to two decimal places.

| Sample size | Exact optimal cuts | One extra error | Two extra errors | Ratios relative to first |
| ---: | ---: | ---: | ---: | ---: |
| 512 | 7.42 | 22.31 | 35.80 | 1, 3.01, 4.83 |
| 4,096 | 15.91 | 47.74 | 77.80 | 1, 3.00, 4.89 |
| 32,768 | 32.58 | 98.33 | 162.02 | 1, 3.02, 4.97 |

With no extra error and equal costs, the limiting prediction for $\mathbb E W_{0,n}/n^{1/3}$ is about 1.0542. The estimates at the three sizes are 0.9273, 0.9943 and 1.0182. The leading approximation is more accurate for the ratios than for some of the widths. The following rows show scaled widths in the largest sample group. Parentheses give one Monte Carlo standard error.

| $b$ | $s$ | Predicted limit | Training width divided by $n^{1/3}$ | Unseen width times $n^{2/3}$ |
| ---: | ---: | ---: | ---: | ---: |
| 1 | 0 | 1.0542 | 1.0182 (.0220) | 1.0511 (.0220) |
| 1 | 2 | 5.2712 | 5.0632 (.0461) | 5.1003 (.0461) |
| 1.5 | 0 | .4275 | .4129 (.0141) | .4446 (.0141) |
| 1.5 | .25 | .4275 | .4129 (.0141) | .4446 (.0141) |
| 1.5 | .50 | 1.2824 | 1.2345 (.0235) | 1.2677 (.0235) |
| $\sqrt2$ | 0 | 0 | 0 (0) | .0315 (.0002) |
| $\sqrt2$ | .25 | .4411 | .4203 (.0140) | .4521 (.0140) |
| $\sqrt2$ | .50 | .8821 | .8266 (.0194) | .8588 (.0195) |

Several finite estimates differ from their limits by multiple simulation standard errors. These are limits in sample size. The unseen width at zero allowance and irrational ratio is the gap containing the winning cutoff, which is positive in a finite sample. See the [full table](../../certificates/prime-birth/near-best-widths.csv) for every measured combination and the training and population costs in (2). The [protocol](../../certificates/prime-birth/width-protocol.md) includes reproduction commands.

## 8. What is usable

[The exact cutoff check](the-width-of-an-optimal-cutoff.md) needs no asymptotics and handles tied scores. Formula (1) instead helps interpret a collection of nearly optimal settings. With a smooth interior optimum and fixed integer penalty scale, the population size can grow while the number of examples on which the best settings disagree also grows. The **proportion** falls, on average, like $n^{-2/3}$ for commensurate penalties. The unit of the cost changes the leading constant. Rounded physical measurements, multiple separated optimal cutoffs and changing cost ratios all need separate analysis.

This is one precise connection between a discrete arithmetic feature and statistical inference. The prior clock problem suggested looking at a rough minimum. Equation (1) has an independent proof route and does not require RH or a physical law for primes.
