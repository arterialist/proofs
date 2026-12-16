# A logarithmic cost for changing a finite list

**17 December 2026 · Research draft for review.** This argument uses elementary Fourier analysis and the real axis of the zeta function. It uses no Riemann hypothesis or assumed match between zero sets. It is a partial result about the setting of [Beurling's uniqueness question and Pavlenkov's counterexample](https://arxiv.org/abs/2611.37453). No independent refereeing, formalization or priority claim is intended.

## 1. An example to keep in mind

Take away 2 and 3. Use a single building block of size $3/2$ in their place. Keep all the other primes. Everything we can make has the form $(3/2)^j n$ with $n$ coprime to 6. The number of allowed $n$ per unit length averages $1/3$. The scales add up to
$$
\frac13\left(1+\frac23+\left(\frac23\right)^2+\cdots\right)=1.
$$
The new product list has exactly the original average density. Its zeta zeros in $\Re s>0$ are exactly the original zeros because the ratio is $(1-2^{-s})(1-3^{-s})/(1-(3/2)^{-s})$. Yet the count sometimes runs ahead of $x$ by a constant times $\log x$ and sometimes falls behind by that much, on **every** sufficiently large interval $[X/2,X]$ with suitable fixed constants.

The trick is to see the small oscillations made by the same six-step counting pattern, repeated at different scales. A positive weight can select many of them together. The main difficulty is proving that the other oscillations cannot hide that effect. The estimates below apply even to irrational scale factors with exceptionally accurate rational approximations.

## 2. Scope

Count formal products of real generators $q>1$ with multiplicity as in [the wave recovery theorem](when-the-prime-waves-identify-the-primes.md). Suppose only finitely many ordinary primes are absent. Allow any locally finite collection of extra generators tending to infinity.

**Theorem 1.** If $a>0$ and $N_Q(x)=ax+o(\log x)$, the only possible changes are finitely many outright deletions and replacements of distinct deleted primes $p$ by one $p^{1/k}$ each, $k\ge2$. In these cases the error is bounded. At $a=1$ there is no change at all.

**Theorem 2.** For a finite modification let $D$ be the missing ordinary primes and $B$ the extra labels after one copy of each retained prime is canceled. The slope is
$$
a=\prod_{p\in D}(1-p^{-1})\prod_{q\in B}(1-q^{-1})^{-1}.
$$
Unless the changes have the stated form, there are $c_0,c_1>0$ such that, for every sufficiently large $X$,
$$
\sup_{c_0 X\le x\le X}|N_Q(x)-ax|\ge c_1\log X. \tag{1}
$$
If $B$ consists of a single extra label and $D$ is nonempty, when (1) applies we may take $c_0=1/2$ and obtain **both signs** separately with the corresponding lower bounds. Then the upper bound is also $O(\log X)$.

In particular any nonordinary system of normalized density with sublogarithmic error must omit **infinitely many** ordinary primes. A bound on the difference of the two prime counts does not say that only finitely many primes are absent. [Pavlenkov's construction](https://arxiv.org/abs/2611.37453) has bounded difference and infinitely many removals.

## 3. Why finitely many missing primes suffice

Under Theorem 1, $Z_Q(s)$ continues to $\Re s>0$ with only a simple pole at 1 by integrating the counting error. The Dirichlet series $Z_B$ of products of the extra labels, including 1, satisfies
$$
Z_B(s)=\frac{Z_Q(s)}{\zeta(s)}\prod_{p\in D}(1-p^{-s})^{-1}
\qquad (\Re s>1). \tag{2}
$$
The right side is analytic in a neighborhood of every positive real point, since the poles cancel at one and ordinary zeta does not vanish for $0<s<1$ by the alternating series. Hence $Z_B$ converges at every real $s>0$. To recall the positivity argument, if its real abscissa $b$ of convergence were positive, expand just to its right at $b+h$ in a disc of radius larger than $h$. In the variable $(b+h)-s$ all Taylor coefficients are nonnegative by differentiating the convergent series. Summing them at a positive distance greater than $h$ and interchanging nonnegative terms would give convergence to the left of $b$.

As $s\downarrow0$, partial summation gives
$$
Z_Q(s)=as/(s-1)+s\int_1^\infty (N_Q(x)-ax)x^{-1-s}\,dx=o(1/s).
$$
Since $\zeta(0)=-1/2$, (2) is $o(s^{-1-|D|})$. Already $|D|+1$ extra labels would supply $\gg s^{-1-|D|}$ by multiplying their geometric series. Thus $|B|\le |D|$. This step uses only the real-axis information.

## 4. Reduce finite changes to one repeated scale

Put $d=\prod_{p\in D}p$ and $\alpha=\varphi(d)/d$, including $d=1$. Let
$$
C_d(x)=\#\{1\le n\le x:(n,d)=1\},\qquad f(x)=C_d(x)-\alpha x \quad(x\ge0).
$$
Extend $f$ periodically with period $d$. It is bounded and has bounded variation on one period. Its average $\bar f$ is zero for $d>1$ by symmetry, or by inclusion-exclusion on the floors. For $d=1$ it is $-1/2$.

For finite $B$ the slope follows by summing $C_d(x/u)$ over all formal products $u$ of $B$ and using dominated convergence after division by $x$. Write $E(x)=N_Q(x)-ax$, and $T_b g(x)=g(x/b)$. Fix one occurrence $q\in B$. Removing each of the other occurrences by subtraction gives
$$
E_q(x)=\prod_{b\in B\setminus\{q\}}(I-T_b)E(x)
=\sum_{j\ge0} f(x/q^j). \tag{3}
$$
The right side converges because $f(y)=-\alpha y$ for $0\le y<1$. In particular it is $O_q(1+\log(2+x))$ with constants also depending on $d$. For $X\asymp q^m$ and $X/2\le x\le X$, the tail after $j=m-1$ is bounded independently of $m$. A lower bound of order $m$ for the first $m$ terms therefore implies (1), since the left side has only finitely many evaluations of $E$ at fixed dilations. When $d=1$, the mean alone gives such a bound by integration on this interval. The error for the $j$th term in that average is $O(q^j/X)$ and the sum of those errors is bounded.

## 5. The frequency that survives

Use Fourier coefficients
$$
\widehat f(h)=d^{-1}\int_0^d f(y)e^{-2\pi i h y/d}\,dy.
$$
For $h\ne0$, integration against the jumps and inclusion-exclusion give
$$
\widehat f(h)=\frac1{2\pi i h}\sum_{\substack{1\le n\le d\\(n,d)=1}}e^{-2\pi i h n/d}
=\frac{\mu(d)}{2\pi i h}\prod_{\substack{p\mid d\\p\mid h}}(1-p). \tag{4}
$$
In particular $|\widehat f(h)|\ll_d 1/|h|$. A fundamental frequency of the $i$th copy of $f$ can be exactly repeated by a harmonic of the $(i+n)$th copy when $q^n$ is an integer. Define
$$
L(q)=\sum_{\substack{n\ge0\\q^n\in\mathbb N}}\widehat f(q^n). \tag{5}
$$
If no positive power is an integer then $L(q)=\widehat f(1)\ne0$. Otherwise let $r=q^k$ be the first positive integer power. The positive indices in (5) are precisely multiples of $k$. Indeed $r^{n/k}$ integral forces $k/\gcd(n,k)$ to divide all prime-factor exponents of $r$, contrary to minimality unless it is one. Consequently
$$
L(q)=\frac{\mu(d)}{2\pi i}
\left(1+\frac{\prod_{p\mid(r,d)}(1-p)}{r-1}\right).
$$
Here and below $(r,d)$ in a divisibility condition denotes the gcd. The numerator in the fraction has magnitude $\varphi((r,d))$. When $(r,d)=1$ the numerator is positive. Otherwise its magnitude is at most $(r,d)-1\le r-1$, with equality only when $(r,d)=r$ is prime. Thus the sole obstruction is $r=p$ for some $p\in D$. This includes $q=p$, which was already canceled in defining $B$.

## 6. A positive weight for any real $q>1$

Here is the analytic estimate used in (3). For any real periodic function of bounded variation as above with $L(q)\ne0$, the centered sum
$$
S_m(x)=\sum_{0\le j<m}(f(x/q^j)-\bar f)
$$
takes values $\ge c m$ and $\le -c m$ in $[X/2,X]$ for every large $X$, with $m=\lfloor\log_q(X/A)\rfloor$ and a fixed sufficiently large $A$. We prove this without any general separation assumption on the powers of $q$.

Choose a nonnegative Schwartz function $W$ of integral one whose Fourier transform, using $e^{-2\pi i t x}$, is supported in $[-1,1]$. Take the normalized squared modulus of the inverse transform of a smooth bump supported in $[-1/2,1/2]$. Let $R=C d q^m$ with $C$ large. Use the probability weight
$$
d\nu(x)=R^{-1}W((x-3X/4)/R)\,P(x)\,dx,
\quad
P(x)=\prod_{i\in I}\left(1+\cos(2\pi q^{-i}x/d+\theta)\right). \tag{6}
$$
The indices $I$ are the multiples of a fixed integer $l$ in $[0,m-1-K]$ where $K$ is another fixed integer. Parameters will be fixed in the order $K,l,C,A$.

Frequencies of $P$ have the form $s/d$ for $s=\sum_{i\in I}e_i q^{-i}$, $e_i\in\{-1,0,1\}$. If $q^l\ge 6$, different vectors give sums separated by at least $q^{-(m-1)}/2$. At the first difference the leading coefficient has modulus at least one, and the remaining terms cost at most $2/(q^l-1)$ times its scale. Hence the mass of (6) is exactly one for large $C$, since only the zero vector survives the Fourier cutoff. The same support argument applied to $y^2W(y)$ gives
$$
\int (x-3X/4)^2\,d\nu(x)=R^2\int y^2W(y)\,dy. \tag{7}
$$

In the integral of $S_m$, a harmonic $h\ne0$ at index $j$ can contribute against a frequency $-s/d$ only when
$$
|h q^{-j}-s|\le d/R=q^{-m}/C. \tag{8}
$$
Each coefficient of $P$ has magnitude at most one and the smooth averaging factor also has magnitude at most one. The calculation is valid for the periodic Fourier series by testing against Schwartz functions, or by taking Fejér means and then using bounded convergence. For fixed $m$ only finitely many harmonics can satisfy (8).

Consider $s>0$ and write $i$ for its first index. Thus $s=q^{-i}(1+\eta)$ with $|\eta|\le 1/(q^l-1)$. For $l,C$ large, (8) requires $h>0$ and $j\ge i$, since $q^{-1}(1+1/(q^l-1))+1/C<1$. For $n=j-i\ge0$ one has $h\asymp q^n$. We separate the two ranges.

* For $0\le n\le K$, take $l,C$ sufficiently large that $q^K/(q^l-1)+1/C$ is less than $1/2$ and less than the distance of each nonintegral $q^n$ in this finite list from the nearest integer. Then (8) requires $h=q^n$ integral. The singleton vector $s=q^{-i}$ already gives equality. The separation of the vectors and large $C$ exclude every other one.
* For $n>K$, the possible $h$ in (8) number at most $C_2\,3^{n/l}$ for each fixed $i,j$, with $C_2$ independent of $K,l,C$ once $q^l\ge6$ and $C\ge4$. Indeed there are at most $3^{n/l}$ choices of coefficients strictly after $i$ through $j$. After multiplication by $q^j$, all later indices together have magnitude bounded by $1/(1-q^{-l})$. Each prefix thus allows only a bounded number of integers. For each $h$ there is at most one full vector by separation. The absolute contribution for this $i,j$ is $O_f(3^{n/l}q^{-n})$ by Fourier decay.

The negative frequencies are the conjugates. The coefficient of $P$ at the negative singleton frequency is $e^{-i\theta}/2$. When matching exactly in (8), the smooth averaging factor equals one even though the weight was translated. Consequently
$$
\int S_m\,d\nu
=|I|\left(\Re(e^{-i\theta} L(q))
+O_{f,q}\left(\sum_{n>K}q^{-n/2}\right)\right). \tag{9}
$$
Here $l$ is large enough that $3^{1/l}\le q^{1/2}$, and the tail includes extending (5) to infinity. The constants can be taken independent of the subsequent choices of $l,C,A$. Choose $K$ first to make the error less than $|L(q)|/4$, then $l,C$ as required. Choose the phase once for each of the two signs. Since $|I|\gg_l m$, the resulting signed integrals have the desired order. Finally take $A$ large enough that (7) makes the mass outside $[X/2,X]$ arbitrarily small, using $R/X\le Cd/A$. Since $\|S_m\|_\infty\le 2m\|f\|_\infty$, less than half the lower bound can be lost there. This proves the estimate.

## 7. Finish the classification

For $d>1$ and any unaccounted-for label $q$ with $L(q)\ne0$, apply §6 in (3). For $d=1$ use the mean bound of §4. There remains only the possibility that each extra label is a root of a deleted prime. Two labels $p^{1/k_1},p^{1/k_2}$ for the same prime, counting copies separately, give at least $n+1$ different products at $p^n$ by splitting $n$ into two parts. The jump alone forces an absolute error at least $(n+1)/2$ on one side. Take $n=\lfloor\log_p X\rfloor$ for (1), enlarging the interval slightly on the left if needed.

If each root has its own deleted prime, the quotient of zeta functions is a finite product of $1-p^{-s}$ and the geometric polynomials $\sum_{j=0}^{k-1}p^{-js/k}$. Its finite Dirichlet expansion $\sum A_\lambda\lambda^{-s}$ yields $N_Q(x)=\sum A_\lambda\lfloor x/\lambda\rfloor$, with bounded error. A root replacement makes the slope irrational by the embedding argument in [§6 of the wave recovery theorem](when-the-prime-waves-identify-the-primes.md#6-from-finitely-many-coefficients-to-the-exact-list). With only deletions the slope is less than one unless none occurred. This proves both theorems.

**What the finite argument leaves open.** The period $d$ and the many fixed dilations in (3) enter the constants. Letting the set of omitted primes grow with $X$ without new estimates would invalidate this proof. The result for infinitely many changes in [the wave recovery theorem](when-the-prime-waves-identify-the-primes.md) instead uses a bounded logarithmic mean square and partial spectral information.

## 8. A fully explicit inequality for a rational extra scale

For the single extra label $q=u/v$ with $u>v\ge2$ coprime and $d>1$, there is a short proof of an explicit bound valid for **every** $m\ge1$:
$$
\sup_{0\le x\le d u^{m-1}}|E_q(x)|\ge \frac{m}{4\pi}. \tag{10}
$$
Average $\sum_{0\le j<m} f(x/q^j)$ over the common period $d u^{m-1}$ with the nonnegative weight
$$
\prod_{0\le i<m}\left(1+\mu(d)\sin(2\pi q^{-i}x/d)\right).
$$
It has mean one. In fact, for a nonempty signed sum of these frequencies let $i,k$ be the least and greatest chosen indices. With common denominator $u^k$ and the factor $1/d$ suppressed, its numerator is coprime to $u$ if $k>0$, by reduction modulo every prime dividing $u$. This also excludes a zero sum when $k>0$, and $k=0$ is immediate. If this signed sum equals $h(v/u)^j$ for an integer $h\ne0$ then $j\ge k$. Canceling $v^i$ and reducing modulo any prime factor of $v$ gives $j\le i$. Hence $i=k=j$ and $|h|=1$.

By (4) the weighted mean is therefore $m/(2\pi)$. But the sum telescopes to $E_q(x)-E_q(x/q^m)$. At least one term must have absolute value at least $m/(4\pi)$ somewhere in the stated range. For $q=3/2$ the right endpoint in (10) is $6\cdot3^{m-1}$. This bound needs no unspecified constants.

### Finite checks

The [exact arithmetic script](../../certificates/prime-birth/finite_generator_changes.py) checks ordinary Möbius division against the expected polynomial for all 256 choices of retaining, deleting, square rooting or cube rooting each of 2, 3, 5, 7 through $x=128$. It uses sixth powers to avoid roundoff. It also tests the rational frequency argument at $3/2,4/3,11/7$. At $3/2$ and $m=12$ it checks 531,440 nonconstant sign vectors and finds exactly the 24 predicted singleton matches.

For the example in §1 it sweeps every jump at exact dyadic rational locations. The infimum may be a left limit. A single endpoint can make a growing discrepancy look very small.

| $X$ | $N_Q(X)-X$ | Infimum on $[X/2,X]$ | Supremum there |
|---:|---:|---:|---:|
| 16 | −1 | −1.75 | 1.609375 |
| 256 | −2 | −3.5 | 2.75 |
| 4,096 | 1 | −5.171875 | 4.75 |
| 65,536 | 3 | −7 | 6.75 |
| 1,048,576 | 1 | −9.5 | 9.125 |

Run with Python 3.10 or newer from the repository root.

~~~sh
python3 certificates/prime-birth/finite_generator_changes.py
~~~

These checks concern finite identities and examples. They cannot validate the limiting arguments.
