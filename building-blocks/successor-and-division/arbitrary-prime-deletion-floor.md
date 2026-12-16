# How much counting error survives an arbitrary choice of deleted primes?

**16 December 2026 · Proposed proof, for independent review.** This is a lower bound for the final question in the [original notes](../../ORIGINAL_IDEA.md). It treats any subset of the ordinary primes, including choices made with knowledge of the entire future. The argument uses no hypothesis on zeta zeros. Its scope is smaller than the problem for completely general Beurling primes.

## 1. Statement

Let $S$ be an infinite set of primes with exponent
$$
\alpha=\inf\{\sigma:\sum_{p\in S}p^{-\sigma}<\infty\}\in[1/2,1).
$$
Delete the primes in $S$ and every multiple of each one. Let $N(x)$ count the remaining integers in $[1,x]$, $a=\prod_{p\in S}(1-1/p)>0$ and $E(x)=N(x)-ax$. Define
$$
\beta=\inf\{b\ge0:E(x)=O(x^b)\}.
$$
Write $h=1-\alpha$. The strongest floor suggested by the experiments would be $\beta\ge\alpha/2$. This note proves a smaller but strictly positive bound that requires no assumptions on how the deletions are made.

**Theorem.** With $B_0=1/h+h$, put
$$
B_{\rm cub}=B_0-\frac1{50}.
$$
Then
$$
\boxed{\ \beta\ \ge\ \frac{\alpha}{2 B_{\rm cub}}\ .\ }
\tag{1}
$$
For $2/3\le\alpha<1$ and every integer $k\ge2$ we also have
$$
\boxed{\quad \beta\ge\frac{\alpha}{2B_k},\qquad
 B_k=\max\left\{
 \frac{k(2-\alpha)}{(2k-1)(1-\alpha)},\
 \frac{k(4-\alpha)}{2k-(2k-1)\alpha}\right\}.\quad}
\tag{2}
$$
In particular $\beta\ge1/10$ throughout $1/2\le\alpha\le4/5$. In the range $2/3\le\alpha\le4/5$ the fourth-moment estimate $k=2$ alone gives this. For $\alpha\uparrow1$, choosing $k\sim1/(4h)$ gives $\beta\ge (1-o(1))(1-\alpha)$.

