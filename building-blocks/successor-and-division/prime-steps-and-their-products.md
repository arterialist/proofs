# Prime steps and their products

**16 December 2026 · Research draft.** The [original question](../../ORIGINAL_IDEA.md) asks what changes when counting reaches a number that earlier multiplication could not produce. Here the observations are the extra readings a new remainder clock makes possible. The Riemann hypothesis (RH) is a proved input. See the [Alpöge–Claude verification record](https://math.mit.edu/~drew/shortgrh/) and the [OpenAI verification record](https://math.mit.edu/~drew/erh/). The deductions below have not been independently refereed or formalized.

## 1. The question in simple terms

Put a clock with $n$ positions on the table at step $n$. It tells you the remainder of a hidden integer on division by $n$. Suppose you have all the earlier clocks. How many different readings could the new clock give you?

At 5 there are five possibilities. At 6 you already know the answer from 2 and 3. At 8 you get two possibilities because the 4-clock already tells you half the story. Measure the extra information by taking the natural logarithm of the number of possibilities. Call this the **gain** at each step.

Now make two lists.

* On the first list put the gain at step 5 under 5, the gain at 8 under 8, and so on.
* On the second list take two steps, multiply their positions and multiply their gains. Thus the ordered choices $(5,8)$ and $(8,5)$ each put $(\log 5)(\log 2)$ under 40. Include repeated choices such as $(5,5)$.

Look around a large number $x$. Give events near $x$ more weight, tapering to zero at $x/2$ and $2x$. Subtract the smooth trend from each list and put them on comparable scales. Here is the conclusion.

**RH fixes the scale. Simplicity would fix the relationship.** Each list has a bounded deviation on its own square-root scale, with an extra logarithm for the pairs. If every nontrivial zero occurs once, the deviations become exact opposites up to an error tending to zero. If even one zero occurs twice, some discrepancy persists arbitrarily far out. Any repeated zero contributes positively to the largest recurring discrepancy.

Counting gives the order of the observations. Multiplying combines two observations into one. This test uses both operations and the same gain at every stage. It requires no catalogue of zeta zeros.

## 2. Precise statement

Let $M_n=\operatorname{lcm}(1,\ldots,n)$, $M_0=1$, and
$$
\Lambda(n)=\log(M_n/M_{n-1}).
$$
Two integers agree on all earlier clocks exactly when they differ by a multiple of $M_{n-1}$. Taking these multiples modulo $n$ gives $n/\gcd(n,M_{n-1})=M_n/M_{n-1}$ distinct readings. Thus $\Lambda(n)$ is $\log p$ at $n=p^j$ for $j\ge1$ and zero elsewhere. It is the usual von Mangoldt function.

Use the continuous weight
$$
h(y)=\max(0,\min(2y-1,\,2-y)),\qquad H=\log2.
$$
We apply it to $y=x/n$. Set, for $x>1$,
$$
S(x)=\frac{\sum_n h(x/n)\Lambda(n)-Hx}{\sqrt{x}},
$$
$$
P(x)=\frac{\sum_{a,b\ge1}h(x/(ab))\Lambda(a)\Lambda(b)
-Hx(\log x+\tfrac32H-1-2\gamma_{\rm E})}{\sqrt{x}\log x}.
$$
Here $\gamma_{\rm E}$ is Euler’s constant. Write $\gamma$ for a **distinct signed** ordinate of a nontrivial zero $\rho=1/2+i\gamma$ of the Riemann zeta function and $d_\gamma$ for its multiplicity. Set
$$
c_\gamma=\left|\frac{1-2^{1/2-i\gamma}}{1/2+i\gamma}\right|^2>0,\qquad
C=\sum_\gamma c_\gamma d_\gamma
=\log\frac{27}{4\pi}-\gamma_{\rm E}.
$$
The constant was evaluated [from the two halves](finite-count-and-zero-multiplicity.md#3-how-much-changes-as-the-survival-probability-falls). Its use here will follow from the transform of the weight.

**Theorem 1.** As $x\to\infty$ through all real values,
$$
S(x)=-\sum_\gamma c_\gamma d_\gamma x^{i\gamma}+o(1),
\qquad
P(x)=\sum_\gamma c_\gamma d_\gamma^2 x^{i\gamma}+o(1).
\tag{1}
$$
The series converge absolutely and uniformly in $\log x$. In particular
$$
\boxed{
\limsup_{m\to\infty} \big(P(2^m)+S(2^m)\big)
=\limsup_{x\to\infty}|P(x)+S(x)|
=\sum_\gamma c_\gamma d_\gamma(d_\gamma-1).}
\tag{2}
$$
Consequently the following are equivalent.

* All nontrivial zeros are simple.
* $P(x)+S(x)\to0$ through all real $x$.
* $\limsup_{m\to\infty}(P(2^m)+S(2^m))\le0$.
* $\limsup_{m\to\infty}P(2^m)\le C$.

The right side of (2) is also $C(\operatorname{Var}R-1)/2$, where $R$ is the rescaled time drawn from the [limiting energy distribution](prime-interactions-and-random-cycles.md#5-a-separate-count-and-a-test-for-repeated-zeros). This identifies the same excess in two different measurements. The first is a largest recurring imbalance after multiplying clock steps. The second is extra dispersion in the time at which a weighted count changes.

**Why doubling suffices.** For any finite list of real frequencies there are arbitrarily large integers $m$ with all $e^{imH\gamma}$ simultaneously as close to 1 as desired. Partition the finite torus into small boxes. Infinitely many of the points fall in one box, so differences of their indices can be arbitrarily large and give returns near the identity. The omitted tail costs at most its absolute sum. Apply this to a series with nonnegative coefficients, for which the reverse bound is the triangle inequality. This proves (2) and the last equivalence from (1). No independence of zero ordinates or numerical cutoff is assumed.

## 3. More than two factors

For $k\ge1$ use ordered lists of $k$ steps and write $D(s)=-\zeta'(s)/\zeta(s)$. For $\Re s>1$, $D(s)=\sum_n\Lambda(n)n^{-s}$ by the Euler product. Use
$$
K(s)=\frac{(1-2^{1-s})(1-2^s)}{s(1-s)},\qquad
B_k(x)=\operatorname{Res}_{s=1}\,x^sK(s)D(s)^k.
$$
Here and below the removable singularities of $K$ are filled in. The residue is $x$ times a polynomial in $\log x$ of degree $k-1$, determined by the first terms of the Laurent series at 1. Define
$$
P_k(x)=\frac{(k-1)!}{\sqrt x(\log x)^{k-1}}
\left(\sum_{n_1,\ldots,n_k} h(x/(n_1\cdots n_k))
\prod_{j=1}^k\Lambda(n_j)-B_k(x)\right).
$$
Then $P_1=S$ and $P_2=P$.

**Theorem 2.** For every fixed $k\ge1$,
$$
(-1)^kP_k(x)=\sum_\gamma c_\gamma d_\gamma^k x^{i\gamma}+o(1).
\tag{3}
$$
Let $M_k=\limsup_{m\to\infty}(-1)^k P_k(2^m)$. These numbers are the moments $\sum_\gamma c_\gamma d_\gamma^k$ and $M_1=C$. Their successive ratios are nondecreasing by Cauchy–Schwarz, and
$$
\lim_{k\to\infty} M_k^{1/k}=\sup_\gamma d_\gamma
$$
with infinity allowed. The lower bound follows from a single term and the upper bound for bounded multiplicity from $\sum c_\gamma<\infty$.

There is a direct filter for a specified multiplicity. Let $s(k,j)$ be the coefficients of $z(z-1)\cdots(z-k+1)=\sum_{j=1}^k s(k,j)z^j$. Then
$$
\limsup_{m\to\infty}\sum_{j=1}^k s(k,j)(-1)^jP_j(2^m)
=\sum_\gamma c_\gamma d_\gamma(d_\gamma-1)\cdots(d_\gamma-k+1).
\tag{4}
$$
This is zero exactly when no nontrivial zero has multiplicity $k$ or larger. The same sign of every coefficient **after** combining frequencies makes the one-sided statement possible. The $k=2$ test is particularly simple because $z(z-1)=z^2-z$.

## 4. Proof of the expansion

**The tent is forced by the earlier two-halves calculation.** For $0<\Re s<1$, the Mellin transform of $\min(y,1)$ against $y^{-s}dy/y$ is $1/(s(1-s))$. Since
$$
h(y)=3\min(y,1)-2\min(y/2,1)-\min(2y,1),
$$
its transform is exactly $K(s)$, now entire by compact support away from zero. In particular $K(\rho)=c_\gamma$. The two factors in its numerator are precisely the two-halves multiplier and its reflection. Expanding at one gives
$$
K(1)=H,\qquad K'(1)=\tfrac32H^2-H,\qquad
D(s)=\frac1{s-1}-\gamma_{\rm E}+O(s-1).
$$
These give the displayed trends for $S$ and $P$.

We include the convergence argument, since summing lower-order residues one at a time could silently assume an unproved separation of nearby zeros. On bounded vertical strips $K(\sigma+it)=O((1+|t|)^{-2})$. Mellin inversion, absolute convergence on $\Re s=2$ and continuity of $h$ give the ordered product sum as
$$
\frac1{2\pi i}\int_{2-i\infty}^{2+i\infty}x^s K(s)D(s)^k\,ds .
\tag{5}
$$
For reference the standard bounds we need are, for $|t|\ge3$, $1/4\le\sigma\le2$,
$$
D(\sigma+it)=-\sum_{|\gamma-t|\le1}
\frac{d_\gamma}{\sigma+it-\rho}+O(\log(2+|t|)),
\qquad
\sum_{|\gamma-t|\le1}d_\gamma\ll\log(2+|t|).
\tag{6}
$$
The second follows from the Riemann–von Mangoldt count. For the first subtract the log derivative of the canonical product for $\xi$ at $2+it$ from that at $\sigma+it$. Outside the unit neighborhood the difference is bounded by a constant times $\sum_\gamma d_\gamma/(1+|t-\gamma|^2)=O(\log(2+|t|))$. Stirling handles the gamma factors, and the right endpoint has an absolutely convergent Dirichlet series. The same argument after differentiation, or the differentiated product, bounds $D'$ by the sum of the squared reciprocal distances in the neighborhood plus $O(\log(2+|t|))$. See [DLMF on the zeta function](https://dlmf.nist.gov/25.2) and [its zeros](https://dlmf.nist.gov/25.10).

For $k=1$ shift to $\Re s=1/4$. Take horizontal sides at heights tending to infinity at least a constant times $1/\log(2+|t|)$ away from all ordinates. Such heights exist in every sufficiently high unit interval by (6). The horizontal integrals vanish. The residues are $Hx$ and $-c_\gamma d_\gamma x^\rho$. The remaining line is $O(x^{1/4})$ by RH and (6). This gives (3) for $k=1$.

For $k\ge2$ take $u=\log x$ large, $\delta=1/u$ and shift only to $\sigma=1/2+\delta$, crossing the pole at 1 and picking up exactly $B_k(x)$. At each fixed $x$ there is a positive distance to the line of zeros and the horizontal integrals vanish by (6). For $j\ge3$ use (6) and $(\sum_{i=1}^r |a_i|)^k\le r^{k-1}\sum_i|a_i|^k$ with repetitions to get
$$
\int_j^{j+1}|D(\sigma+it)|^kdt
\ll_k (1+\log j)^k\delta^{1-k}.
\tag{7}
$$
Here $\int_{\mathbb R}|\delta+it|^{-k}dt\ll_k\delta^{1-k}$. Since $x^\delta=e$, after normalization the tails in (5) are bounded uniformly by a constant times $\sum_{j\ge J}(1+\log j)^k/j^2$. Negative heights give the same bound.

On a fixed bounded interval in height choose disjoint neighborhoods around the finitely many zeros. Away from these neighborhoods the normalized integral tends to zero. In one neighborhood
$$
K(s)D(s)^k=c_\gamma(-d_\gamma)^k(s-\rho)^{-k}
+O_{\gamma,k}(|s-\rho|^{1-k}).
$$
The integrated remainder is $O_{\gamma,k}(\log u)$ for $k=2$, and $O_{\gamma,k}(u^{k-2})$ for $k>2$, both negligible after division by $u^{k-1}$. Extend the leading term to the full line, which adds $O_{\gamma,k}(1)$ before division. The inverse Laplace transform of $(s-\rho)^{-k}$ for $u>0$ is $e^{\rho u}u^{k-1}/(k-1)!$. Now let the bounded height interval grow, using (7). Absolute summability of $\sum c_\gamma d_\gamma^k$ follows from (6). This proves (3), hence Theorems 1 and 2.

## 5. One finite comparison using only divisibility and real roots

The same mechanism is visible directly in the [tensor of prime decisions](counting-projection-and-tensors.md). The following criterion uses no analytic constants, logarithms or zeros in its definition. For a positive integer $r$ put $w_r(n)=\prod_{p\mid n}(1-p^{-1/r})$. At $X=2^m$ set
$$
Z_m=\sum_{j=1}^X j^{-1-1/m}+m/2.
$$
Consider just the finite algebraic number
$$
\boxed{\displaystyle
J_m=\frac1{\sqrt X}\sum_{X/2<n<2X}
 h(X/n)\left[
 m\left(w_m(n)-\frac1{Z_m}\right)
-\frac12\left(Xw_X(n)-1\right)\right].}
\tag{8}
$$
The first term responds to all distinct factors together. The second uses a much smaller probability of retaining a prime, so that a single distinct factor explains nearly all of its signal. The factor $1/2$ is the retention probability at size $X$ in the first experiment.

**Theorem 3.** Write $P_d^*(v)=L_{d-1}^{(1)}(v)=\sum_{j=0}^{d-1}\binom d{j+1}(-v)^j/j!$. Then
$$
J_m=\frac12\sum_\gamma c_\gamma
\left[d_\gamma-P_{d_\gamma}^*(H)\right]2^{im\gamma}+o(1),
$$
$$
\boxed{\displaystyle
\limsup_m J_m=\limsup_m |J_m|=
\frac12\sum_\gamma c_\gamma[d_\gamma-P_{d_\gamma}^*(H)].}
\tag{9}
$$
Thus $J_m\to0$ exactly when all nontrivial zeros are simple. In fact if $C_{\rm rep}=\sum_{d_\gamma\ge2}c_\gamma d_\gamma$, then
$$
\frac H4 C_{\rm rep}\ \le\ \limsup_m J_m\ \le\
(1-H/4)C_{\rm rep}.
\tag{10}
$$
This differs from a mean-square test. One arithmetic window per doubling suffices, because a repeated zero always gives a coefficient of the same sign.

### 5.1. A uniform response at a moving cutoff

Write $w(n;\kappa)=\prod_{p\mid n}(1-p^{-\kappa})$. For $u=\log x$, $\kappa>0$, $v=\kappa u$ and any fixed upper bound on $v$, as $x\to\infty$ we have uniformly
$$
\frac1{\kappa\sqrt x}\left(
\sum_n h(x/n)w(n;\kappa)-\frac{Hx}{\zeta(1+\kappa)}\right)
=-e^{-v}\sum_\gamma c_\gamma P_{d_\gamma}^*(v)x^{i\gamma}+o(1).
\tag{11}
$$
The ratio $1/\zeta(1+\kappa)$ is the mean density of the weighted integers. Its occurrence here follows directly by taking a residue.

**Proof.** Use the Dirichlet series $U_\kappa(s)=\zeta(s)/\zeta(s+\kappa)$ from the [two-halves proof](two-halves-and-the-riemann-hypothesis.md). Subtract $1+\kappa D(s)$ and call the remainder $V_\kappa(s)$. In the count the term 1 contributes only $h(x)=0$ for $x\ge2$, while $\kappa D(s)$ has already been treated in §4. Move the integral with $V_\kappa$ to the same line $\sigma=1/2+1/u$, keeping the residue of the difference at 1. There are no other poles in the strip by RH. We give the tail bound for this shift and for the limit.

On $1/2\le\sigma\le2$, $0\le r\le\kappa\le1/2$ and $|t|\ge3$,
$$
|U_r(s)|\ll (1+|t|)^{r/2}.
$$
Indeed $|\xi(s)/\xi(s+r)|\le1$ by the paired canonical product around $1/2$ and RH, since each distance to a zero increases. The omitted gamma and elementary factors give the stated bound by Stirling. The second $r$ derivative is $U_r(s)(D(s+r)^2+D'(s+r))$. Taylor’s formula, (6) and the derivative version of (6) give
$$
\int_j^{j+1}|V_\kappa(\sigma+it)|dt
\ll \kappa^2(1+j)^{1/4}(1+\log j)^2 u
\qquad (j\ge3).
$$
The estimate of (6) extends to $\sigma+r\le5/2$ by the same proof. On the moving line all distances to zeros are at least their values at $r=0$. After multiplying by $K$, dividing by $\kappa$ and using boundedness of $\kappa u$, the tails are uniformly summable. The bounds also justify the shifts at fixed $x,\kappa$. Subtraction of the linear term avoids the logarithmic loss that an absolute integral of a single pole would give.

On bounded heights away from zeros, $V_\kappa=O(\kappa^2)$. In a small fixed neighborhood of $\rho$ put $z=s-\rho$, $d=d_\gamma$, and factor $\zeta(s)=z^d b(s)$ with $b$ nonvanishing. Since $\Re z=1/u>0$, $|z/(z+\kappa)|\le1$. Uniformly in the neighborhood, for sufficiently large $u$,
$$
V_\kappa(s)=
\left(\frac z{z+\kappa}\right)^d-1+\frac{\kappa d}z
+O_\gamma\left(\kappa^2+\frac{\kappa^2}{|z|}\right).
\tag{12}
$$
Expand $b(s)/b(s+\kappa)=1-\kappa b'(s)/b(s)+O_\gamma(\kappa^2)$ and use $|1-(z/(z+\kappa))^d|\le d\kappa/|z+\kappa|$. The three displayed principal terms together are $O_d(\kappa^2/|z|^2)$ by Taylor expansion with real shift. Thus replacing $K(s)$ by $c_\gamma$ and extending that combination to the whole line cost $O_\gamma(\kappa^2(1+\log u))$ after removing $\sqrt x$ and before division by $\kappa$. Equation (12) has the same integrated error. Since $\kappa u$ is bounded this is negligible.

Finally expand $(1-\kappa/(z+\kappa))^d$. Its nonconstant terms give
$-\kappa e^{-\kappa u}P_d^*(\kappa u)x^\rho$ by inverse Laplace transformation. The last simple pole in (12) gives $\kappa d x^\rho$ and cancels the contribution of $\kappa D(s)$. The two simple-pole integrals can be taken with common symmetric truncation. Their combination converges absolutely. To sum the limits use the uniform tail above and, for example, $|P_d^*(v)|\le d\exp(2\sqrt{dv})$ from the series. Since $d_\gamma\ll\log(2+|\gamma|)$, that bound suffices on every bounded interval of $v$. This proves (11).

### 5.2. Why the sign cannot hide a repeated zero

The integral test for a decreasing function gives
$$
0\le Z_m-\zeta(1+1/m)\le X^{-1-1/m}.
$$
Also $\sum_n h(X/n)=HX+O(1)$ by a Riemann sum with bounded variation. Consequently $m Z_m^{-1}\sum h(X/n)$ may replace $mHX/\zeta(1+1/m)$ with an error $o(\sqrt X)$. Uniformly for $1<n<2X$,
$$
X w_X(n)=\Lambda(n)+O(\log^2(2X)/X).
$$
At a prime power expand the exponential. With two or more distinct factors keep two of them and bound the others by one. Summation proves that the second term in (8) is $-S(X)/2+o(1)$. Equation (11) with $v=H$ proves the first part of (9).

To see positivity for each multiplicity, write $Y=P_d^*$. Its polynomial formula gives $vY''+(2-v)Y'+(d-1)Y=0$ and $Y(0)=d$. For $d\ge2$,
$$
\frac{d}{dv}\left(Y^2+\frac{v}{d-1}(Y')^2\right)
=\frac{2v-3}{d-1}(Y')^2 .
$$
The quantity is strictly smaller than $d^2$ at every $0<v\le3/2$ because $Y'(0)\ne0$. Hence $|P_d^*(H)|<d$, while $P_1^*(H)=1$. The simultaneous return argument of §2 now proves (9).

For (10) use $z(v)=v e^{-v/2}Y(v)$. Direct differentiation gives $z''+(d/v-1/4)z=0$. The derivative of $(z')^2+(d/v-1/4)z^2$ is $-dz^2/v^2$ and its initial value is $d^2$. Thus
$$
\frac{|P_d^*(H)|}{d}\le\sqrt{\frac2{Hd-H^2/4}}\le1-H/2\quad(d\ge8).
$$
For $d=2$ equality with $1-H/2$ follows from $P_2^*=2-v$. For $3\le d\le7$ substitute $0.6931<H<0.6932$ term by term, taking the appropriate endpoint according to sign. The [rational check](../../certificates/prime-birth/prime_tent.py) verifies the bounds. This proves (10).

## 6. The connection with independent prime directions

At the very same scale $v=(\log x)/m$, the [shuffle law](prime-interactions-and-random-cycles.md) assigns a fraction $p_1(v)=(1-e^{-v})/v$ of the variance to single prime directions. Its integrated single-prime weight has derivative
$$
\frac{d}{dv}\big(vp_1(v)\big)=e^{-v}.
$$
The multiplier of the single-step signal in (11) for simple zeros is exactly this derivative. A repeated frequency changes the multiplier from $e^{-v}$ to $e^{-v}P_d^*(v)/d$ on the fraction belonging to that frequency. The derivative identity is elementary. The substantive facts are the two separate limiting calculations, one about variance and one about the deterministic mean.

There is also a way to read off the coefficient of the $j$th response in (11). At zero shift, differentiate the series formally at fixed $x$. For $\Re s>1$,
$$
\left.\partial_\kappa^j\,\frac{\zeta(s)}{\zeta(s+\kappa)}\right|_{\kappa=0}
=\zeta(s)(1/\zeta)^{(j)}(s).
$$
At a zero of multiplicity $d$ the highest possible pole now has coefficient $(-1)^j d(d+1)\cdots(d+j-1)$. The growing observation window resums these rising factorials. Indeed
$$
e^{-v}P_d^*(v)=\sum_{j\ge1}
\frac{(-v)^{j-1}}{j!(j-1)!}\,d(d+1)\cdots(d+j-1),
$$
by the binomial convolution of the two series on the left. Equation (11) justifies the resummed answer without a termwise passage through the moving cutoff. Ordinary powers of the multiplicity arise from ordered products in (3), falling factorials from removing repeated selections in (4), and rising factorials from changing the prime retention probabilities.

## 7. Numerical checks and limits

The [calculation](../../certificates/prime-birth/prime_tent.py) uses no precomputed zero ordinates. For the ordered-pair list, a prime power $p^e$ contributes $(e-1)(\log p)^2$, a product $p^a q^b$ with $p\ne q$ contributes $2\log p\log q$, and all remaining integers contribute zero. A second implementation builds the least common multiples, loops over all ordered pairs of jumps and evaluates both switch counts with high precision through $m=9$. The displayed values use a sieve and compensated floating-point sums.

| $m$ at $x=2^m$ | Single $S$ | Pair $P$ | $S+P$ | Two switch settings $J_m$ |
|---:|---:|---:|---:|---:|
| 8  | 0.046780 | −0.043925 | 0.002855 | 0.014278 |
| 12 | 0.005584 | −0.005963 | −0.000378 | 0.003387 |
| 16 | −0.070752 | 0.066348 | −0.004404 | −0.000035 |
| 20 | −0.026502 | 0.023132 | −0.003370 | −0.000582 |
| 23 | −0.019314 | 0.019493 | 0.000179 | 0.000332 |
| 24 | 0.070775 | −0.067314 | 0.003461 | 0.000443 |
| 25 | −0.096184 | 0.090556 | −0.005629 | −0.000938 |

Run `python3 certificates/prime-birth/prime_tent.py --bits 25` from the repository root. Signs and magnitudes at any fixed $m$ do not certify the limit. A pair of distinct zeros closer together than the available frequency resolution can temporarily imitate a repeated zero. The proof takes limits in an order that does not require an estimate for such gaps.

The convolution of $\Lambda$ with itself also occurs in Selberg’s symmetry formula. The use of a positive spectral weight and a one-sided extremum is related to [Whidden’s triangular prime-power tests](https://hexagonmath.org/2611.01174v1). See also [Alderliefste’s finite tests using compressed spectra](https://hexagonmath.org/2611.00996v3) and [Alpöge and Furman’s work on proportions of simple zeros](https://arxiv.org/abs/2608.13637). Equations (2), (4) and (9) are criteria and descriptions of the remaining obstacle. This note does not establish that the discrepancy tends to zero or claim priority for the criteria.

[Counting and division](counting-projection-and-tensors.md) · [Prime interaction law](prime-interactions-and-random-cycles.md) · [Earlier finite energy test](finite-count-and-zero-multiplicity.md)
