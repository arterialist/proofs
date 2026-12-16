# Why prime roots survive

**17 December 2026 · Proposed rigidity theorem for review.** This is a partial result about [Pavlenkov's counterexample and revised Beurling conjecture](https://arxiv.org/abs/2611.37453). It uses a spectral or prime-count hypothesis in addition to accurate counting of products. Classical RH enters through the estimates indicated below. See the [independent checks of RH](https://math.mit.edu/~drew/shortgrh/). This argument has not been independently refereed or formalized. No claim of priority is made.

## 1. The result in ordinary language

Suppose a different set of building blocks, possibly with infinitely many changes, can imitate the integers unusually closely. Give the observer one more piece of information. Either the two lists of building blocks keep close enough in number, or the two zeta functions have the same zeros in the open right half-plane.

Why do square roots keep showing up in the examples? A square root of a prime can be used twice to give back the original prime. In this way an infinite sequence of repeated uses needs only a **finite** list of new possibilities at each changed prime. The same reasoning works for any exact root. An unrelated new block usually leaves a new trace at every power.

We show that if all the blocks are algebraic numbers of bounded degree, **only deletions and exact roots can survive** under the hypotheses below. The degree is the minimum degree of a nonzero polynomial with integer coefficients having the number as a root. The coefficients can be arbitrarily large. The system need not lie in a single number field. In particular a different square root for every prime is allowed by the degree restriction.

Two quite different measurements enter the argument. When the counting error is a vanishing fraction of a logarithm, a weighted comparison of zeta functions limits the number of exceptions to six. A second comparison on the original number line shows that even one such exception would cost at least a logarithm in the counting error. The second step has to work in the presence of all the infinitely many other changes.

## 2. Statement

A discrete Beurling system $Q$ is a locally finite collection of labels greater than one tending to infinity. Count every finitely supported vector of nonnegative integer exponents once, including the empty product. Let $N_Q(x)$ count those with product at most $x$. Write $P$ for the ordinary primes, $\pi_Q,\pi$ for the counts of the two lists, and $Z_Q$ for the Dirichlet series of products with its usual Euler product. Assume for some $a>0$ and $0\le b<\infty$ that
$$
E(x)=N_Q(x)-ax=O((1+\log x)^b)\qquad(x\ge1).
\tag{1}
$$
This gives a meromorphic continuation of $Z_Q$ to $\Re s>0$, with just a simple pole of residue $a$ at 1, by integrating the count. Assume
$$
H(s)=Z_Q(s)/\zeta(s)\ \text{is holomorphic and nonvanishing on }\Re s>0.
\tag{2}
$$
Two alternative sufficient conditions for (2) are as follows.

* A bound $\pi_Q(x)-\pi(x)=O(x^\theta)$ with $\theta<1/2$. Partial summation of the log Euler products gives a nonvanishing quotient to the right of $\max(0,\theta)$. This gives exact inclusion of the ordinary zeros by RH. The [zero matching result](from-inexact-zeros-to-nearly-every-prime.md#1-the-question-and-the-result) gives (2).
* The one-sided zero matching hypothesis in the logarithmic row of that same result. This permits errors in the zero positions.

Call a label **exceptional** if it is not $p^{1/k}$ for any ordinary prime $p$ and positive integer $k$, including $k=1$.

**Theorem 1.** Under (1) and (2), at most $3\lfloor 2b\rfloor+\lfloor b\rfloor$ algebraic labels of $Q$ are exceptional, counting occurrences. If $E(x)=o(\log x)$ at most six are exceptional. For $b<1$ there are at most three and every two exceptional algebraic labels have an ordinary prime in the group of their products with arbitrary integer exponents. For $b<1/2$ there are no exceptional algebraic labels. No restriction on the remaining real labels is needed for this assertion.

**Theorem 2.** Assume (2), $E(x)=o(\log x)$, and that all labels have algebraic degree at most a fixed $d$. Then there are no exceptions. More precisely, a system as above consists of a choice, at each ordinary prime $p$, to omit it or to use a single $p^{1/k_p}$, with $1\le k_p\le d$. There are $O(1+\log\log X)$ changes visible through $X\ge3$, counting each omitted $p\le X$ and each replacement with $p^{1/k_p}\le X$. If $D$ is the set of outright deletions and $R$ the set of replacements with $k_p>1$, then
$$
a=\prod_{p\in D}(1-1/p)
\prod_{p\in R}(1+p^{-1/k_p}+\cdots+p^{-(k_p-1)/k_p}).
\tag{3}
$$

This is a necessity statement. The density identity alone does not suffice for (1). [Infinitely many square-root changes](many-arithmetics-with-one-count.md) can meet the hypotheses even at $a=1$. The revised Beurling question asks for uniqueness at a smaller error without (2) and without a degree restriction. The theorem here does not give that.

Two basic facts will be useful.

1. Among any finite collection of labels the number in excess of the rational rank of their logarithms is at most $\lfloor b\rfloor$. More than this many independent relations would give independent integer vectors $v_1,\ldots,v_m$ with $m>b$ and zero log sum. Split each into its positive and negative parts, giving two formal recipes of the same value $x_i>1$. Take $n$ copies of each pair, distributing them between the two recipes in every possible way. The $(n+1)^m$ combined recipes are distinct by independence and give the same value $(\prod_i x_i)^n$, contradicting (1) by the size of the jump. If $E(x)=o(\log x)$, even one relation is impossible. In that case all products are distinct.
2. We will use a simple separation estimate. For a fixed finite list of nonzero algebraic numbers, multiply powers of them with exponents $O(M)$ and add $O(M)$ such terms, allowing integer coefficients of absolute value at most $\exp(O(M))$. Every nonzero result has magnitude at least $\exp(-C M)$ for $M\ge1$. Indeed a fixed integer clears the denominators of the numbers and their inverses. A power of this integer of exponent $O(M)$ clears the whole expression. All conjugates are at most exponential in $M$. The nonzero algebraic integer has nonzero integral norm. This proves the estimate. It also works after adjoining a single algebraic integer $u$ of bounded degree with all conjugates at most $\exp(O(M))$ when $u$ occurs only linearly, uniformly in $u$. We will not adjoin all the varying radicals at once.

## 3. Measuring a fixed set of labels

Fix $h\ge1$ algebraic labels $q_1,\ldots,q_h$ whose logarithms are rationally independent. Suppose there is a character on the finite group $G$ below that is nontrivial on the class of every ordinary prime represented in their rational span. We show
$$
b\ge h/2.
\tag{4}
$$
Put $L\to\infty$, $\sigma=1/L$, $M=\lfloor L^\delta\rfloor$ with any fixed $0<\delta<1$. Take an even nonnegative Schwartz function $W$ of integral one with smooth Fourier transform supported in $[-1,1]$ in the convention with kernel $e^{-itv}$. One can square an inverse transform of a smooth bump of half the support and normalize. Use the probability measure
$$
d\nu(t)=\frac1L\int_{e^L}^{e^{2L}} W(t/U)\,\frac{dU}{U^2}\,dt.
$$
Its Fourier transform vanishes outside $[-e^{-L},e^{-L}]$. We have
$$
\int |H(\sigma+it)|^2\,d\nu(t)\le L^{2b+o(1)}.
\tag{5}
$$
Indeed on $1\le|t|\le e^{4L}$ the density is $O(1/(L|t|))$, by substituting $t/U$. Apply [the left-edge estimates](from-inexact-zeros-to-nearly-every-prime.md#6-the-two-estimates-on-the-left-edge) with this $\sigma$. The Plancherel integral for $|Z_Q|^2/t^2$ is $O(L^{2b+1})$ by (1). The functional equation and RH give $|\zeta(\sigma+it)|^{-2}\ll |t|^{-1}L^{o(1)}$ in that range. The same argument works with any fixed multiple of $L$ as the log height, since $\sigma\log |t|$ is bounded. For $|t|\le1$ the density is $O(e^{-L})$ and the integrand is polynomial in $L$. Beyond $e^{4L}$ use rapid decay and polynomial growth as in [the visible changes estimate](how-many-changed-primes-can-stay-hidden.md#2-a-bound-on-the-cost-of-giving-some-times-more-weight). Averaging the log height in (5) saves an essential factor $L$.

Let $S$ be the ordinary primes whose logarithms lie in the rational span of the selected logarithms. There are at most $h$ such primes by unique factorization. Use the nonnegative weight
$$
R(t)=\prod_{i=1}^h F_M(t\log q_i)\prod_{p\in S}(1-\cos(t\log p)),\qquad
F_M(y)=\sum_{|n|<M}(1-|n|/M)e^{iny}.
$$
The last polynomial is the normalized square of the modulus of a geometric sum. The factors involving $S$ are important when a power of $q_i$ is a prime power but $q_i$ is not an exact prime root.

Write $c_M=\int R\,d\nu$. It is bounded above and below by positive constants for all sufficiently large $L$. To see this, the separation estimate in §2 shows that only exact zero frequencies survive. The first product alone has constant coefficient 1 by the independence of the selected logarithms. Put
$$
G=\langle q_i,\ p\in S\rangle/\langle q_i\rangle,
$$
where the brackets mean the multiplicative group generated, using all $q_i$. This quotient is a finite abelian group. Each frequency from the second product whose monomial lies in $\langle q_i\rangle$ has a unique cancellation by a fixed integer exponent vector in the first product. Its Fejér coefficient tends to 1. All others have mean zero. Consequently
$$
\lim c_M=\frac1{|\widehat G|}\sum_{\chi\in\widehat G}
\prod_{p\in S}(1-\Re\chi([p]))>0.
$$
Here $\widehat G$ is the finite group of characters. The identity follows from their orthogonality. At least one summand is positive by our character hypothesis. The empty product is 1. For $h=1,2$ it suffices that $\prod q_i^{\mathbb Z}$ contain no ordinary prime. Indeed the characters trivial on any one of the nontrivial classes $[p]$ form a proper subgroup and two proper subgroups cannot cover a group.

Set $\rho=R/c_M$. Then $\int\rho\,d\nu=1$ and $\|\rho\|_\infty\ll M^h$. Jensen's inequality and (5) give
$$
\int \rho(t)\log|H(\sigma+it)|\,d\nu(t)
\le \tfrac12\log\big(\|\rho\|_\infty\int|H|^2\,d\nu\big)
\le b\log L+\tfrac h2\log M+o(\log L).
\tag{6}
$$

## 4. What the selected labels contribute

We evaluate the left side of (6) using the log Euler series. The calculation is the compact-frequency test in [§3 of the visible changes proof](how-many-changed-primes-can-stay-hidden.md#3-test-simultaneously-for-many-missing-primes). In detail, choose the branch of $\log H$ from $\Re s>1$. It has at most logarithmic growth in height on each fixed strip $\sigma\le\Re s\le2$ by the circular log estimate there and (2). Test on the line 2 and shift to $\sigma$ against the inverse Fourier transform of a smooth compactly supported function. Rapid decay justifies the shift. This identifies $\log H(\sigma+it)$ in distributions against the required tests with the signed sum of masses $v^{-j\sigma}/j$ at the frequencies of $v^j$, positive for labels of $Q$ and negative for ordinary primes. We may do this separately for each $L$. Only finitely many terms meet the Fourier support of $\rho\,d\nu$.

For each selected $q_i$,
$$
\int \rho(t)\cos(jt\log q_i)\,d\nu(t)=1+O(j/M)\quad (1\le j\le M).
$$
Indeed the same constant-coefficient calculation as for $c_M$ shifts one Fejér index by $\pm j$, changing its weight by at most $j/M$. Only a fixed finite number of terms from the second product occur. For $j>M+C$ the integral vanishes, with $C$ fixed. To verify there are no near-matches missed here, frequencies of $\rho$ have size $O(M)$, so only $j=O(M)$ can enter. The algebraic separation of §2 then applies. Weighting by $q_i^{-j\sigma}/j$ gives a total contribution $\log M+O(1)$ per selected label.

An ordinary prime power $p^j$ can contribute only if it equals a monomial of the weight exactly. Indeed, any near-match has $\log(p^j)=O(M)$ so the integer $p^j$ itself may be used as a coefficient in the separation estimate. Thus $p\in S$. The contribution of each such prime is
$$
\int \rho(t)\log |1-p^{-\sigma-it}|\,d\nu(t)\ge -O(1).
$$
The entire single-prime series can be used by absolute convergence at $\sigma>0$. For $0\le r\le1$, $(1-\cos y)\log |1-re^{iy}|$ is bounded below uniformly, since $|1-re^{iy}|^2=(1-r)^2+2r(1-\cos y)$. The remaining cosine factors are bounded and the first product integrates to 1.

**Other labels, possibly transcendental.** A contribution from another label $v$ requires some $j\ge1$ and integers $m_i=O(M)$ with
$$
\left|j\log v-\frac1D\sum_i m_i\log q_i\right|\le e^{-L},
\tag{7}
$$
where $D$ clears the fixed denominators of the logarithms of the primes in $S$ in the chosen basis. The number of such labels is bounded independently of $L$.

To prove this, suppose we have $n$ such labels, with $n$ a fixed large integer, and choose one witness for each. Put $K=\lfloor L^{(1-\delta)/2}\rfloor$. For $0\le c_\ell\le K$ form $\prod_{\ell=1}^n v_\ell^{j_\ell c_\ell}$. There are at least $(K+1)^n/D^h$ choices for which the vectors $A_i=\sum_\ell c_\ell m_{\ell i}$ have the same residues modulo $D$. For each coordinate choose $B_i$ the largest $A_i$ in this class. Multiply each product by the selected labels with exponents $(B_i-A_i)/D$, which are nonnegative integers. These remain distinct formal recipes. Their logarithms are all within $nK e^{-L}$ of the common value $\sum_i B_i\log q_i/D=O_n(KM)=o(L)$. Thus all lie in an ordinary interval of length less than one. By (1) there are $O_n(L^b)$ such products, impossible when $n(1-\delta)/2>b$.

Each of these finitely many other labels contributes at least $-\log 2$, since $-\log |1-v^{-s}|\ge-\log 2$ in the half-plane. All remaining labels contribute zero. We have proved
$$
h\log M-O(1)\le\int\rho\log |H|\,d\nu .
$$
Comparison with (6) gives $h\delta/2\le b$. Let $\delta$ tend to one to obtain (4).

If $b<1/2$, a single exceptional algebraic label contradicts (4). If $b<1$, every pair of exceptional algebraic labels must generate a group containing an ordinary prime. Such a prime uses **both** labels with nonzero exponents, since no one label generates a prime. Primes obtained from distinct pairs are different by rational independence of the selected logarithms. Four exceptional labels would therefore give six distinct ordinary primes in a rational span of dimension four, impossible.

It follows more generally that at most $3\lfloor 2b\rfloor$ **independent** exceptional algebraic labels can occur. Take $n$ such labels. At most $n$ ordinary primes have their logs in their rational span. For each of these primes whose unique representation uses at least two labels, choose two among the labels used and connect their indices by an edge. This graph has at most $n$ edges. It contains an independent set of at least $n/3$ vertices. Indeed order the vertices uniformly at random and keep a vertex precisely when it comes before every neighbor. The expected size is $\sum_i 1/(1+\deg(i))\ge n/3$ by Cauchy–Schwarz.

For the selected indices, every ordinary log-prime in their span is a multiple of just one selected logarithm. No such prime is an integer power of its label, by exceptionality. Their classes in the group $G$ of §3 are therefore nontrivial and generate a direct product of their cyclic subgroups by independence of the coordinates. Choose a character nontrivial on all of them. This is precisely what is needed for (4). The selected set has size at most $\lfloor 2b\rfloor$ and the bound follows. Restoring the at most $\lfloor b\rfloor$ redundant labels in §2 proves the first claim of Theorem 1. Under sublogarithmic error there are no redundant labels and taking $b=1$ gives six.

## 5. Reduction to one exceptional label

Assume from now on that $E(x)=o(\log x)$ and all degrees are bounded by $d$. Use (1) with $b=1$. The [visible changes result](how-many-changed-primes-can-stay-hidden.md#1-result) applies by (1) and (2). By Theorem 1, with at most six exceptions every label is $p^{1/k_p}$, with $k_p\le d$ by Eisenstein. There is at most one such label at any prime. For $k\ge2$ and $p^{1/k}\le X+1$, the distance to an integer $m$ within $1/4$ is at least $1/(k(X+2)^{k-1})$, by $|p-m^k|\ge1$. Hence every genuine movement is visible at the resolution $\exp(-(\log X)^2)$ for large $X$. The finitely many exceptional labels pose no difficulty, including the possibility of an integer composite. This proves the asserted $O(1+\log\log X)$ count for outright deletions and replacements, even before removing the exceptions.

Suppose one exception $q$ remains. We may remove any fixed finite list of other labels $v$ by applying $I-T_v$ to the count with $T_vg(x)=g(x/v)$. This simply discards positive exponents of $v$, replaces $a$ by $a(1-1/v)$ and preserves the sublogarithmic error. Remove all other exceptional labels. Put $K=\operatorname{lcm}(1,\ldots,d)$ and $F=\mathbb Q(q)$. We will also remove finitely many more radical labels so that the following holds. For a product
$$
u=\prod_{p\in R} p^{e_p/k_p},\qquad 0\le e_p<k_p,
\tag{8}
$$
of finite support in the remaining replacements, $u\in F$ implies $u=1$.

Indeed, among all nonzero $v\in F$ with $v^K\in\mathbb Q$, there are only finitely many classes modulo multiplication by a nonzero rational number. For each embedding of $F$ in the complex numbers the ratio of the image of $v$ to $v$ is a $K$th root of unity. Two elements with the same finite tuple of ratios have rational quotient. Take the finite union of the prime supports of the $K$th powers of representatives. Remove the radical labels over those primes. Now every prime exponent of $u^K$ outside that union would have to be a multiple of $K$ if $u\in F$, proving the assertion.

Use $D,R,a,E$ for the resulting sets, slope and error. Denote the products (8) by $\mathcal U$ and the squarefree products of primes of $D$ by $\mathcal D$, including 1 in both. Introduce the list with its indicated indexing, combining no coincident terms,
$$
s=d' u q^j,\qquad d'\in\mathcal D,\quad u\in\mathcal U,\quad j\ge0,\qquad c_s=\mu(d').
$$
Here $\mu(d')$ is $(-1)$ raised to the number of its prime factors. The number of terms through $X$ is bounded by a power of $1+\log X$, because at most $O(1+\log\log X)$ primes are involved, each with a bounded number of choices, and $j=O(1+\log X)$. In particular $\sum_s s^{-\eta}<\infty$ for every $\eta>0$. Separating the complete powers of each root and using inclusion-exclusion for outright deletions gives
$$
N(x)=\sum_s c_s\lfloor x/s\rfloor,\quad
a=\sum_s c_s/s,\quad
E(x)=\sum_s c_s(\lfloor x/s\rfloor-x/s).
\tag{9}
$$
The middle equality follows by dominated convergence. We will force a contribution of size proportional to $\log X$ from (9).

## 6. A positive weight on the ordinary number line

If some positive power of $q$ is rational, let $t$ be the smallest such exponent, say $q^t=A/B$ in lowest terms with $A>B\ge1$. Take $d_0$ to be the product of all primes in $D$ dividing $AB$. If there is no rational power, put $d_0=1$. The positive rational powers at integral exponents occur exactly at multiples of $t$ by division with remainder.

Write $X$ for a large real number, fix small constants $0<c<c'<1$ to be specified, and put $m=\lfloor c\log_q X\rfloor$. Take an index spacing $l$ so large that $q^l\ge6$, allowing further increases later. Use
$$
I=\{0,l,2l,\ldots\}\cap[0,m],\qquad
P(x)=\prod_{i\in I}\left(1+\sin(2\pi x q^{-i}/d_0)\right).
$$
Use an even, nonnegative Schwartz probability density $V$ with smooth Fourier transform supported in $[-1,1]$, now with kernel $e^{-2\pi i yx}$. The measure $d\omega=X^{-1}V(x/X)P(x)\,dx$ has mass 1 and second moment $X^2\int y^2V(y)\,dy$. Indeed its nonconstant frequencies are $\lambda/d_0$ for
$$
\lambda=\sum_{i\in I}\epsilon_iq^{-i},\qquad \epsilon_i\in\{-1,0,1\},
$$
and different vectors give values separated by at least $q^{-m}/2$ by comparing the first difference with the geometric tail. The Fourier transforms for $V$ and $y^2 V$ thus see only the constant term. The sum of absolute coefficients of $P$ is at most $2^{|I|}\ll X^c$ if $l$ is sufficiently large.

Extend $E$ oddly to the real line, ignoring values at individual jumps. By sublogarithmic error and these two moments
$$
\left|\int E\,d\omega\right|=o(\log X).
\tag{10}
$$
For example use $|E(x)|\le C_\epsilon+\epsilon\log(2+|x|)$, $\log(2+|x|)\le\log(2+X)+|x|/X$ and Cauchy–Schwarz, then let $\epsilon$ tend to zero. We next compute this integral in a second way.

**Removing remote terms.** In (9) truncate at $s\le X^4$. The omitted terms cost $O(X^{-1})$ in the integral, since each absolute summand is at most $|x|/s$ and $\sum_s s^{-1/2}<\infty$. For the retained terms the odd extension is, almost everywhere,
$$
f(x/s)-\tfrac12\operatorname{sgn}(x),\qquad
f(y)=1/2-\{y\}.
$$
The sign term against the constant frequency vanishes. Against any other frequency it costs $O(X^{c-1})$ by integration by parts on the two half-lines. Summing the absolute coefficients and the polylogarithmic number of terms gives $o(1)$ if $2c<1$.

The periodic function $f$ has mean zero and coefficient $1/(2\pi i h)$ at a nonzero harmonic $h$. One may take Fejér means, bounded uniformly, before integrating. For fixed $X$ only finitely many harmonics survive. The required matching condition for a positive $\lambda$ is
$$
|h/s-\lambda/d_0|\le X^{-1},\qquad h\ge1.
\tag{11}
$$
Negative frequencies give the conjugates. For $\lambda=0$ the integral vanishes by oddness. For $s>X^{c'}$ the number of possible $h$ is $O(1+s/X)$ and $h\gg s X^{-c}$. Thus the total cost for such $s$ is at most
$$
(1+\log X)^{O(1)}X^{2c}(X^{-c'}+X^{-1})=o(1)
$$
on requiring $2c<c'$.

**Exactness for the remaining terms.** For $s\le X^{c'}$ condition (11) implies $h d_0=d'u q^j\lambda$. Indeed the difference has magnitude $O(X^{c'-1})$. If it is nonzero, its magnitude is at least $\exp(-C c'\log X)$ by the uniform separation in §2. Here $j,m=O_q(c'\log X)$, $d',h\ll X^{c'}$, and $u$ is an algebraic integer of degree at most $K$ with every conjugate of magnitude $u\le X^{c'}$. The constant $C$ is fixed independently of $c,c'$ and $l$. First choose $c'$ sufficiently small, then $0<c<c'/3$. Exactness follows for large $X$. Since $q^j\lambda\in F$ is nonzero, this forces $u\in F$, hence $u=1$. This step is why a degree bound on individual labels is useful even though their joint field can have infinite degree.

We can now sum exact matches over **all** $d',j$ at $u=1$ at cost $o(1)$. For the newly included terms $s>X^{c'}$, the absolute cost per frequency is at most
$$
C X^c\sum_{s>X^{c'}}s^{-1}\ll X^{c-3c'/4}
$$
using $\sum_s s^{-1/4}<\infty$. With the sum of the absolute coefficients this tends to zero.

## 7. Single frequencies cannot cancel

A positive frequency using just index $i$ is $\lambda=q^{-i}$. Together with its negative, an exact match contributes $c_s/(2\pi h)$, by the sine coefficient at the opposite frequency. We need the sum over
$$
h=(d'/d_0) q^{j-i}\in\mathbb N .
$$
Write $d'=v w$ with $v\mid d_0$ and $(w,d_0)=1$. The sum over $w$ produces the fixed positive product
$$
\alpha_0=\prod_{p\in D,\ p\nmid d_0}(1-1/p)>0
$$
since the deleted primes have summable reciprocals. When $q^t=A/B$ exists, every such $w$ is coprime to $AB$. For $j=i$, only $v=d_0$ works. For $j<i$ there is no match, since even a rational power would leave a factor of $A$ in the denominator. For $j>i$ there are no matches unless $B=1$ and $j-i$ is a multiple of $t$. In that case every $v\mid d_0$ works. Using $\sum_{v\mid d_0}\mu(v)d_0/v=\varphi(d_0)$, the contribution per selected index is
$$
C_0=\frac{\alpha_0}{2\pi}
\begin{cases}
\mu(d_0)+\varphi(d_0)/(A-1),&q^t=A\ \text{is an integer},\\
\mu(d_0),&\text{otherwise}.
\end{cases}
\tag{12}
$$
Here $\varphi$ is Euler's totient. In the first case cancellation requires $d_0>1$ and $\varphi(d_0)=A-1$. Since $d_0\mid A$, this requires $d_0=A$ prime. But $q$ is exceptional. Hence $C_0\ne0$.

## 8. Controlling all the mixed frequencies

This is the last obstruction. A sum of several distinct frequencies can itself take rational values after multiplication by a power of an algebraic number. For example certain sums of two powers of the golden ratio are integers. We need to bound the total weight of the coincidences.

Fix a positive $\lambda$ involving at least two indices. Let $i,k$ be its first and last nonzero indices, so $k\ge i+l$. Put $n=j-i$. At an exact match
$$
R=q^j\lambda\in\mathbb Q,\qquad d' R=h d_0,\qquad
\tfrac12q^n\le R\le 2q^n .
\tag{13}
$$
We claim that there is a constant $C_q$ independent of large $l$ such that
$$
k-i\le C_q(1+\max(n,0)).
\tag{14}
$$

* If $q$ has a conjugate $z$ with $|z|<1$, apply that embedding to $R$. The result is still $R$. The final term has magnitude $|z|^{j-k}$ and all preceding terms together have magnitude at most $|z|^{j-k}|z|^l/(1-|z|^l)$. For large $l$, $\tfrac12|z|^{j-k}\le2q^n$, giving (14) by logarithms.
* Otherwise, some finite valuation on $\mathbb Q(q)$ has $\operatorname{ord}(q)>0$. Indeed if none did, $1/q$ would be an algebraic integer all of whose conjugates have modulus at most one, with one strictly less than one. Its nonzero integral norm rules this out. See the [valuation description of fractional ideals](https://math.mit.edu/classes/18.785/2019fa/LectureNotes3.pdf) or the [product formula](https://math.mit.edu/classes/18.782/2023sp/LectureNotes7.pdf). Normalize the valuation to be 1 on the rational prime below it. The last term of $R$ has uniquely least valuation, so $\operatorname{ord}(R)=(j-k)\operatorname{ord}(q)$. By (13) this is at least $-1$, because **$d'$ is squarefree**. Thus $k-j\le1/\operatorname{ord}(q)$ and (14) follows.

Since $k-i\ge l$, necessarily $n\ge l/C_q-1>0$ for large $l$. For fixed $i,n$ the number of eligible vectors is at most $3^{1+C_q(1+n)/l}$. For each such vector, $1/h=d_0/(d'R)\ll q^{-n}/d'$. Every Fourier coefficient of the positive weight polynomial has magnitude at most one. Also $\sum_{d'\in\mathcal D}1/d'<\infty$. The entire mixed contribution per first index is consequently bounded in absolute value by
$$
C\sum_{n\ge l/C_q-1}3^{1+C_q(1+n)/l}q^{-n}=o_{l\to\infty}(1).
$$
Choose $l$ fixed so large that this is less than $|C_0|/2$. Equations (11)–(14) give
$$
\left|\int E\,d\omega\right|\ge \tfrac12|C_0|\,|I|-o(1)\gg \log X.
$$
This contradicts (10). There are no exceptional labels. Reverting to the original system, no finite removals are now necessary. The same inclusion-exclusion and dominated convergence as in (9), without $q^j$, prove (3) and complete Theorem 2.

## 9. Limits of the argument

There are two genuinely different obstructions to extending this proof. The first measurement uses holomorphy and nonvanishing of the zeta quotient to read a logarithmic Euler series well outside absolute convergence. The second uses the degree bound to keep **each** product of leftover fractions of powers in a field of bounded degree over $\mathbb Q(q)$. If the root indices are unbounded there is no fixed $K$ giving (8) this property. Finally, even a complete classification by roots and deletions leaves an arithmetic problem about how closely the positive factors in (3) can compensate the negative ones. Solving that problem is necessary to get a uniqueness theorem at the conjectured scale.
## 10. Finite stress tests

The [exact check](../../certificates/prime-birth/prime_root_resonances.py) can be run from the repository root with Python 3.10 or later and assertions enabled.

~~~sh
python3 certificates/prime-birth/prime_root_resonances.py
~~~

It checks (12) for the 31,296 combinations of reduced $A/B>1$, $A\le40$, and deletion subsets of the first six primes, summing the geometric tail exactly. The 192 cancellations occur precisely at deleted primes. This is a coefficient test, including some lists that would not satisfy the counting assumptions. It also checks all 198,440 simple graphs on seven vertices with at most seven edges for the independent triple used in §4.

The golden ratio provides a less forgiving test of §8. Use $q=(1+\sqrt5)/2$, $d_0=1$, no other deletions, and eight indices $0,l,\ldots,7l$. Enumerate every sign vector with positive frequency and every exact match $h=q^j\lambda\in\mathbb N$. Arithmetic in $\mathbb Z[q]$ uses $q^2=q+1$. Once both coefficients of $q^j\lambda$ in the basis $1,q$ are strictly positive, further multiplication by $q$ keeps them so, excluding future integers.

| Spacing $l$ | Single matches | Matches with two indices | Matches with more indices | Sum of absolute mixed bounds per index in units of $1/(2\pi)$ |
|---:|---:|---:|---:|---:|
| 6 | 8 | 28 | 156 | 0.16002697 |
| 12 | 8 | 28 | 156 | 0.02672336 |
| 24 | 8 | 28 | 156 | 0.00136594 |
| 48 | 8 | 28 | 156 | 0.00000422 |

The mixed bounds add the magnitudes from both signs before cancellation. The number of coincidences here stays the same. Their total possible effect shrinks as the harmonics needed to produce them grow. The computation checks selected examples. The limiting argument is in §§6–8.