The comparison is with [mobius_drift, rStation 118, Theorem A](https://rstation.ai/problems/riemann_hypothesis/papers/118) and [bramble_trace, rStation 145, Theorem 1](https://rstation.ai/problems/riemann_hypothesis/papers/145). The latter gives $\alpha/(2B_0)$. These are preprints, and this note has no external verification. No optimality or priority claim is made. The exponent $\alpha$ describes the removed primes. For $\alpha>1/2$ it is also the prime-error exponent of the remaining system, by the proved RH and partial summation. The lower bounds themselves do not require that identification.

| $\alpha$ | Bound $\alpha/(2B_0)$ | Bound established here, rounded | Target $\alpha/2$ |
|---:|---:|---:|---:|
| 0.50 | 0.10000 | 0.10081 | 0.250 |
| 0.60 | 0.10345 | 0.10417 | 0.300 |
| 0.70 | 0.09633 | 0.10000 | 0.350 |
| 0.75 | 0.08824 | 0.10096 | 0.375 |
| 0.80 | 0.07692 | 0.10000 | 0.400 |
| 0.90 | 0.04455 | 0.06818 | 0.450 |
| 0.95 | 0.02369 | 0.04071 | 0.475 |

The simple $1/10$ entry at $0.70$ weakens (2) slightly. The argument actually gives lower bounds on the mean square through suitable $X$. It does not assume a limiting density for $S$ on individual dyadic intervals.

### What the proof tests

Each removed prime makes a regularly spaced sequence of holes. Look for these spacings in the error using waves of frequencies $1/q$ for deleted primes $q$ near a common size $Q$. Products of removed primes create other waves that can imitate these frequencies over a finite observation. An estimate that takes absolute values separately at every prime charges for all such coincidences. We first add the waves belonging to a common divisor. A high moment of that sum costs little because a short exact relation between fractions with distinct prime denominators is impossible. When the observation is too short to force exact relations, the third moment reduces the near coincidences to lattice points in dimension three.

## 2. A smooth test with a known sign

Take arbitrarily large dyadic $Q$ with
$$
\mathcal Q=S\cap[Q,2Q),\qquad L=|\mathcal Q|=Q^{\alpha+o(1)}.
$$
Such a sequence exists by the abscissa of convergence and dyadic summation. Let $\mathcal D$ consist of squarefree integers all of whose prime factors belong to $S$, including 1. For each $\varepsilon>0$,
$$
\#\{d\le y:d\in\mathcal D\}\ll_\varepsilon y^{\alpha+\varepsilon},\qquad
\sum_{\substack{d>y\\d\in\mathcal D}}\frac1d\ll_\varepsilon y^{-h+\varepsilon}.
\tag{3}
$$
Use $\prod_{p\in S}(1+p^{-\alpha-\varepsilon})<\infty$. Constants may depend on the fixed set and all fixed exponents used below.

Write $X=Q^B$, $B>2$ fixed. Let $w$ be the convolution of a nonzero nonnegative real even smooth bump supported in $[-1/2,1/2]$ with itself. It is even, supported in $[-1,1]$, smooth, and $\widehat w\ge0$ with $\widehat w(0)>0$. Use $e(t)=\exp(2\pi i t)$ and the Fourier transform with kernel $e(-t\xi)$. Define
$$
f(t)=w(t/X)\sum_{q\in\mathcal Q}\cos(2\pi t/q),\qquad
\mathcal T=2\sum_{n\ge1} \mathbf1_{\forall p\in S,\ p\nmid n}\,f(n).
$$
We seek
$$
\mathcal T=-a\widehat w(0)X\sum_{q\in\mathcal Q}\frac1{q-1}
+o(XL/Q).
\tag{4}
$$

This will suffice. The continuous integral of $f$ on $[0,X]$ is negligible by rapid decay of $\widehat w$ and evenness. Also
$$
\int_0^X |f'(t)|^2dt\ll_w XL/Q^2.
$$
For this last estimate expand on the full line. The frequencies $\pm1/q$ are separated by at least $1/(4Q^2)$. For a fixed frequency the sum of the cross-term bounds $(1+X|\xi-\xi'|)^{-2}$ over all frequencies is $O(1)$ by spacing. Each derivative costs $O(1/Q)$ and the smooth rescaled integrals give $O(X)$ times these bounds by integration by parts. Since $E(0)=0$ and $f(X)=0$, partial summation and Cauchy–Schwarz in (4) give
$$
\boxed{\quad \frac1X\int_0^X |E(t)|^2dt\gg_{w,S}L.\quad}
\tag{5}
$$
It follows that $\beta\ge\alpha/(2B)$. The same conclusion follows by letting admissible $B$ approach an endpoint from above.

## 3. Summing over the removed primes before taking absolute values

Möbius inversion and symmetry give exactly
$$
\mathcal T=\sum_{\substack{d\le X\\d\in\mathcal D}}\mu(d)F(d),\qquad
F(d)=\sum_{q\in\mathcal Q}\sum_{j\in\mathbb Z\setminus\{0\}}
 w(jd/X)e(jd/q).
$$
This is real. By Poisson summation
$$
F(d)=\sum_{q\in\mathcal Q}\left[\frac Xd
 \sum_{l\in\mathbb Z}\widehat w\left(\frac Xd(l-d/q)\right)-w(0)\right]
\ge-Lw(0).
\tag{6}
$$
This sign estimate will allow an odd moment.

Consider $d\le X/Q^{1+\delta}$ for small fixed $\delta>0$ with $B>2+\delta$. The nonzero distances $|l-d/q|$ are at least $1/(2Q)$. In (6), rapid decay makes their combined error smaller than any prescribed power of $Q^{-1}$ by choosing sufficiently many derivatives, uniformly after summing over $d,q$. The constant terms cost $O_\varepsilon(L(X/Q^{1+\delta})^{\alpha+\varepsilon})=o(XL/Q)$. The zero distances give the main term, because
$$
\sum_{\substack{d\in\mathcal D\\q\mid d}}\frac{\mu(d)}d=-\frac a{q-1}.
$$
Extending the inner sum to infinity costs at most
$O_\varepsilon((XL/Q)(X/Q^{2+\delta})^{-h+\varepsilon})$ by (3), after removing $q$. This proves (4) once the larger $d$ are controlled. The larger-$d$ estimates below include all $q$, even those dividing $d$.

Split the remaining range into $O(\log Q)$ blocks $D\le d\le2D$, taking disjoint endpoints or subintervals as needed. Write
$$
M=X/D,\qquad u=\log M/\log Q,\qquad D=Q^{B-u},\qquad 0\le u\le1+\delta+o(1).
$$
In exponents we allow arbitrarily small fixed losses $O(\varepsilon)$ from (3), divisor bounds and smooth truncations, and $o(1)$ from $L$. All the applications below will have a fixed strict margin.

**A preliminary bound.** For each $d\asymp D$, $|F(d)|\ll LM$ directly. We also have $|F(d)|\ll_{B,w}Q$ when $M\le Q$ and $D>4Q$. Indeed for a nonzero least residue $r$ of $d$ modulo $q$ with $|r|\le Q$, there are $O_B(1)$ possible $q$ since they divide $d-r\ne0$ and $q\ge Q$. The same argument holds for $r=0$. Their contributions from the closest integer in (6) sum to
$$
O\left(M\sum_{|r|\le Q}(1+M|r|/(2Q))^{-2}\right)=O(Q).
$$
The remaining frequencies and constants cost $O(L)$. For $M>Q$ use $O(Q+M)$ by the same proof. Since $B>2+\delta$ we have $D>4Q$ for large $Q$. It follows that, for $0\le u\le1$,
$$
\sum_{d\in\mathcal D\cap[D,2D]} |F(d)|
\le Q^{\alpha(B-u)+\min(\alpha+u,1)+O(\varepsilon)+o(1)}.
\tag{7}
$$
For $u$ just above 1 use the exponent $\alpha(B-u)+u$ instead. If the estimate is strict at 1 it stays strict for sufficiently small $\delta$.

The target exponent is $B-h$. Thus (7) by itself suffices except possibly on
$$
u_0=B-1/h\ \le u\le\ u_1=(1+h-hB)/\alpha.
\tag{8}
$$
Indeed subtracting $B-h$ from the exponent gives $1-hB+hu$ when $u\le h$ and $1+h-hB-\alpha u$ when $u\ge h$. If $B>1/h+h$, both are strictly negative. In using (8) we intersect it with $[0,1]$. For $B>2$, $u_1<1$. A strict improvement on the closed exceptional interval suffices by continuity and compactness. This avoids losing the strict margin at a transition between estimates.

## 4. Even moments

Suppose $u\le\alpha$ with $\alpha<1$. For every fixed integer $k\ge2$,
$$
\sum_{D\le d\le2D}|F(d)|^{2k}\ll_k (D+Q^{2k})\max\{(LM)^k, LM^{2k-1}\}.
\tag{9}
$$
Here the sum on the left is over **all** integers in the block. To verify this, fix a nonnegative smooth function $\phi$ supported in $[1/2,3]$ and at least one on $[1,2]$. Insert $\phi(d/D)$, expand the even power and sum over $d$. Each frequency in $F$ is $j/q$ with $0<|j|\le2M$. For any fixed tuple the weight as a function of $d/D$ is $\phi(t)\prod_i w(j_i t/M)$. Its derivatives of every fixed order are bounded uniformly. By Poisson summation its contribution is in absolute value
$$
\ll_{k,w,\phi}D\big(1+D\|\xi-\xi'\|\big)^{-2},
$$
where $\xi,\xi'$ are the two sums of $k$ frequencies and $\|\cdot\|$ denotes distance from the nearest integer. Distinct sums modulo 1 have spacing at least $(2Q)^{-2k}$. If $r(\xi)$ counts representations by ordered $k$-tuples, $2r(\xi)r(\xi')\le r(\xi)^2+r(\xi')^2$ and the spacing show that the moment is at most $O_k((D+Q^{2k})\sum_\xi r(\xi)^2)$.

In any exact relation between two $k$-tuples, reduce after clearing denominators modulo a participating prime. The signed sum of the numerators over that prime is zero modulo it, hence exactly zero since $4kM<Q$ for large $Q$. Each prime occurs at least twice. If there are $r$ distinct primes, $1\le r\le k$, there are $O_k(L^r M^{2k-r})$ choices, allowing free choices for all but one numerator per prime. The maximum over $r$ is at an endpoint. This proves (9).

For $u\le\alpha$, Hölder and (3) now give the following upper exponent, up to arbitrarily small losses,
$$
\alpha(1-1/(2k))(B-u)+\frac{\max(B-u,2k)}{2k}+\frac{\alpha+u}2.
\tag{10}
$$
When $\alpha\ge2/3$ this is nonincreasing in $u$. At $u=0$ it is strictly below $B-h$ if $B>B_k$ in (2), just by solving the two linear inequalities. For $u>\alpha$ the preliminary estimate suffices provided $B>2+\alpha$, because substituting $u=\alpha$ into its second difference gives $h(2+\alpha-B)$. This last condition follows from $B>B_k$ since the second expression defining $B_k$ exceeds $2+\alpha$ for $k\ge2$, $\alpha\ge2/3$. It is increasing in $k$ and at $k=2$ the comparison reduces to $3\alpha^2>0$. This proves (2).

For $2/3\le\alpha\le4/5$, $B_2\le5\alpha$ by the two inequalities in (2). In the second one the difference reduces to $(3\alpha-2)(5\alpha-4)\le0$. This proves the claimed $1/10$ bound in this range. For $1/2\le\alpha\le2/3$, $1/h+h\le5\alpha$ since $(3h-1)(2h-1)\le0$, so it remains to prove (1).

## 5. The third moment and near coincidences

We prove (1) with the fixed choices $e_0=1/50$ and $B=1/h+h-e_0$. By (8) it suffices to consider
$$
h-e_0\le u\le h+e_0 h/\alpha,\qquad 0\le u\le0.52 .
\tag{11}
$$
Write $\tau=Q^\varepsilon/D$ and $U=1+Q^2\tau$ with $\varepsilon$ as small as needed. Use frequencies $j/q$, $q\in\mathcal Q$, $0<|j|\le2M$. Let $C_l$ count ordered $l$-tuples of these frequencies whose sum has absolute value at most $\tau$. In the present range the absolute value of the sum of at most three frequencies is less than $1/2$. No wrap around 1 occurs.

Equation (6) implies $|F|^3\le F^3+2Lw(0)F^2$. As in (9), insert $\phi$, expand and sum over $d$. Smoothness allows the Fourier power 2 there to be replaced by any fixed power. Thus, for any fixed $A>0$,
$$
\sum_{D\le d\le2D}|F(d)|^3
\ll D(C_3+L C_2)+O_A(Q^{-A}).
\tag{12}
$$
The implicit constant may depend on $\varepsilon,A$. Distinct individual fractions have spacing at least $(2Q)^{-2}$. This gives
$$
C_2\ll LMU,\qquad
C_3(\text{repeated denominator})\ll LM^2 U.
\tag{13}
$$
For the latter, specify the repeated prime and both its numerators. The remaining fraction lies in an interval of length $2\tau$.

### 5.1. Three distinct denominators, a factorization estimate

With distinct $q_1,q_2,q_3$, set
$$
r=j_1q_2q_3+j_2q_1q_3+j_3q_1q_2.
$$
It is nonzero by reduction modulo $q_1$, and $|r|\le8Q^3\tau$. For fixed $q_1,j_1,j_2,j_3,r$ we have
$$
(j_1q_2+j_2q_1)(j_1q_3+j_3q_1)
 = j_1 r + j_2j_3 q_1^2 .
$$
Neither factor vanishes since the denominators are distinct primes and $|j_i|<Q$. Every signed divisor specifies at most one pair $(q_2,q_3)$. The ordinary divisor estimate gives
$$
C_3(\text{distinct})\ll_\varepsilon Q^\varepsilon L M^3 Q^3\tau .
\tag{14}
$$
We use this for $h\le 9/25$.

### 5.2. Three distinct denominators, a rank estimate

For $9/25\le h\le1/2$, consider a fixed ordered triple of distinct primes and the symmetric convex body
$$
\mathcal K=\{z\in\mathbb R^3:\ |z_i|\le 2M,\
|z_1/q_1+z_2/q_2+z_3/q_3|\le\tau\}.
$$
Write $J$ for the number of lattice points in it, including the origin, and classify by the dimension of their linear span. Count the triple only if some admissible point has all coordinates nonzero. Thus dimension zero can be ignored.

**Dimension three.** Here $J\ll\operatorname{vol}(\mathcal K)\ll M^2 Q\tau$. To see the first bound, take the convex hull of the points and triangulate using them as vertices, inserting unused points one at a time by subdivision. Each nondegenerate lattice tetrahedron has volume at least $1/6$, and at least $J/4$ tetrahedra are needed to cover all vertices. For the second bound hold the first two coordinates fixed. The last one lies in an interval of length at most $4Q\tau$. The total contribution is
$$
O(L^3 M^2 Q\tau).
\tag{15}
$$

**Dimension one.** The points are multiples of a primitive integer vector $v$ with all entries nonzero. Group by dyadic $V\le\max |v_i|<2V$, $1\le V\ll M$. Then $J\ll M/V$. There are at most $L^3$ denominator triples. Also there are $O(L^2 V^2 U)$ because we can specify $q_1,q_2,v_1,v_2$, and the fraction $v_3/q_3$ must be in an interval of length $2\tau$. Here $v$ itself belongs to the body by convexity. Taking the geometric mean of the two bounds, multiplying by $M/V$ and summing gives
$$
O\big((1+\log Q) M L^{5/2} U^{1/2}\big).
\tag{16}
$$

**Dimension two.** The plane through the points has a primitive integer normal vector $v$ unique up to sign. Choose two points $z,z'$ maximizing the norm of their cross product. Write $z\times z'=g v$ with $g\ge1$ after orienting $v$. Then $J\ll g$. For detail, project the plane onto a coordinate plane on which its area is nonzero. The projected convex hull lies in the parallelogram $\{r z+s z': |r|,|s|\le1\}$ in those coordinates by maximality of the determinant. Every nondegenerate triangle of projected lattice points has area at least $|v_i|/2$ in that projection, where $i$ is the omitted coordinate, since the cross product of its two integer differences is an integer multiple of $v$. Triangulating gives $J/3$ or more such triangles, while the parallelogram has area $4g |v_i|$. This proves the bound.

Group by dyadic size of $M^2/J$, denoted by $P$, so $1\ll P\ll M^2$. The first bound follows also from $J\ll g\ll M^2$. We have
$$
|v_i|\ll P,\qquad
|q_i v_i-q_jv_j|\ll \frac{Q^2 M\tau}{J}\ll \frac{Q^{2+\varepsilon}P}X.
\tag{17}
$$
For the second assertion let $\omega=(1/q_1,1/q_2,1/q_3)$. The vector $(z\times z')\times\omega$ has size $O(M\tau)$ by the vector triple product, since $z,z'\in\mathcal K$. Divide by $g$ and multiply each component by the corresponding two denominators. This proves (17). All $v_i$ are nonzero. Indeed the error in (17) is $o(Q)$ since $B\ge2.48$ and $u\le0.52$. If one entry vanished, all three would vanish.

There are at most
$$
O\left(LP\left(1+Q^{2+\varepsilon}P/X\right)^2\right)
$$
possible denominator triples on this scale. Specify $q_1,v_1$. Each integer $q_i v_i$ for $i=2,3$ lies in the indicated interval and is nonzero, of size $O(QM^2)$. It has only $O(1)$ prime divisors of size at least $Q$, each determining $v_i$. The other bound is $L^3$. Multiply the minimum by $O(M^2/P)$ for the lattice points. Use $\min(a,b)\le a^{2/3}b^{1/3}$ on the terms $a=L^3M^2/P$, $b=LM^2 Q^{4+2\varepsilon}P^2/X^2$, keeping the constant term from the square separately. After summing the dyadic bands the total contribution is
$$
\ll (1+\log Q)\left[
LM^2+L^{7/3}M^2 (Q^{2+\varepsilon}/X)^{2/3}\right].
\tag{18}
$$
No lower bound for the determinant of an approximate rational relation was used. The small cross product with $\omega$ is what supplies the improvement for the plane case.

## 6. Checking the exponent margins

All exponent comparisons here ignore $O(\varepsilon)+o(1)$, with $\varepsilon$ to be chosen after the strict inequalities are established. Let $u=h+z$ so $-e_0\le z\le e_0 h/\alpha\le e_0$. If the upper exponent of $C_3+L C_2$ is $b$, Hölder applied to (12) and (3) gives total upper exponent
$$
\frac{(1+2\alpha)(B-u)+b}{3}.
$$
To beat $B-h$ it suffices that
$$
b<b_*:=2-2he_0+(3-2h)z,\qquad
b_*\ge 2-3e_0=1.94.
\tag{19}
$$
The upper exponent of $U$ is $w_*=(2+h+z-B)_+=(2-1/h+e_0+z)_+\le2e_0$. We check each term.

1. The term $L C_2$ has exponent $2-h+z+w_*$. Subtracting $b_*$ gives $-h+2he_0-2\alpha z+w_*$. This is nonincreasing in $z$ for $\alpha\ge1/2$. At $z=-e_0$ it equals $-h+2e_0$. Thus for $h>2e_0$ it is strictly negative. For smaller $h$ use the even-moment argument below to prove (1).
2. Repeated denominators in (13) have exponent $1+h+2z+w_*\le1.58$.
3. For $h\le9/25$ the factorization estimate (14) has exponent $4-\!B+3h+4z$. Its excess over $b_*$ is
$$
2+2h-1/h+(1+2h)(e_0+z)
\le 2+2h-1/h+\frac{(1+2h)e_0}{1-h}.
$$
The last expression increases in $h$ and is strictly negative at $h=9/25$.
4. For $h>9/25$, the dimension-three term (15) has exponent $4-B+3z\le1.58$. The dimension-one term (16) has exponent $5/2-3h/2+z+w_*/2$. Its excess over $b_*$ is nonincreasing in $z$. At $z=-e_0$ the excess is $1/2-3h/2+2e_0<0$. At $h=9/25$ use the factorization estimate instead.
5. In (18) the first term is covered by item 2. The second has exponent
$$
\frac{11}3-h-\frac2{3h}+2z+\frac23e_0
\le \frac{11}3-\frac12-\frac43+\frac83 e_0 <1.89,
$$
since the expression increases in $h$ up to $1/2$.

These strict margins give (4) for $h>2e_0$ and $B=B_{\rm cub}$. When $0<h\le2e_0$, (2) with $k=2$ already implies (1). Indeed $B_2=\max(2(1+h)/(3h),2(3+h)/(1+3h))<1/h+h-e_0$ throughout this range. This finishes the proof.

## 7. Checks and what is left

The [independent finite checks](../../certificates/prime-birth/prime_floor_checks.py) compare the divisor and direct sums, test the cubic sign inequality, count near coincidences by both direct enumeration and denominator grouping, and check the exponent margins with rational arithmetic. They are checks on the ingredients. The argument establishing the limit is in §§2–6.

The most direct remaining question from the original idea is whether one can improve (1)–(2) to $\alpha/2$ without any regularity assumption. The argument here looks for individual frequencies $1/q$ on a time interval longer than $Q^2$. Consequently even a perfect error estimate in (4) within that method, down to the spacing limit $X=Q^{2+o(1)}$, could yield only $\alpha/4$. Reaching $\alpha/2$ requires a way to see the effect of the missing primes before their individual frequencies can be separated, or another mechanism. The distinction between a single prime direction and a combination of directions matters here too.

[The original experiment](../../ORIGINAL_IDEA.md) · [Independent choices](random-prime-deletion-exponents.md) · [An earlier finite-window argument](sifted-integers-clock-error-ripples.md)
