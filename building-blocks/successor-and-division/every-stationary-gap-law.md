# Prescribing all finite patterns of successive gaps with the same zeta zeros

**17 December 2026 · Research draft, written proof for review.** The strengthened examples here use RH, proved and checked as recorded at [MIT](https://math.mit.edu/~drew/shortgrh/). The new deductions have no independent verification or priority claim. The systems allow real building blocks. They do not change the ordinary primes.

## 1. How much freedom is left?

A distribution of single gaps says how often two neighboring entries are close. A distribution of successive pairs of gaps can also tell whether a small gap tends to be followed by another small gap. We can ask for the distributions of runs of every fixed length simultaneously.

Let $Q=(q_j)_{j\ge1}$ be the increasing list of generators of a discrete Beurling system. Use the [two counts](what-the-two-counts-determine.md) and define
$$
g_j=\frac{q_{j+1}-q_j}{\log q_j}.
$$
The normalization gives scale one to the mean spacing near a large entry. We consider the probability laws obtained by choosing $j$ uniformly among $X\le q_j<2X$, $X=2^n$. A stationary law here is a probability law on infinite sequences of nonnegative numbers invariant under dropping the first coordinate.

**Theorem 1.** The possible limiting laws of $(g_j,\ldots,g_{j+k-1})$ for all fixed $k\ge1$ are **all stationary laws with first-coordinate mean at most one**, in the sense of weak convergence of finite-dimensional distributions, even subject to all the following requirements.
$$
\begin{split}
\pi_Q(x)-\pi(x)&=O(\log^3(2x)),\\
\psi_Q(x)-\psi(x)&=O(\log^4(2x)),\\
N_Q(x)-x&=O_\epsilon(x^{1/2+\epsilon})\quad\text{for every }\epsilon>0,\\
Z_Q(s)/\zeta(s)&\text{ is holomorphic and nonvanishing in }\Re s>0 .
\end{split} \tag{1}
$$
All exponent vectors can have different products. The exponent $1/2$ for the mean absolute error of $N_Q$ and for the maximum error is attained in every construction below, in the infimum sense of [the inverse result](what-the-two-counts-determine.md).

For example the successive normalized gaps may tend to a rigid sequence of ones, to independent mean-one exponential random variables, or to a random phase of the alternating sequence $1/2,3/2,1/2,3/2,\ldots$. The limit may even be identically zero. In the last case rare exceptionally large gaps carry the mean. The limiting laws specify weak statistics at an entry, with no convergence assertion for unbounded test functions.

**Theorem 2.** Under the same conditions (1) there is a system in which the unnormalized gaps $q_{j+1}-q_j$ tend to infinity. There is also one in which all sufficiently large entries come in disjoint runs of consecutive entries with differences **exactly 2**, of lengths tending to infinity. In the latter system a proportion tending to one of the actual successive gaps are 2.

Both have all the ordinary right-half-plane zeros with their full multiplicities, the same pole and residue, and the same weighted prime counts to within a power of a logarithm. The [simpler construction](same-frequencies-opposite-gaps.md) gets two contrasting pair patterns while keeping the *first* count always within one.

### The necessary conditions

By (1) and the prime number theorem $q_{j+1}/q_j\to1$ and the number of entries in $[X,2X)$ is asymptotic to $X/\log X$. Telescoping gives mean normalized gap tending to one there. A weak limit has mean at most one by truncating the coordinate. Shifting the starting index one place affects only the two ends of the empirical sample, giving stationarity. These observations also explain the two conditions on the target law.

## 2. A smooth ruler defined by the ordinary primes

Let $\phi$ be a nonnegative smooth probability density supported in $[-1,1]$. On each sufficiently large dyadic block $[X,2X)$ put
$$
H_X=\log^3 X,\qquad h_X=H_X/X,\qquad M_X=\pi(2X^-)-\pi(X^-).
$$
Spread every prime $p$ on this block according to $p\exp(h_X U)$ where $U$ has density $\phi$. Let $dF_X$ be the sum of these probability measures, $dF=\sum_X dF_X$, and $F(t)$ its cumulative mass starting from zero. Leave the finitely many earlier primes aside. The combined density is denoted by $\lambda(t)$.

Each spread moves mass at most $O(H_X)$ in ordinary distance. Only primes that close to a boundary can cross it. In particular $F(t)$ differs from the number of included ordinary primes through $t$ by $O(\log^3(2t))$. We need two properties,
$$
\sup_{v\ge t}\lambda(v)\longrightarrow0,\qquad
\int_X^{2X}\left|\lambda(v)-\frac1{\log X}\right|\,dv=o(X/\log X). \tag{2}
$$

For the first, the density of a spread is at most $C/H_X$ on its block and the two neighboring edges. The number of ordinary primes in *any* interval of length $O(H_X)$ here is $o(H_X)$ uniformly. To see this, fix a product $D$ of small primes. The number of integers coprime to $D$ in an interval of length $L$ is at most $L\varphi(D)/D+O(D)$. First let $L$ tend to infinity, then let the product run through more small primes so $\varphi(D)/D\to0$. This proves the first assertion.

For the second we give the calculation since preserving the actual zeta zeros depends on the choice of ruler. Write $h=h_X$, $\phi_h(u)=\phi(u/h)/h$. Use the [smooth explicit formula](same-frequencies-opposite-gaps.md#3-a-uniform-estimate-for-the-ordinary-primes) on the test $v^{-1/2}\phi_h(y-\log v)$, with $\log X\le y\le\log(2X)$. With Fourier kernel $e^{-itu}$ this gives
$$
\sum_n\frac{\Lambda(n)}{\sqrt n}\phi_h(y-\log n)
=e^{y/2}(1+O(h))
-\sum_\gamma e^{i\gamma y}\widehat\phi(h\gamma)+O(X^{-2}). \tag{3}
$$
The sum uses signed ordinates, repeated with multiplicity. Its squared $L^2$ norm over the indicated interval is
$$
\ll h^{-1}\log^2(2/h).
$$
Indeed majorize the interval indicator by a translate of a fixed smooth compactly supported function. On expanding the square the transform decays faster than any inverse power of the difference of the two ordinates. Group the ordinates into unit bins. The absolute sum of the coefficients in bin $m$ is $\ll_A\log(2+|m|)(1+h|m|)^{-A}$ by the classical zero count. Sum the products of bin bounds against $O((1+|m-n|)^{-2})$ using $2ab\le a^2+b^2$. This gives the claimed estimate without a spacing assumption.

Divide (3) by $e^{y/2}$. The error tends to zero in $L^2(dy)$ since $\log(2/h)/\sqrt{Xh}\to0$. Terms $n=p^j$ with $j\ge2$ cost $O(X^{-1/2}\log(2X))$ in $L^1(dy)$ by positivity and elementary counting. For primes in the support of the kernel, $\log p=\log X+O(1)$ and $\sqrt p=e^{y/2}(1+O(h))$. Thus
$$
\int_{\log X}^{\log(2X)}
\left|e^{-y}\log X\sum_p\phi_h(y-\log p)-1\right|dy=o(1).
$$
In using the quoted relative approximations one can bound the integral of the positive main sum by (3). Inside this block the expression $e^{-y}\sum_p\phi_h(y-\log p)$ is the actual $\lambda(e^y)$ except for contributions near its ends, where the neighboring blocks use different bandwidths. Only $O(H_X)$ primes can contribute to this discrepancy and each spread has total mass one. Substituting $v=e^y$ proves (2).

## 3. Placing entries on this ruler

Use mass $z=F(t)$ as coordinate and let $t=t(z)$ be its increasing generalized inverse. A uniform point on an interval of mass maps to the restricted measure $dF$ divided by the mass. Flat parts of $F$ have only a null set of associated mass coordinates.

For each dyadic group take the next $M_X$ units of mass, in order. The image of the interior is contained in
$$
[X-O(H_X),2X+O(H_X)].
$$
This follows from the support of individual spreads and the cumulative mass of the preceding groups. The restriction of $dF$ to this mass range differs from $dF_X$ by $O(H_X)$ in total variation. Only the overlapping edge regions can exchange mass between groups. If neighboring supports have a gap the cut may be taken anywhere in it.

The following placements use consecutive cells of integer length $l$ in that mass range, with $l\ll\log X$. The number of points assigned per cell equals $l$, so the total discrepancy from $F$ is $O(\log X)$ before any ordinary-coordinate shifts. The sum of the squares of cell lengths in the group is $O(M_X\log X)=O(X)$. This will allow independent random changes of a whole cell.

### 3.1. Encoding any stationary law

First take a cyclic list of $l$ strictly positive gaps with sum $l$. Place $l$ points accordingly on a circle of length $l$ and rotate by a uniform random amount. Read them on the cell by cutting at its left endpoint. Their expected measure is ordinary length there, for every choice of the cyclic list. We may also move each point by an independent continuous displacement modulo $l$ of magnitude at most $\epsilon_l$, with $\epsilon_l\to0$ smaller than one tenth of the shortest gap. This maintains the expected measure. Only a cyclic shift of order is possible and each cyclic gap changes by at most $2\epsilon_l$. Take all choices independent across cells.

Here are the cyclic lists needed for a prescribed stationary law $\mathcal L$ with finite mean at most one. For each $l$ there exist lists such that the empirical laws of any fixed number of successive cyclic gaps tend weakly to the corresponding marginals of $\mathcal L$ as $l\to\infty$.

* To construct them, take many independent stretches of length $r=\lfloor l^{1/4}\rfloor$ from $\mathcal L$, concatenate $\lfloor l/r\rfloor$ stretches and fill the fewer than $r$ leftover places with zeroes. Truncate each coordinate at $r$. For any fixed number $k$ of adjacent coordinates and bounded continuous test, windows crossing joins form a proportion $O(k/r+r/l)$. For the others stationarity gives the right limiting expectation by dominated convergence. The variance of the empirical average is $O_k(r/l)$ for a fixed bounded test, by independence of the stretches. The empirical first moment converges in probability to the first moment of the law, since the variance for the truncated coordinates is $O(r^3/l)$.
* Use a countable convergence-determining family of bounded Lipschitz tests in the finite dimensions. For any finite initial list good realizations exist for all large $l$. Increase the number of tests and accuracy requirements slowly by a diagonal argument. This gives deterministic choices for all $l$ with the asserted limits and first moments.
* Add $1/l$ to every gap and, if the resulting mean exceeds one, divide all gaps by that mean. These changes have mean absolute size tending to zero. If the sum is below $l$, put the missing amount into just one gap. For fixed $k$ this last step changes at most $k$ cyclic windows. We have obtained the required positive gaps of exact mean one.

Use cell lengths $l=\lfloor\log X\rfloor$ and merge any remainder into the last cell so its length is at most twice this. Cutting, rotating and joining the cells changes at most $O(k)$ windows per cell, a negligible fraction. Therefore the required convergence holds in the mass coordinate.

In ordinary distances, for consecutive selected points $t_i,t_{i+1}$ in $[X,2X)$, the difference between the mass gap and $(t_{i+1}-t_i)/\log X$ is bounded by
$$
\int_{t_i}^{t_{i+1}} |\lambda(v)-1/\log X|\,dv.
$$
These intervals have disjoint interiors. Hence the average of the absolute differences tends to zero by (2). The mass groups and the actual dyadic intervals differ by $O(H_X+\log X)$ entries at the ends, a negligible proportion. Replacing $\log X$ by $\log t_i$ changes the average by $o(1)$ using telescoping of ordinary lengths. Apply this to each coordinate of any fixed consecutive window and discard the boundary windows. This proves the gap-law assertion.

### 3.2. Gaps tending to infinity, or long runs with difference two

We use a different placement. Number the cells consecutively across group boundaries. Let $U_i$ be independent uniforms in $[0,1]$ and $C$ the cumulative distribution of the sum of two such uniforms. Use one center at relative position
$$
R_i=C(U_i+U_{i+1})
$$
inside the $i$-th cell. Each $R_i$ is uniform. The even positions form an independent family, as do the odd positions. Crucially $|R_i-R_{i+1}|\le3/4$. Indeed the arguments differ by at most one and the triangular density of the sum assigns at most $3/4$ to any interval of length one. Thus successive centers have mass separation at least $\min(l_i,l_{i+1})/4$.

For diverging gaps take cells of length one. By (2) the corresponding ordinary separation tends to infinity. For the runs use the growing cell lengths of §3.1 and map each center to $v=t(z)$. Put down the $l_i$ labels
$$
v,\ v+2,\ \ldots,\ v+2(l_i-1).
$$
By (2) the separation of successive centers in ordinary units divided by $l_i$ tends to infinity, since successive lengths have bounded ratios. Thus the runs are eventually disjoint and the distance between runs tends to infinity. The number of inter-run gaps is a vanishing fraction of the number of labels. The final displacement is $O(\log X)$, so it changes the cumulative block count by $O(\log X)$, using boundedness of $\lambda$ and the pre-displacement error of one cell.

## 4. The zeta functions and the product counts

The first bound in (1) follows from the placements. Partial summation and summing over powers as in [the simpler example](same-frequencies-opposite-gaps.md#2-the-placements) give the second, since $\sum_{j\ge1} j^{-4}<\infty$. The holomorphic nonzero quotient follows by integrating the first bound and then including all powers as in [the inverse argument](what-the-two-counts-determine.md#3-how-two-different-counts-force-local-agreement).

To prove the third bound, apply the [transfer argument in §4](same-frequencies-opposite-gaps.md#4-why-the-multiplicative-count-remains-accurate). We verify its two estimates. For the random fluctuations the cell square sum is $O(X)$ and the cells are either independent or independent within each parity. A cell contributes $O(l)$ after normalization by $X^\sigma$, with derivatives $O(l\log X)$. This gives (4) of that argument without change.

For the expectation, both the cyclic placements and the individual centers in unit cells have mean measure exactly $dF$ in ordinary units with the relevant mass restriction. Up to $O(H_X X^{-\sigma})$ on the group we may integrate against $dF_X$ instead. Subtracting the ordinary prime sum gives the multiplier
$$
B_X(v,s)=\int e^{-s h_X u}\phi(u)\,du-1,
$$
independent of $v$. This satisfies (5) of the transfer argument.

For the runs, set $L=\lfloor\log X\rfloor$. The exceptional merged cell costs $O(L X^{-\sigma})$ if we calculate its expected measure using the averaging operator for length $L$ instead. On the other cells the expectation against a function $f$ is the integral of
$$
\frac1L\sum_{j=0}^{L-1} f(v+2j)
$$
against the corresponding restriction of $dF$. Replacing the group restriction by $dF_X$ therefore incurs the same allowed edge error. This time the multiplier for the prime sum is
$$
B_X(v,s)=\frac1L\sum_{j=0}^{L-1}\int
      (e^{h_X u}+2j/v)^{-s}\phi(u)\,du-1 .
$$
For $v\in[X,2X]$, put $a=2j/v$, $h=h_X$. Both the difference from one for each integral and the derivative $v\partial_v$ applied to that integral are $O((2+|\Im s|)h)$ by direct differentiation, with $a=O(h)$. To bound the latter uniformly in height use the identity
$$
v\partial_v(e^{hu}+a)^{-s}
=-(a/h)e^{-hu}\partial_u(e^{hu}+a)^{-s}.
$$
Integrate by parts onto $e^{-hu}\phi(u)$. This is $O(1)$, and the integrand before differentiation is bounded as well. Thus (5) of the transfer argument applies to every placement. That proof gives almost surely
$$
N_Q(x)=a_Qx+O_\epsilon(x^{1/2+\epsilon})
$$
with a positive residue $a_Q$.

### Exact exponent and distinct products

At each large dyadic scale the expected number of labels within $X^{-1}$ of any ordinary prime in $[X,2X)$ is $O(1)$. Indeed the expected density is bounded. In the runs case this follows by averaging translations of each group's bounded density, with at most two adjacent mass groups relevant near a boundary and a separate term for its one merged cell. The union of the small neighborhoods has bounded length. By Markov and Borel–Cantelli at most $X^{1/2}$ entries lie in those neighborhoods eventually on dyadic scales, almost surely. Thus the visible mismatch exponent is 1. Apply the inverse lemma and the bin proof of (6) there, allowing $O(\log^3 X)$ boundary entries by (1). This proves the lower exponent $1/2$ for the mean absolute error.

For completeness we can normalize and impose uniqueness of products simultaneously. Start the spreading at a sufficiently large dyadic block and retain the earlier ordinary primes. Bounds on the discrepancy are uniform in the starting point. The residue formula of [§5 of the simpler construction](same-frequencies-opposite-gaps.md#5-independence-of-products-and-the-residue-at-1) shows $a_Q$ can be made close to one, and changing 2 to $(1-a_Q/2)^{-1}$ imposes density one. The exponent lower bound is unaffected.

In the cyclic placement, conditional on the rotations, the small independent displacements have densities. An individual coordinate may cross the cut, but one can partition its allowed positions at the cut, on each part of which the image under $t(z)$ is strictly increasing. This excludes any fixed nontrivial integer relation among logarithms with probability one. For a relation involving the adjusted first entry use the strict variation of the residue in any unused displacement, on each part separately.

For the centers of §3.2 every finite string of their mass coordinates has an absolutely continuous joint law. The sums of adjacent uniforms are the image of a vector with density under a full-row-rank linear map. Applying their cumulative distribution to each coordinate preserves absolute continuity since the derivative is positive in the interior. The centers in ordinary units also have a joint density by the inverse construction. Distinct shifts of the same center give distinct linear factors. Their product to nonzero integer powers is a nonconstant rational function of that center. Consequently no fixed relation among finitely many entries, excluding the adjusted first entry, occurs with positive probability.

For a relation involving the adjusted first entry, condition on every uniform except one far beyond the finite set of involved centers. Varying this uniform increases its two adjacent centers strictly in the interior and therefore decreases the pre-adjustment residue strictly. The relation has conditional probability zero. In each case there are just countably many potential relations. This proves the simultaneous assertions.

## 5. What survives the change

The systems agree with the ordinary weighted prime count to much finer precision than $\sqrt x$. A running total on a long window or the right-half-plane zeros alone cannot specify the small gaps, even with the product count controlled at the square-root exponent. Conversely, improving the product count to any fixed exponent below $1/2$ while keeping the divisor data would force agreement with the ordinary prime locations apart from a power-saving exceptional set by the inverse lemma.

The inputs beyond the arithmetic of these placements are the explicit formula, RH, and random approximation of generalized prime measures. For the latter compare [Broucke and Vindas](https://arxiv.org/abs/2102.08478). We impose correlated placements within the cells while retaining the mean measure and the concentration estimate. No conclusion about the actual limiting gap law of ordinary primes is needed.
