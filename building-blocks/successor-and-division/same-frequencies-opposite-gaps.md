# The same zeta zeros can coexist with opposite answers about pairs two apart

**17 December 2026 · Research draft, written proof for review.** We use the proved Riemann hypothesis in a growth estimate, as specified in §3. See [the shorter Lean proof checks](https://math.mit.edu/~drew/shortgrh/) and [the independent OpenAI proof checks](https://math.mit.edu/~drew/erh/). This is a result about alternative multiplicative systems with real generators. It leaves the ordinary twin-prime conjecture open. No external review, formalization or claim of priority is implied.

## 1. Two arithmetics

Start with the [two running counts](what-the-two-counts-determine.md). For an increasing list of real numbers $Q$ above 1, let $\pi_Q$ count the entries and $N_Q$ count the products with nonnegative integer exponents, including the empty product. Denote its Euler product by $Z_Q(s)$. A pair here means any two distinct entries, counted once, regardless of what lies between.

**Theorem 1.** There are two systems with all the following properties in common.

* All products of different exponent vectors are distinct.
* $|\pi_Q(x)-\pi(x)|\le1$ for every $x$.
* $Z_Q(s)/\zeta(s)$ extends holomorphically and without zeros to $\Re s>0$, with value 1 at $s=1$. Thus **every zero and pole** in that half-plane, including its multiplicity, agrees with the ordinary one.
* $N_Q(x)=x+O_\epsilon(x^{1/2+\epsilon})$ for every $\epsilon>0$. The exponent $1/2$ cannot be improved even for the mean absolute error on $[X,2X]$.
* The weighted counts of all powers satisfy
$$
\psi_Q(x)=\sum_{q^j\le x}\log q=\psi(x)+O(\log(2x)\log\log(3x)).
\tag{1}
$$

Their large entries have opposite behavior.

| System | Pairs at distance 2 |
|---|---|
| A | No two sufficiently large entries have distance anywhere in $[1.5,2.5]$. |
| B | Every sufficiently large entry has exactly one partner at distance 2. |

In particular the number of such pairs through $x$ in B is $\pi_Q(x)/2+O(1)$. The companion construction [prescribing a whole gap distribution](every-stationary-gap-law.md) allows a larger power of $\log x$ in the prime-count discrepancy and makes much stronger local changes.

The two systems do share very accurate large-scale information. For example, at all $X\le x\le2X$ and $X^\delta\le h\le X$ with fixed $0<\delta<1$,
$$
\frac{|(\psi_Q(x+h)-\psi_Q(x))-(\psi(x+h)-\psi(x))|}{\sqrt h}
\longrightarrow 0
$$
uniformly. Yet they disagree at distance two. This distinction matters when interpreting [Goldston and Montgomery's equivalence, as summarized by Chan](https://arxiv.org/abs/math/0206292), between strong pair correlation and certain short-interval variances under RH. Its range of windows does not include a fixed gap of two.

The same zeros are far less information than the same zeta function or the same functional equation. Multiplying by a zero-free factor changes the logarithmic derivative. The ordinary explicit formula contains further structure that is easy to lose if one keeps only the list of zeros.

## 2. The placements

Leave the small primes alone up to a sufficiently large fixed cutoff, then work with the remaining odd primes. All random choices across distinct groups are independent. Take smooth probability densities of bounded support, with no atoms.

**A.** Group any remaining pair $p,p+2$ together. Beyond 3 these pairs cannot overlap, since three consecutive odd numbers include a multiple of 3. All other primes form singletons. Choose an independent fair sign per group and opposite signs within a pair. Move each prime in its signed direction by an independent distance with the same smooth law supported in $[0.35,0.45]$. A distance two becomes a distance in $[1.1,1.3]$ or $[2.7,2.9]$. A distance of at least four stays above three. No two shifts can act on the cumulative count at the same cutoff.

**B.** Group consecutive remaining primes in pairs $p<r$. Choose $z=p$ or $r$ with equal probabilities, draw $U$ independently with a fixed smooth density supported in $[-0.1,0.1]$, and use
$$
z+U-1,\quad z+U+1.
$$
If $z=p$ the discrepancy compared with the old pair is 0 or $+1$ and extends at most 1.1 units to the left. If $z=r$ it is 0 or $-1$ and extends at most 1.1 units to the right. Beyond the interval $[p,r]$ overlaps with a neighboring pair can therefore only have opposite signs. The bound by one follows. Distinct groups almost surely create no extra pair at distance 2 by continuity. At most a bounded number of pairs straddle a cutoff since their centers come from distinct ordinary primes with displacements at most 0.1.

The bounded discrepancy implies the divisor agreement by [§3 of the inverse argument](what-the-two-counts-determine.md#3-how-two-different-counts-force-local-agreement). For $\theta_Q(x)=\sum_{q\le x}\log q$, partial summation gives $\theta_Q(x)-\theta(x)=O(\log(2x))$. Sum at $x^{1/j}$ for $j\ll\log(2x)$ to prove (1). The pole normalization will be imposed in §5.

In A every altered entry is at least 0.35 away from every odd prime. In B the altered entries are within 0.1 of even integers. Thus the discrepancy of the *individual locations*, at resolution $X^{-1}$, has exponent one for both systems. Lemma 2 and (6) of the inverse argument prove the lower bound $1/2$ for the mean error once the density is established.

## 3. A uniform estimate for the ordinary primes

We give the analytic details allowing control of the products. The locations in §2 make the disagreement about pairs elementary. Maintaining the accuracy of $N_Q$ is the more restrictive condition.

For $X\ge4$, $X\le y\le2X$ and $T=2+|t|$ we use
$$
\left|\sum_{X<p\le y}p^{-it}\right|
\ll \frac X T+\sqrt X\log(2X)\log(2XT). \tag{2}
$$
The single power of $\log T$ in this upper bound will be helpful. Here is a proof. Use the classical von Mangoldt explicit formula in its smooth version for a smooth test $g$ of compact support inside $(1,\infty)$,
$$
\sum_n\Lambda(n)g(n)=\int g(v)\,dv
-\sum_\rho\int g(v)v^{\rho-1}\,dv
-\int\frac{g(v)}{v(v^2-1)}\,dv . \tag{3}
$$
Zeros are counted with multiplicity. This follows by applying the logarithmic derivative of $\zeta$ to the Mellin transform and moving the line through 1, the nontrivial zeros and the negative even integers. Equivalently one can integrate the [von Mangoldt formula for $\psi$](https://www2.math.uu.se/~ast10761/analtalt08/www_notes.pdf#page=200) against $-g'$. We also use the classical unit-interval count of zeros $O(\log(2+|\gamma|))$ from Riemann–von Mangoldt.

Multiply $v^{-it}$ by a smooth cutoff for $(X,y]$ with transitions of length at most 1 and bounded first two derivatives of bounded $L^1$ norm. An interval of bounded length may be estimated directly. The endpoints cost $O(\log(2X))$ for the Mangoldt sum. The main integral is $O(X/T+1)$. At a nontrivial zero $\rho=1/2+i\gamma$, integration by parts zero, one or two times gives the bound
$$
\ll \sqrt X \min\left(1,\frac1{|\gamma-t|},\frac X{|\gamma-t|^2}\right).
$$
Sum first over $|\gamma-t|\le1$, then over unit intervals up to $X$, then use the last bound in the tail. The resulting total is $O(\sqrt X\log(2X)\log(2XT))$. This is where RH enters. Removing higher powers costs $O(\sqrt X\log(2X))$ by elementary counting or the Chebyshev bound. Partial summation to remove the logarithmic prime weight gives (2), with room to spare.

## 4. Why the multiplicative count remains accurate

We state a transfer argument also used in the companion note. Write $s=\sigma+it$ and fix $1/2<\sigma_0<1$, with $\sigma_0\le\sigma\le2$. The logarithm of the zeta quotient equals the difference of the two sums of $q^{-s}$ and $p^{-s}$, plus a bounded term from higher powers by absolute convergence in this strip. Initially this identity is on $\sigma>1$. The estimates below give locally uniform convergence of the differences in the whole strip.

**Fluctuations around the expected sum.** Collect terms on dyadic blocks of source primes $p\in[X,2X)$. In B, the selected endpoint supplies both terms and the unselected endpoint supplies none. For A the source is the original prime. On any one dyadic block the variables are independent by groups of size at most two even when a group straddles a boundary. Almost surely the centered sum on every such block is
$$
O\left(X^{1/2-\sigma}\sqrt{\log(2XT)}\right) \tag{4}
$$
uniformly in the strip. Indeed after multiplying by $X^\sigma$ each group is bounded by an absolute constant and there are $O(X)$ groups. Hoeffding's inequality on real and imaginary parts gives a tail bounded by $(2XT)^{-12}$ on increasing the constant. On dyadic height ranges $|t|\le U$, $U=2^j\ge2$, take a mesh of size $(XU)^{-3}$ in the real and imaginary coordinates, with the tail bound using $U$ for $T$. There are $O(U(XU)^6)$ mesh points. The sum of the failure probabilities over dyadic blocks and heights is finite. The derivatives of the normalized centered sum are $O(X\log(2X))$, so interpolation and Borel–Cantelli give (4) after adjusting a random constant. The sum over $X$ of (4) is $O_{\sigma_0}(1+\sqrt{\log T})$.

The same proof applies to independent groups of possibly varying sizes $l$ with total $\sum l^2\ll X$, each contributing $O(l)$ after normalization from entries in $[X/2,3X]$. A bounded number of independent subfamilies suffices, meaning independence within each subfamily.

**The expected sum.** For either placement its difference from the ordinary prime sum on the block equals
$$
\sum_{X\le p<2X}p^{-s}B_X(p,s),\qquad
B_X(v,s)=\int (1+u/v)^{-s}\phi(u)\,du-1,
$$
for a smooth compactly supported probability density $\phi$. In A take the symmetric displacement law. In B average the two translates by $\pm1$ of the density of $U$. The factor $1/2$ comes from the choice of the endpoint.

We use only the bound
$$
\sup_{X\le v\le2X}(|B_X(v,s)|+X|\partial_v B_X(v,s)|)
\ll \min(1,T H_X/X) \tag{5}
$$
with $H_X=1$ here. It holds also for a fixed power of $\log X$ in the applications below. The bound by $O(T/X)$ follows by differentiation. For the derivative bound independent of $T$ use $v\partial_v(1+u/v)^{-s}=-u\partial_u(1+u/v)^{-s}$ and integrate by parts against $\phi$.

Partial summation using (2) bounds the difference on the block by a constant times
$$
H_X X^{-\sigma}
+X^{1/2-\sigma}\log(2X)\log(2XT). \tag{6}
$$
In the main term use $X^{1-\sigma}T^{-1}\min(1,T H_X/X)\le H_X X^{-\sigma}$. To get a bound smaller than $\log T$, split at $X=\log T$ for large $T$. For $X\le\log T$ use the trivial $O(X^{1-\sigma_0})$, giving $O_{\sigma_0}((\log T)^{1-\sigma_0})$ after dyadic summation. Above the split the sum of (6) is $o_{\sigma_0}(\log T)$ because $\sigma_0>1/2$. Any added $O(H_X X^{-\sigma})$ per block is harmless.

Combining with (4) proves
$$
\log(Z_Q(s)/\zeta(s))=o_{\sigma_0}(\log T)
\quad (|t|\to\infty,\ \sigma_0\le\sigma\le2) \tag{7}
$$
for the branch fixed on the right. Take a countable sequence $\sigma_0\downarrow1/2$. RH also gives $\zeta(s)=O_{\sigma_0,\eta}(T^\eta)$ at $|t|\ge2$ for every $\eta>0$ there. For example apply Borel–Carathéodory to the zeta logarithm on discs about $2+it$ staying strictly to the right of the zeros, then interpolate with a smaller disc of bounded logarithm by the three-circles theorem, as detailed in [the deletion calculation](random-prime-deletion-exponents.md#2-a-single-split-for-the-deterministic-mean). Thus $Z_Q$ has subpower growth on each such strip away from its pole.

**Return to counts.** Let $a$ be the positive residue at 1. For clarity we avoid any spacing assumption on products in Perron inversion. Choose a nonnegative smooth probability density $w$ supported inside $[0,1]$, put $\delta=x^{-1}$ and take the two averages of $N_Q(xe^{\pm\delta u})$ against $w(u)\,du$. They bracket the count at $x$. On the line $\Re s=2$ their Mellin integrands are
$$
Z_Q(s)\frac{x^s}{s}\int_0^1 w(u)e^{\pm\delta s u}\,du .
$$
The last factor is $O_A((1+\delta |t|)^{-A})$ throughout the strip by repeated integration by parts. Inversion is absolutely convergent and the shift to $\sigma_0$ crosses just the pole at 1, giving $ax+O(1)$ there. The new integral is $O_{\sigma_0,\eta}(x^{\sigma_0+\eta})$ by (7) and the zeta bound. Taking $\sigma_0$ arbitrarily close to $1/2$ proves the required upper estimate for all $x$.

## 5. Independence of products and the residue at 1

The residue $a$ before normalization is the positive quotient at 1. Its logarithm is
$$
\int_{1}^{\infty}\frac{\pi_Q(x)-\pi(x)}{x(x-1)}\,dx,
$$
by partial summation with $-\log(1-1/x)$. It tends uniformly to zero when the starting point tends to infinity. Replace 2 by $(1-a/2)^{-1}$, which lies between 1.9 and 2.1 for sufficiently late starts. This changes the residue to 1 as in [the normalization argument](what-the-two-counts-determine.md#d-normalization-and-uniqueness). It preserves the count bound by one since the new discrepancy is confined to a disjoint small interval. The finite Euler change preserves (7) and all large-entry properties.

Conditional on the signs or endpoint choices, each independent continuous displacement used in A controls one label. In B it controls two separated labels. Any nonempty finite product of integer powers of those two labels is a nonconstant rational function of their common displacement, by its distinct zeros or poles. Thus a putative nontrivial relation between labels excluding the new first label has probability zero, unless it uses only the unchanged ordinary primes, in which case it is impossible. If the relation involves the new first label, condition on all but one unused displacement far out. The residue before adjustment is strictly monotone in this displacement, since the corresponding labels increase together. This again gives probability zero. Countably many possible relations complete the proof.

## 6. A finite test with exact arithmetic

The [reproducible program](../../certificates/prime-birth/two_hidden_lists.py) uses a grid of thousandths, with the first two primes unchanged. It checks the block-count bound at every change of either list and enumerates all products through the cutoff by exact integer arithmetic. A separate multiplication of geometric series over rational numbers checks the full histogram through 1,500. Run from the repository root with Python 3.

~~~sh
python3 certificates/prime-birth/two_hidden_lists.py 1048576
~~~

The following counts exclude entries 2 and 3 from the pair test.

| List through 1,048,576 | Entries above 3 | Maximum cumulative difference | Pairs exactly 2 apart | Pairs from 1.5 to 2.5 apart |
|---|---:|---:|---:|---:|
| Ordinary | 82,023 | 0 | 8,534 | 8,534 |
| A | 82,023 | 1 | 0 | 0 |
| B | 82,024 | 1 | 41,031 | 44,224 |

The rational grid can produce accidental additional pairs or coincident products. We count entries and exponent vectors with multiplicity in the test. The theorem uses continuous random variables, and the finite program does not impose the normalization in §5. Its output also reports the limiting slope of each **finite** modification followed by ordinary primes and errors relative to that slope. The finite counts illustrate the placements. They are separate from the proof of the infinite assertion.

## 7. Context

The construction uses the random approximation method for generalized primes, in particular the control of exponential sums developed by [Broucke and Vindas](https://arxiv.org/abs/2102.08478). Here each group is designed to enforce a local pattern. Smoothing its marginal distribution controls its mean in (5), and the remaining fluctuations are handled by (4). Compare [examples of well-behaved Beurling systems](https://arxiv.org/abs/2309.01567). The ordinary zeta function provides the reference spectrum throughout.
