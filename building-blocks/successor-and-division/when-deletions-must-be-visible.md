# When deletions must be visible

**17 December 2026 · Proposed restricted uniqueness theorem for review.** The result joins [the structural reduction using RH](why-prime-roots-survive.md), [the reciprocal-product argument using the truncated Vojta inequality](fast-reciprocal-sums-and-products.md) and a lower bound for the error in counting integers that survive a sieve. Neither independent review nor formal verification is claimed.

## 1. The question and the scope

If you use new building blocks, can someone who sees only running totals tell that you changed the rules? [Pavlenkov](https://arxiv.org/pdf/2611.37453) found an example where the old conjectured test fails. He could hide the change by taking square roots of **infinitely many different primes**. His revised conjecture asks for uniqueness when the error is a vanishing fraction of $(\log x)^{\log 2/\log 3}$.

Here is a distinction between two kinds of access to roots. You could be allowed to use any expression formed from a fixed finite list of algebraic numbers by addition, subtraction, multiplication and division. Or you could be allowed to bring in a new square root each time you need one. In the first setting the proposed uniqueness result works with room to spare, given one more observation of the system. The second setting still presents an open question at this accuracy.

Use a discrete Beurling system $Q$ as in [the structural result](why-prime-roots-survive.md#2-statement). Count formal products through $x$ with multiplicity, including 1, by $N_Q(x)$. Denote the counts of its generators and of ordinary primes by $\pi_Q(x)$ and $\pi(x)$ respectively. Put
$$
 b_*=\frac{\log 3}{\log 5}=0.682606\ldots,\qquad
 b_{\rm rev}=\frac{\log 2}{\log 3}=0.630929\ldots .
$$

**Theorem 1.** Suppose all generators belong to a fixed number field in $\mathbb C$, and are real and greater than one. Suppose
$$
 N_Q(x)=x+O((1+\log x)^b),\qquad 0\le b<b_* . \tag{1}
$$
Assume **one** of the following.

* $|\pi_Q(x)-\pi(x)|=O(x^\theta)$ for some $0\le\theta<1/2$.
* The quotient $Z_Q(s)/\zeta(s)$ of the two zeta functions is holomorphic and nonvanishing on $\Re s>0$. With (1) this is equivalent to equality of the zeros there with multiplicities. The [one-sided approximate matching condition](from-inexact-zeros-to-nearly-every-prime.md#1-the-question-and-the-result) in the logarithmic row is also sufficient.

Then $Q$ is exactly the ordinary primes. In particular the conclusion applies with $b=2/3$ or $b=b_{\rm rev}$, allowing a fixed multiplier. The theorem also holds if all the generators, apart from a finite list of algebraic numbers, belong to a fixed field of finite degree. They then all belong to a finite extension.

This does not prove the revised conjecture. The restriction on the building blocks and the extra observation are substantive. A degree bound on each individual generator is weaker than the field condition. The known examples can have every degree at most two and have exactly the ordinary zeros. The argument below addresses a different issue from [how small a counting error those examples can achieve](many-arithmetics-with-one-count.md).

The new counting step can be read separately.

**Theorem 2.** Let $D$ be an infinite set of distinct ordinary primes with $\sum_{p\in D}p^{-s}<\infty$ for every real $s>0$. Put
$$
 \alpha=\prod_{p\in D}(1-1/p),\qquad
 C(x)=\#\{m\in\mathbb N:1\le m\le x,\ p\nmid m\text{ for all }p\in D\}.
$$
If $\alpha$ is algebraic, then for every $0<\gamma<b_*$,
$$
 \sup_{1\le x\le X}|C(x)-\alpha x|\gg_{D,\gamma}(\log X)^\gamma
 \qquad\text{for every sufficiently large }X. \tag{2}
$$
The primes in $D$ need not be chosen by any particular algorithm. Their natural survivor density is $\alpha>0$ by finite inclusion-exclusion and the summability of the omitted reciprocals. The estimate is for the largest deviation up to $X$. It does not hold at every individual cutoff.

**Why the two theorems fit together.** The structural argument says a fixed field permits only finitely many actual replacements, but possibly infinitely many deletions. Undoing the replacements leaves an algebraic survivor density. Algebraic density limits how far apart the deleted primes can be. Their products then occupy many different size ranges. A separate argument shows how to recover a large fluctuation from these ranges despite possible cancellations. The number 5 in $b_*$ comes from a pair of steps, each adding up to twice the old logarithmic size, and the number 3 from the three separated ranges those two steps always leave in the difficult case.

## 2. How fast the missing primes can grow

List $D$ as $p_1<p_2<\cdots$. Write
$$
 L_i=\log p_i,\qquad d_n=\prod_{i\le n}p_i,\qquad S_n=\log d_n,\qquad
 x_n=\prod_{i\le n}(1-1/p_i).
$$
We claim the following **pointwise** growth bounds under the hypotheses of Theorem 2:
$$
 L_{n+1}\le(2+o(1))S_n,\qquad S_{n+2}\le(7+o(1))S_n. \tag{3}
$$
Indeed $h(x_n)\le S_n$ in logarithmic height, and the distance to $\alpha$ is comparable with the remaining sum of reciprocals. This sum lies between $1/p_{n+1}$ and $p_{n+1}^{-1+s}\sum_{p\in D}p^{-s}$ for each $0<s<1$. Thus
$$
 -\log|x_n-\alpha|=(1+o(1))L_{n+1}.
$$
The first bound of (3) follows from Roth's theorem for an algebraic irrational and the elementary denominator bound for rational $\alpha$. One can also deduce the Roth bound directly by [the same truncated Vojta inequality](how-far-can-you-divide-a-sum.md#2-two-variable-estimate) on the projective line, marking the conjugates of $\alpha$. The height of the canonical divisor is $-2h+O(1)$, the degree terms of the marked divisor cancel as in (3)–(4) there, and the exceptional set is finite.

For rational $\alpha$ the bound $L_{n+1}\le(1+o(1))S_n$ already suffices for both claims. For degree at least three apply the [two-variable estimate](how-far-can-you-divide-a-sum.md#2-two-variable-estimate) to $x_n,t=p_{n+1}$ and $u=x_{n+1}$. This yields
$$
 L_{n+2}\le 2 S_n+L_{n+1}+o(S_n)\le(4+o(1))S_n,
$$
giving (3). In degree two it suffices to consider subsequences on which $L_{n+1}/S_n$ has a limit. For limits up to $4/3$ use $S_{n+2}\le(3+o(1))S_{n+1}$. Above $4/3$ apply [the quadratic extensions of that estimate](fast-reciprocal-sums-and-products.md#2-what-a-very-accurate-last-step-would-have-to-look-like), since $h(x_n)\le(3/4-\eta)L_{n+1}$ with some fixed $\eta>0$. They give $L_{n+2}\le(4+o(1))S_n$ again, apart from a possible trace-zero exception. At this exception $x_n^2/\alpha^2$ must be a ratio of odd integers. That is impossible eventually. Each odd $p_i$ contributes at least one factor of 2 to the numerator of $x_n$ and only the prime 2 itself can contribute one to the denominator. Thus the exponent of 2 in $x_n$ tends to infinity. This proves (3). The use of sparsity here is why these bounds hold at every large index, without selecting special records.

## 3. How many different sizes occur among the divisors

Fix $2/3\le\beta<b_*$. For $\Delta=\log 8$ set
$$
 A_n=\bigcup_{e\mid d_n}[\log e,\log e+\Delta],\qquad X_n=S_n+\Delta .
$$
This union lies in $[0,X_n]$. Its length is denoted by $|A_n|$. We prove
$$
 |A_n|\gg X_n^\beta. \tag{4}
$$
No independence of the subset sums $\log e$ as real positions is assumed. In particular very close divisors are allowed.

Choose a small fixed $\delta>0$, put $C_0=2+\delta$ and $B=2^{1/\beta}$. We use
$$
\begin{gathered}
 1+C_0^{-\beta}\ge2^\beta,\qquad
 (5+2\delta)^\beta\le3,\qquad (7+\delta)^\beta\le4,\\
 \beta 5^{\beta-1}\le C_0^{-\beta},\qquad
 2+1/C_0\le B,\qquad 7+\delta-B\le C_0 B,\qquad
 (6+\delta)^\beta\le3 C_0^\beta. \tag{5}
\end{gathered}
$$
All hold strictly at $\delta=0$ for the indicated range of $\beta$. For instance $2^\beta<1.61$, so $1+2^{-\beta}>2^\beta$. The remaining comparisons follow from $2/3\le\beta<\log 3/\log 5<0.683$ and $B>2.75$. By (3) we may start at an index so large that for every subsequent step
$$
 L_{n+1}\le C_0 X_n,\qquad X_{n+2}\le(7+\delta)X_n .
$$

Work in blocks of one or two steps. At the end of every block, writing $A=A_n$, $X=X_n$, we maintain, with a single sufficiently small $c>0$,
$$
 |A|\ge c X^\beta,\qquad
 |A\cap[0,y]|\ge c(y/C_0)^\beta\quad (\Delta\le y\le X). \tag{6}
$$
Near zero a finite union of intervals has length proportional to $y$, so we must account for the cutoff $\Delta$ in this estimate. We give the details below to keep losses from small shifts under control.

**Small shifts and endpoints.** In using the second bound of (6) at a distance below $\Delta$, we have the exact length $y$ instead. The two simple rules we need are the following.

* For the full length of an overlapping copy shifted by $v\le X$, the guaranteed additional length is $|A\cap[0,v]|$, from the portion outside the old copy's bounding interval. The set is symmetric under $y\mapsto X-y$ by $e\mapsto d_n/e$. The length added is therefore at least $c(v/C_0)^\beta$ for $v\ge\Delta$ and is $v$ for $v<\Delta$.
* For the endpoint bound when starting a new disjoint copy at $a$, if the length accumulated before it is at least $c(a/C_0)^\beta$, then the bound persists through the copy. At additional distance $v\ge\Delta$ this follows from subadditivity of the power $\beta$. At $0\le v<\Delta$ it follows from the actual length $v$ and the derivative bound $c\beta C_0^{-\beta}a^{\beta-1}\le1$ for $a\ge\Delta$. We take $c\le1$.

The starting index meets (6) by taking $c$ small. Within a block we state positions in units of $X$. We compare actual lengths with the old guaranteed length $c X^\beta$.

### One step

Write $r=L_{n+1}/X$. If $1+r\le B$, take a single step. The new set consists of the original and a translate by $rX$.

For $r\ge1$ the copies are disjoint except possibly at an endpoint, so the mass doubles, enough by definition of $B$. The endpoint bound across the gap follows from $r\le C_0$, and then from the second rule above. For $r<1$, the new bound for endpoints beyond $X$ follows from the original full mass because $1+r\le C_0$. For total mass $rX=L_{n+1}>\Delta$ eventually. It suffices that
$$
 1+(r/C_0)^\beta\ge(1+r)^\beta.
$$
For $0<r\le1$ the quantity $((1+r)^\beta-1)/r^\beta$ is increasing, by differentiation. Apply (5) at 1.

### Two steps

If $1+r>B$, take two steps. Write $L_{n+2}=(r+v)X$, $v\ge0$ by monotonicity. The four starts of translates of the original set, in units of $X$, are
$$
 0,\quad r,\quad r+v,\quad 2r+v .
$$
Here $r>B-1>1$ and $1+2r+v\le7+\delta$. Only the two middle bounding intervals can overlap.

For $v\ge1$ the total mass is four times the old mass, sufficient by (5). For $v<1$, three complete copies are disjoint, and at least $|A\cap[0,vX]|$ more is gained from the middle pair. When $vX\ge\Delta$ use
$$
 (1+2r+v)^\beta\le (5+2\delta+v)^\beta
 \le3+\beta5^{\beta-1}v
 \le3+(v/C_0)^\beta.
$$
When $vX<\Delta$, the required extra mass is at most $c X^\beta\beta5^{\beta-1}v\le vX$, also available.

For the endpoint estimate we may cross the first gap and second copy by $r\le C_0$ and the second rule. If $v<1$ we can ignore the third copy for the endpoint estimate. Two complete copies suffice up to the fourth start since $2r+v\le2C_0+1\le C_0 B$. If $v\ge1$, the third start is at most $7+\delta-B\le C_0 B$, so two copies suffice up to it. Use the second rule through it and then three copies up to the final start, since $2r+v\le6+\delta$ and (5) holds. The fourth copy is disjoint and the second rule finishes the block.

This proves (6) at block boundaries. At the intermediate index of a two-step block the old mass is retained and $X_{n+1}\le(1+C_0)X_n$. Absorbing a fixed factor gives (4) at every index.

Select divisors $e_1<\cdots<e_m$ greedily, starting at 1 and taking each next one at least eight times its predecessor, as small as possible. The selected intervals $[\log e_i,\log e_i+2\Delta]$ cover $A_n$. In particular
$$
 m\gg S_n^\beta. \tag{7}
$$

## 4. Why other waves cannot cancel all of these

For $d=d_n>1$ write
$$
 C_d(x)=\#\{1\le j\le x:(j,d)=1\},\qquad
 f_d(x)=C_d(x)-(\varphi(d)/d)x,\qquad
 M_d=\sup_{0\le x\le d}|f_d(x)|.
$$
Use the fractional part $\{y\}$ and $g(y)=1/2-\{y\}$. Inclusion-exclusion gives
$$
 F(t)=\mu(d) f_d(dt)=\sum_{e\mid d}\mu(e)g(et)\qquad(0\le t\le1),
$$
where $\mu$ is the Möbius function. This uses $\sum_{s\mid d}\mu(s)=0$ and $d$ squarefree. Continue periodically. We have two lower bounds.

First,
$$
 M_d^2\ge\int_0^1 F(t)^2dt
 =\frac1{12}\sum_{e,f\mid d}\mu(e)\mu(f)\frac{(e,f)^2}{ef}
 =\frac{2^n\varphi(d)}{12d}\ge\frac{\alpha 2^n}{12}. \tag{8}
$$
For the middle equality use the nonzero Fourier coefficients $\widehat g(k)=1/(2\pi i k)$ with the convention $e^{2\pi i kt}$, matching common multiples of $e$ and $f$. Each prime gives the factor $2-2/p$ in the sum.

Second, we claim
$$
 M_d+1\gg_\alpha\frac{m}{1+n+\log(2+\log d)}. \tag{9}
$$
It is important that (9) does not assume the selected frequencies are the only ones present. For every $e\mid d$,
$$
 \int_0^1 F(t)\sin(2\pi e t)\,dt
 =\frac1{2\pi e}\sum_{v\mid e}\mu(v)v=\frac{\mu(e)\varphi(e)}{2\pi e}.
$$
For a real parameter $z$ consider the polynomial
$$
 P(z)=\int_0^1 F(t)\prod_{i=1}^m(1+z\mu(e_i)\sin(2\pi e_i t))\,dt .
$$
All frequencies $\sum_i \epsilon_i e_i$ for $\epsilon_i\in\{-1,0,1\}$ are distinct by the factor eight separation. The last differing term dominates twice the sum of all smaller terms. Thus the weight has integral 1, and it is nonnegative for $|z|\le1$. We have
$$
 |P(z)|\le M_d \quad(-1\le z\le1),\qquad P'(0)\ge\alpha m/(2\pi).
$$

A degree bound of $m$ alone would not help. The key is that **the high powers of $z$ can be removed on a smaller interval**. Each frequency is used at most once in the expansion, with coefficient of magnitude at most one multiplying a single power of $z$. The absolute frequencies are below $2d$. The sum of the magnitudes of all polynomial coefficients is therefore at most
$$
 \sum_{0<|k|\le2d}|\widehat F(k)|
 \le\sum_{e\mid d}\sum_{1\le j\le2d/e}\frac1{\pi j}
 \ll 2^n(1+\log d).
$$
Take $K\ge1$ of order $1+n+\log(2+\log d)$ large enough that truncation at degree $K$ changes $P$ by at most 1 on $[-1/2,1/2]$. The truncated polynomial $P_K$ has the same derivative at zero. The elementary center derivative bound gives $|P_K'(0)|\ll K(M_d+1)$, proving (9).

For completeness this bound follows by writing $W(z)=z^K P_K((z+1/z)/4)$, a polynomial of degree at most $2K$ bounded by $M_d+1$ on the unit circle. Inside the circle of radius $1+1/(2K)$ its magnitude is at most $e(M_d+1)$ by the maximum principle applied also to the reversed polynomial. Cauchy's estimate at $z=i$ bounds $W'(i)$ by $2Ke(M_d+1)$. Differentiating the defining formula now gives the bound for $P_K'(0)$.

Combining (7)–(9) gives
$$
 M_{d_n}\gg\frac{S_n^\beta}{\log(2+S_n)} . \tag{10}
$$
Indeed when $n\ge 4\log_2(2+S_n)$ use (8), and otherwise use (9).

## 5. Passing from a finite period to the whole sieve

A large fluctuation in the finite problem could in principle be canceled by later deletions. To prevent that, compare two positions in the period and average **their difference** over many periods.

Let $\mathcal D$ be all finite squarefree products of primes of $D$, including 1. Then $\sum_{s\in\mathcal D}s^{-1/4}<\infty$ by the hypothesis. Write $E(x)=C(x)-\alpha x$. For $d=d_n$, $0\le t,t'\le d$ and $J=d^7$ we show uniformly
$$
 \frac1J\sum_{j=1}^J [E(jd+t)-E(jd+t')]
 =\frac{\alpha}{\varphi(d)/d}[f_d(t)-f_d(t')]+O_D(d^{-1/2}). \tag{11}
$$

Expand $E(x)=\sum_{s\in\mathcal D}\mu(s)(\lfloor x/s\rfloor-x/s)$ by inclusion-exclusion and absolute convergence. Each $s=vu$ with $v\mid d$ and $(u,d)=1$ uniquely. For $u\le d^2$ the difference of sawtooths at $(jd+t)/s$ and $(jd+t')/s$ has period $u$ in $j$. Its full-period average equals
$$
 \frac1u[g(t/v)-g(t'/v)]
$$
by summing the $u$ equally spaced fractional parts, since $(d/v,u)=1$. The incomplete last period costs $O(u/J)$ per term. Summing even over all $v\le d,u\le d^2$ costs $O(d^5/J)$. Extending the main sum over $u$ to infinity costs at most
$$
 O\left(d\sum_{u\in\mathcal D,\ u>d^2} u^{-1}\right)=O_D(d^{-1/2}).
$$
The resulting factor is $\sum_{(u,d)=1,\ u\in\mathcal D}\mu(u)/u=\alpha/(\varphi(d)/d)$, and the $v$ sum gives the finite difference.

For $u>d^2$, assume for example $t\ge t'$. The intervals $(jd+t',jd+t]$ are disjoint. Together they contain at most $(J+1)d/s$ positive multiples of $s$. Thus the averaged difference of floors and the subtracted linear term cost at most $3d/s$ together. The sum for $s>d^2$ is $O_D(d^{-1/2})$ as above. Reversing the endpoints gives the same bound. This proves (11), also at jumps.

Taking $t'=0$ and the supremum in $t$, the right side of (11) attains absolute size at least $\alpha M_d-O_D(d^{-1/2})$ in the supremum. The left side is bounded by twice the largest $|E|$ through $d^9$. For large $X$ choose the largest $n$ with $d_n^9\le X$. By (3), $S_n\asymp\log X$. Now (10)–(11) give (2) by choosing $\max(2/3,\gamma)<\beta<b_*$. This proves Theorem 2.

## 6. Return to the original building blocks

Under (1) the error is $o(\log x)$. Apply [Theorem 2 of the structural reduction](why-prime-roots-survive.md#2-statement), using the proved classical RH as in that reduction. All labels have bounded degree since they lie in a fixed number field $F$. At each ordinary prime $p$ the system either keeps $p$, deletes it, or uses exactly one $q_p=p^{1/k_p}$ with $k_p\ge2$. The number of visible changes through $X$ is $O(1+\log\log X)$. Let $R$ be the primes with replacements.

Only finitely many replacements can lie in $F$. For clarity, $k_p\le [F:\mathbb Q]$ by Eisenstein. For $K$ the least common multiple of the possible indices, every embedding of $F$ in $\mathbb C$ takes $q_p$ to $q_p$ times a $K$th root of unity. If two replacements gave the same tuple of ratios over all embeddings, their quotient would have to be rational. Unique factorization makes this impossible for distinct primes and noninteger exponents $1/k_p$. There are only finitely many tuples.

Now remove these finitely many replacement labels altogether. On the count this applies $\prod_{p\in R}(I-T_{q_p})$ with $T_q f(x)=f(x/q)$, since a positive exponent can be stripped off in exactly one way. The resulting count is $C(x)$ for the ordinary primes with a set $D$ deleted, where $D$ includes $R$. We have
$$
 C(x)=\alpha x+O((1+\log x)^b),\qquad
 \alpha=\prod_{p\in R}(1-1/q_p).
$$
The visible count gives $\#\{p\in D:p\le X\}=O(1+\log\log X)$, hence $\sum_{p\in D}p^{-s}<\infty$ for every $s>0$. The density is algebraic by the finite product and equals $\prod_{p\in D}(1-1/p)$. If $D$ were infinite, Theorem 2 with $b<\gamma<b_*$ would contradict this error bound.

Finally for finite $D$ the density is rational. If $R$ is nonempty, the product $\prod_{p\in R}(1-1/q_p)$ is irrational. At any embedding each factor has modulus at least its original positive value by the triangle inequality, with strict inequality if that root moves. An embedding moving one chosen irrational root exists by separability and extension of embeddings. Thus the product changes in absolute value. It follows that $R$ is empty, $\alpha=1$ and $D$ is empty too. This proves Theorem 1.

The same last step shows why an extension beyond this result needs extra work. Allowing an infinite list of different square roots destroys the finite algebraic density after removal. Even exact agreement of all zeros in the open half-plane can coexist with such examples.

## 7. Reproducible finite checks

Use Python 3.10 or later to run the [checks](../../certificates/prime-birth/visible_deletion_waves.py) with assertions enabled.

~~~sh
python3 certificates/prime-birth/visible_deletion_waves.py
~~~

The script integrates 234 finite periods exactly and checks the finite version of (11) at 9,202 half-integer phases, including the jumps. For the length argument it tests 47,850 configurations of integer lengths at $\beta=2/3$, down to overlapping or coincident middle copies. Finally it calculates the whole polynomial $P$ in §4 in units of $1/\pi$ by exact fractions. The displayed corrections below are rounded.

| Period $d$ | Selected frequencies | $\pi P'(0)$ | $\pi(P(1)-P'(0))$ |
|---:|---:|---:|---:|
| 2,310 | 4 | $25/22$ | $-0.008933453$ |
| 15,015 | 5 | $3807/2002$ | $+0.001979444$ |
| 9,699,690 | 8 | $547783/293930$ | $+0.078676141$ |

The last column measures what would be missed by ignoring interactions and substituting $P(1)$ for $P'(0)$. The sign can change. These checks cover examples and identities. The estimates for all sufficiently large cutoffs and the arithmetic deductions are separate proof obligations.
