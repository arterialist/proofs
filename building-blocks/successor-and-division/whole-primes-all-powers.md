# Choosing whole primes to reproduce the signal of all prime powers

**16 December 2026 · Research draft.** This starts from the counting-and-division experiment in [the original notes](../../ORIGINAL_IDEA.md). The arguments below are proposed deductions. They have no independent proof check or priority claim. The external inputs are the proved RH and the integer abc inequality. See the [shorter RH proof checks](https://math.mit.edu/~drew/shortgrh/), the [separate OpenAI ERH checks](https://math.mit.edu/~drew/erh/) and the [classical abc checks](https://math.mit.edu/~drew/abc/).

## 1. What the construction does

Choosing 3 once commits us to seeing it again at 9, 27, 81 and so on. We want to choose a thin list of ordinary primes, make that commitment **without exceptions**, and have the total resemble a fractional version of the original prime signal. The question is how much accuracy one loses by doing this.

For a fixed $0<\kappa<1/2$ write $\alpha=1-\kappa$, $\tau=1/2-\kappa$. Consider the two counts
$$
\Pi_S(x)=\sum_{p^j\le x,\ p\in S}\frac1j,\qquad
V(x)=\sum_{p^j\le x}\frac{p^{-j\kappa}}j,\qquad j\ge1 .
$$
The weight on a selected prime is one unit, on its square half a unit, on its cube a third. In the target, an event at time $n$ also gets the factor $n^{-\kappa}$. Choosing a prime with probability $p^{-\kappa}$ would give a square the wrong average weight, $p^{-\kappa}/2$ instead of $p^{-2\kappa}/2$. Every power after the first has this problem.

**Theorem A.** There is an actual set of primes $S$ with
$$
\boxed{\ \limsup_{x\to\infty}|\Pi_S(x)-V(x)|\le3/4.\ }
\tag{1}
$$
Any list has limit superior at least $1/2$. A simple rule using only events through the current integer gives $25/24$ in place of $3/4$. The stronger construction reserves some choices in advance. These are asymptotic bounds. There is no assertion here that $3/4$ is best.

The equivalent size measurement is the log increase of the least common multiple at each event. Put
$$
\psi_S(x)=\sum_{p^j\le x,\ p\in S}\log p,\qquad
\psi(x)=\sum_{p^j\le x}\log p.
$$
Multiplying the event measures by $\log n$ or by $n^\kappa\log n$ gives
$$
\begin{aligned}
\psi_S(x)&=\sum_{n\le x}n^{-\kappa}\Lambda(n)+O_\kappa(\log x),\\
\sum_{p^j\le x,\ p\in S}p^{j\kappa}\log p
&=\psi(x)+O_\kappa(x^\kappa\log x).
\end{aligned}
\tag{2}
$$
Both orders are best possible for a list with infinitely many selected primes, by the jumps at those primes. These statements follow by partial summation from bounded discrepancy in (1). Conversely the target jumps at primes are $o(1)$, while selecting a prime gives a jump $1-o(1)$ in the difference of the two counts. A finite list cannot keep up with $V$. This proves the lower bound $1/2$.

In particular the sparse list recovers $(\psi(x)-x)/\sqrt{x}$ with an additive error tending to zero when reweighted as in (2). Even the sign of the fluctuation is then recovered wherever its normalized magnitude stays above a fixed positive number. The list is deliberately constructed from the primes, so this is a representation theorem. It is not an algorithm for finding primes without prior knowledge of their locations.

The same list also has
$$
\psi_S(x)=\frac{x^\alpha}{\alpha}
 +O_\kappa(x^\tau\log^2 x),\qquad
\#(S\cap[1,x])\sim\frac{x^\alpha}{\alpha\log x},
\tag{3}
$$
by partial summation using RH and the prime number theorem. The count of squares and higher powers is $O(\sqrt x\log x)$ even without using sparsity, enough for the second assertion. In either direction the transformation of the errors in (2) is by partial summation. For $0<\kappa<1/2$ the first estimate of (3), given (2), recovers the RH bound $O(\sqrt x\log^2 x)$ for $\psi(x)-x$. The construction here already uses RH.

There is a second, separate question. Remove all multiples of these selected primes. How evenly spaced are the surviving integers? [The next note](whole-prime-spectrum-and-counts.md) shows why agreement to bounded error in this experiment still permits a full interval of different counting exponents.

## 2. Choosing at primes and following through at all their powers

Keep $d=\Pi_S-V$, initially zero. Visit integers in increasing order.

* At $p^j$, $j\ge2$, add $(\mathbf1_{p\in S}-p^{-j\kappa})/j$ to $d$. There is no choice.
* At $p$ first subtract $p^{-\kappa}$. If $p$ is an eligible prime and the result is below $-\theta$, select $p$ and add 1.
* All other integers do nothing.

For the simple running rule take every prime eligible and $\theta=25/24$. For the stronger existence assertion use $\theta=3/4$ and the eligible list in §3. These rules each have infinitely many eligible primes. In the stronger construction every sufficiently long group of consecutive primes of comparable size $X$ contains an eligible one as soon as the group size exceeds $C\log^6 X$.

## 3. Reserving compatible choices

The purpose of the restriction is to keep different powers of two selected primes from arriving in the same short interval. For earlier $r$ and later $p$, the following pairs are declared incompatible.
$$
\begin{array}{c|l|l}
& t&\text{incompatible when}\\ \hline
\text{first test}&r^{k/2},\ k\ge3& |p-t|\le\frac12\log^2 t\\
\text{second test}&r^{k/3},\ k=4,5&|p-t|\le t^{-1/2}\log^2 t
\end{array}
$$
Both primes here are above a sufficiently large fixed cutoff. We will arrange that eligible primes have no such pairs. The first test involves infinitely many possible later powers for each $r$, which is why we give the counting details.

In each dyadic interval $[P,2P)$ above the cutoff, partition consecutive primes into groups of sizes between $B_P=\lceil\log^6 P\rceil$ and $2B_P$, merging a short leftover group. The prime number theorem suffices for this. In each group choose **one** eligible prime uniformly, independently between groups. An incompatible pair lies in distinct groups for large cutoff since its members have very different sizes. Regard the event of choosing that pair as bad. Its probability is $1/(n_1 n_2)$ for group sizes $n_1,n_2$.

We use a simple gap consequence of [integer abc](https://math.mit.edu/~drew/abc/). Distinct prime powers $r^k,t^\ell$ of size comparable to $Y$ cannot be within $O(\sqrt Y\log^2 Y)$ for large $Y$ when $1/k+1/\ell\le 1/2-\eta$ and $\eta>0$ is fixed. Their bases must be different since distinct powers of one prime are separated by at least a factor two. Applied to the smaller power plus the difference giving the larger one, abc would give
$$
Y\ll_\epsilon (rt\, |r^k-t^\ell|)^{1+\epsilon}
\ll (Y^{1-\eta}\log^2 Y)^{1+\epsilon},
$$
a contradiction for fixed small $\epsilon$. The bound is uniform in the exponents.

For each individual prime $p$, the sum over its incompatible neighbors of the reciprocals of their group sizes is uniformly small when the initial cutoff is large. For neighbors larger than $p$, the first test costs
$$
\ll \sum_{k\ge3} (1+(k\log p)^2)(k\log p)^{-6}
\ll (\log p)^{-4},
$$
and the second costs $O((\log p)^{-6})$. For smaller neighbors in the first test, the powers $r^k$ have to be within $O(p\log^2 p)$ of $p^2$. There is at most one for each of $k=3,4$ by spacing, and at most one with $k\ge5$ by the gap consequence with $Y=p^2$ and $\eta=1/10$. Similarly each of the two exponents in the second test gives at most one smaller neighbor. Thus the cost from smaller neighbors is at most five times the maximum reciprocal group size.

Give each bad event twice its probability as a parameter. For any group, the sum of parameters of events using it is twice the average over its primes of the neighbor sums just bounded. Make this less than $1/4$. Events can only be dependent through a shared group. For each event the product of one minus the parameters of its neighbors is at least $1/2$, since their sum is at most $1/2$. The [asymmetric Lovász local lemma, Theorem 13.10](https://jhc.sjtu.edu.cn/~kuanyang/teaching/CS0901/2024/notes/lec13.pdf) now gives an assignment avoiding any finite list of bad events. By compactness of the product of the finite choice sets, or diagonal subsequence extraction, a single assignment avoids all of them. Use those representatives as the eligible list. No effective bound for the starting cutoff is required.

## 4. Supply of primes and spacing of repeated appearances

Consider intervals $I=(X,X+H]$ with $H=\sqrt X\log^2 X/8$. All estimates in this section are uniform as $X\to\infty$ with $\kappa$ fixed.

**There are many eligible opportunities.** By [Schoenfeld's explicit bound verified from RH](https://math.mit.edu/~drew/shortgrh/), the change in $\psi$ over $I$ is at least
$$
\left(\frac18-\frac{1}{4\pi}+o(1)\right)\sqrt X\log^2 X .
$$
There are $O(\log^2 X)$ squares in this interval and at most one $j$-th power for each $j\ge3$ once $X$ is large, hence their total weight is $O(\log^3 X)$. This gives $\gg H/\log X$ primes. At least $\gg H/\log^7 X$ are eligible even in the restricted construction. The rise of $V$ from these primes tends to infinity since $\kappa<1/2$. The rise of $V$ from all powers with $j\ge2$ in $I$ is $O(X^{-\kappa}\log^2 X)=o(1)$.

Between consecutive eligible primes at size $X$ the rise of $V$ is $O(X^{-\kappa}\log^6 X)=o(1)$. This follows by the group size and the preceding bound on the total number of higher powers, since the gap is at most $O(H)$. This last point explains the use of reserved representatives. Merely discarding every prime on a sparse forbidden list could leave many consecutive prime indices unavailable.

**The deficit stays small.** At each eligible prime the rule restores $d$ to at least $-\theta$ unless the value before selection was below $-1-\theta$. Since the fall between consecutive opportunities is $o(1)$, any initial deficit is eventually cleared and the lower bound is maintained thereafter at eligible primes. Between them $d\ge-\theta-o(1)$. In particular immediately after any sufficiently large selection,
$$
1-\theta-o(1)\le d<1-\theta .
\tag{4}
$$
Before the next selection, $V$ must therefore rise by at least $1-o(1)$. Each unit step at comparable size $Y$ adds at most $Y^{-\kappa}$ times a constant to $V$. Two consecutive selected primes of comparable size $Y$ must be separated by $\gg Y^\kappa$.

**How many repeats can arrive together?** The interval $I$ contains at most one selected square. Two square bases would differ by $O(\log^2 X)$, contradicting the last spacing assertion. For $j\ge3$ the interval contains at most one $j$-th power for each $j$ even without selection. By the abc gap consequence in §3, there can be at most one exponent at least 4 among the selected powers in $I$. Indeed for two distinct exponents at least 4 their reciprocals sum to at most $1/4+1/5<1/2$. Thus the total of all selected repeats in $I$ is at most
$$
C_0=1/2+1/3+1/4=13/12.
$$

In the restricted construction this improves to $C_0=1/2$. If $p^2$ and $r^k$, $k\ge3$, both occur there, then $r<p$ and
$$
|p-r^{k/2}|\le (1/4+o(1))\log^2(r^{k/2}),
$$
which the first test excludes. If $p^3$ and $r^k$, $k\ge4$, both occur, $k=4,5$ is excluded by the second test since
$$
|p-r^{k/3}|\le (3/8+o(1))(r^{k/3})^{-1/2}\log^2(r^{k/3}).
$$
For $k\ge7$ use the gap consequence with $1/3+1/7<1/2$. For $k=6$ both numbers are cubes and the spacing of cubes suffices. In these comparisons both bases are above the initial cutoff, since in the restricted construction no smaller primes were selected.

**The excess stays small.** Immediately after a selection $d<1-\theta$. Up to the next one, split the intervening interval into consecutive intervals of the form $I$ and a final partial interval. On each full interval without a selection $d$ decreases by at least one for large starting points, since $V$ increases by more than $1+C_0$. In a partial interval it rises by at most $C_0$. There must be infinitely many selections, by the same estimates and the deficit bound. Hence eventually
$$
-\theta-o(1)\le d\le 1-\theta+C_0.
$$
Taking $\theta=(1+C_0)/2$ proves both assertions of Theorem A.

## 5. The exact analytic consequence of any bounded discrepancy

For a general list satisfying $\Pi_S(x)-V(x)=O(1)$, use $D_0(x)=\Pi_S(x)-V(x)$. The integral
$$
L(s)=\int_{1^-}^\infty x^{-s}\,dD_0(x)
=s\int_1^\infty D_0(x)x^{-s-1}\,dx
\tag{5}
$$
is analytic for $\Re s>0$. The first integral is taken in increasing order and converges locally uniformly there. With $Z_S(s)$ the Dirichlet series of integers avoiding the primes in $S$, the Euler logarithms on $\Re s>1$ give the exact identity
$$
\boxed{\quad Z_S(s)=\frac{\zeta(s)}{\zeta(s+\kappa)}\exp(-L(s)).\quad}
\tag{6}
$$
It continues $Z_S$ meromorphically throughout $\Re s>0$. Its pole at 1 has the usual survivor density as residue. All other poles in this region are at $\tau+i\gamma$, with the exact multiplicities of the nontrivial zeros $1/2+i\gamma$ of the ordinary zeta function. Indeed by RH the numerator zeros are on a different line and the exponential has no zeros. The simple real zero is at $s=\alpha$. This conclusion holds for every bounded-discrepancy schedule without any randomness assumption.

This captures all powers at once. The logarithm of the product over a chosen prime contains all the terms $p^{-js}/j$. It is these terms that the two event counts in §1 match. The identity (6) alone does not give the error of the sharp count. [The range and frequency results](whole-prime-spectrum-and-counts.md) explain the distinction.

### An inverse formula for the target

Let $\mu$ be the Möbius function. The signed count of prime choices suggested by the target is
$$
U(x)=\sum_{k\ge1}\frac{\mu(k)}{k}V(x^{1/k})
=\sum_{p^j\le x}\frac1j\sum_{k\mid j}\mu(k)p^{-j\kappa/k}.
\tag{7}
$$
Terms with argument below 2 vanish. For any such function $A$ the two operations $\sum_k A(x^{1/k})/k$ and $\sum_k \mu(k)A(x^{1/k})/k$ undo each other by the divisor sum of $\mu$. In particular if $\pi_S(x)$ counts the selected primes, then
$$
\pi_S(x)-U(x)=\sum_{k\ge1}\frac{\mu(k)}{k}D_0(x^{1/k})
=O(\log\log(3x)).
\tag{8}
$$
A prime contributes $p^{-\kappa}$ to $U$, a square contributes $(p^{-2\kappa}-p^{-\kappa})/2$ and a cube contributes $(p^{-3\kappa}-p^{-\kappa})/3$. Negative instructions at powers are why term-by-term rounding of (7) could request a reversal of an earlier decision. The running rule delays later selections instead.

## 6. A finite check

Run [prime_power_shadow.py](../../certificates/prime-birth/prime_power_shadow.py) with the arguments below. These are numerical experiments, separate from the existence proof. The simple running rule needs no reserved list. The default experiment uses a local attempt to avoid incompatibility, with an override for deficits, described below.

~~~sh
python3 certificates/prime-birth/prime_power_shadow.py --bits 28 --unguarded
python3 certificates/prime-birth/prime_power_shadow.py --bits 28
~~~

The following values are for the **simple running rule**. The minimum and maximum of $d$ and the largest absolute discrepancy in the first line of (2) are over $2^{27}<x\le2^{28}$. The selected total is through $2^{28}=268{,}435{,}456$.

| $\alpha$ | Selected primes | Minimum $d$ | Maximum $d$ | Largest weighted error |
|---:|---:|---:|---:|---:|
| 0.6 | 10,804 | −1.0417 | 0.4511 | 18.619 |
| 0.8 | 382,973 | −1.0506 | 0.4105 | 17.936 |
| 0.9 | 2,350,316 | −1.1137 | 0.3830 | 18.213 |

The alternative experiment uses $\theta=3/4$. At each prime it checks incompatibility only with the primes already selected. A marked prime can still be selected when the provisional value of $d$ is below $-3/4-p^{-\kappa/2}$. Without that override a finite test had large early deficits. With it, at $\alpha=0.9$ the minimum over $2^{26}<x\le2^{27}$ rose from about $-11.99$ to $-1.16$. The argument of §4 gives this variant a lower bound $-3/4-o(1)$ by the availability of the override at **every** prime, and upper bound $1/4+13/12=4/3$ by the general repeat estimate. It does not justify a $3/4$ upper bound for the variant. The restricted list of §3 is an existence proof and was not simulated.

The scan uses floating point. For cutoffs through 8,192 a second implementation factors candidates by trial division, compares the decisions of the alternative rule with those of a direct test against every earlier selection and checks (7) by a separate summation. The largest run is an illustration, without a rounding-error certificate.

[From the original idea to clocks](counting-projection-and-tensors.md) · [How much of the integer count is determined?](whole-prime-spectrum-and-counts.md)
