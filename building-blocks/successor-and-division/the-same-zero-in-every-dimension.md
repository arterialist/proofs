# The same zero in every dimension

**17 December 2026 · Proposed derivation for review.** The starting question was whether moving forward by one and allowing exact division reveal a structure hidden by the number line. Here is a geometric formulation. It uses exact integer counts, a sparse observation rule, and a transform explaining why changing dimension changes the frequency of a fluctuation. We use [the established zero theorem](https://math.mit.edu/~drew/shortgrh/) for the forward bounds. The converse describes how much information the measurement carries. This is not an independent proof of RH. No priority or formal verification of this note is claimed.

## 1. A plain-language picture

Start with the dots of an infinite square grid. Select a repeating grid inside it, through the origin. Its basic cell might cover six of the old cells. We call that number its **index**. Many different choices of directions and spacing can give the same index. Index is one whole number summarizing a much larger object.

At index six we can put an intermediate grid between the new grid and the original one. At index seven that is impossible. In fact it is possible at *every composite index* and impossible at *every prime index*. This is a geometric version of the distinction between a single irreversible step and a move that can be broken down further.

Now exclude copies that come entirely from magnifying another grid by a whole number. Count what is left at each index. Three facts emerge.

* The count reaches its exact lower bound precisely at the primes, for indices above one.
* The departures from a smooth trend encode the frequencies of the zeta zeros. In dimension $d$, on a logarithmic scale, the frequency corresponding to a zero of height $\gamma$ is $\gamma/d$.
* Looking only at the square indices in two dimensions, cube indices in three, and so on is enough for a particular smoothed measurement. Its growth in the root of the index has the same square-root exponent in every dimension.

The last statement refers to the exact sums below. It does **not** assert recovery from a sparse list of unsmoothed counts. Each reading integrates over smaller indices. The [finite test](what-the-integer-grids-revealed.md) tells us which frequencies were actually visible.

## 2. What gets projected onto an integer

Fix $d\ge2$. Take every full-rank subgroup $L$ of $\mathbb Z^d$ of finite index $n$. Call it free of a common scale if $L$ is not contained in $q\mathbb Z^d$ for any integer $q>1$. Equivalently the greatest common divisor of all entries of any basis matrix is one. This avoids conflicting usages of the word primitive for sublattices. Count such subgroups as $A_d(n)$, with no quotient by spatial rotations. Let $B_d(n)$ count all subgroups of index $n$.

The quotient $\mathbb Z^d/L$ is an abelian group of order $n$. An intermediate subgroup corresponds to a subgroup of the quotient. If $n$ is prime, no proper nontrivial subgroup exists. For composite $n$, a subgroup of prime order exists by Cauchy's theorem and is proper. This proves the indivisibility statement above.

A triangular Hermite normal form with positive diagonal $a_1,\ldots,a_d$ has index $\prod a_i$ and exactly $\prod a_i^{d-i}$ choices for the entries above that diagonal. Indeed an entry in row $i$ above the diagonal is reduced modulo $a_i$. See [Sublattice Counting and Orbifolds, Section 4](https://arxiv.org/pdf/1002.2981#page=9) for the background. Hence
$$
 \sum_{n\ge1} B_d(n)n^{-s}=\prod_{j=0}^{d-1}\zeta(s-j)
 \qquad (\Re s>d).
$$
Every subgroup is uniquely a positive integer times one free of a common scale. Multiplying all coordinates by $q$ multiplies the index by $q^d$. Therefore
$$
 B_d(n)=\sum_{q^d\mid n} A_d(n/q^d),\qquad
 \boxed{\ \sum_{n\ge1} A_d(n)n^{-s}
  =\frac{\prod_{j=0}^{d-1}\zeta(s-j)}{\zeta(ds)}.\ }                    \tag{1}
$$
Here is the role of dimension. Exact common scaling creates the argument $ds$. Removing the scaled copies moves the corresponding zeta factor into the denominator. In the plane $A_2(n)=n\prod_{p\mid n}(1+1/p)$, the Dedekind psi function. This also equals $n$ times the [square-free spacing count](a-frequency-prediction-from-counting-grids.md), though those two restrictions need not select the same individual grids.

## 3. The exact lower bound

Count just the subgroups with cyclic quotient of order $n$. They are the kernels of surjective maps $\mathbb Z^d\to\mathbb Z/n$. There are $n^d\prod_{p\mid n}(1-p^{-d})$ such maps by counting the generating tuples modulo each prime power. Two surjections with the same kernel differ by an automorphism of the cyclic target. Dividing by its $\varphi(n)$ automorphisms gives the count
$$
 n^{d-1}\prod_{p\mid n}(1+p^{-1}+\cdots+p^{-(d-1)}).
$$
All are free of a common scale, as otherwise the quotient would itself surject onto $(\mathbb Z/q)^d$ for some $q>1$, which is not cyclic. For $n>1$ this gives
$$
 A_d(n)\ge 1+n+\cdots+n^{d-1},
 \qquad \text{with equality exactly at primes}.                       \tag{2}
$$
At a prime all quotients are cyclic. At a composite take any prime $p<n$ dividing $n$ and compare its factor alone with $1+1/n+\cdots+1/n^{d-1}$. Taking the least prime divisor, at most $\sqrt n$, shows an excess of at least $n^{d-1}(n^{-1/2}-n^{-1})$. This is a geometric characterization with a gap. Computing the exact count need not be easier than identifying primes directly.

## 4. Integer observations and a sparse criterion

Take $r=d^2$ and let $c_i$ be the integer coefficients of
$$
 Q_d(z)=\prod_{j=0}^d (1-2^j z)=\sum_{i=0}^{d+1} c_i z^i.
$$
For real $X>0$ put
$$
 S_d(X)=\sum_{i=0}^{d+1}c_i\sum_{2^i n\le X} A_d(n)(X-2^i n)^r,\qquad
 F_d(X)=X^{-r}S_d(X).
$$
$S_d(M)$ is an integer at integer $M$. The operation on the smoothed count in $F_d$ kills each power $X^j$ for $j=0,\ldots,d$, because $Q_d(2^{-j})=0$. For example in two dimensions the coefficients are $1,-7,14,-8$. These comparisons remove the smooth terms without supplying their real-valued constants.

Use the sparse sequence
$$
 U_d(m)=F_d(m^d)=\frac{S_d(m^d)}{m^{d^3}},\qquad m=1,2,\ldots.
$$
**Claim.** For any one fixed $d\ge2$, each of the following growth statements is equivalent to RH.

1. For every $\epsilon>0$, $|U_d(m)|=O_{d,\epsilon}(m^{1/2+\epsilon})$.
2. For every $\epsilon>0$, $U_d(m)\le C_{d,\epsilon}m^{1/2+\epsilon}$.
3. The same one-sided assertion holds for $-U_d(m)$.

For a version using only integer comparisons, statement 2 says that for every positive integer $k$, eventually
$$
 \max(S_d(m^d),0)^{2k}\le m^{(2d^3+1)k+1}.
$$
To pass from the big-O bound use $\epsilon<1/(2k)$ and absorb its constant. Conversely take $k$ large for each prescribed $\epsilon$.

This type of one-sided implication uses Landau's positivity principle. A recent [arithmetic criterion by Adriazola](https://arxiv.org/abs/2612.19682) studies a different observation, based on a shifted sum over prime powers in the work of Alpöge and Rubinstein. The sparse rule here comes from the order of smoothing and the scaling of the lattice index.

## 5. The continuous transform

Use the Mellin transform $\int_0^\infty f(X)X^{-s-1}\,dX$. The beta integral of $(1-u)^r$ on $[0,1]$ gives for $\Re s>d$
$$
 T_d(s)=\int_0^\infty F_d(X)X^{-s-1}\,dX
 =\underbrace{\frac{r!\,Q_d(2^{-s})}{s(s+1)\cdots(s+r)}}_{K_d(s)}
   \frac{\prod_{j=0}^{d-1}\zeta(s-j)}{\zeta(ds)}.                      \tag{3}
$$
All sums and integrals there are absolutely convergent. The apparent poles at the positive integers $1,\ldots,d$ are canceled by $Q_d$. A pole of the denominator zeta function becomes a zero of its reciprocal. Thus the only possible poles of $T_d$ in the open right half-plane are at $s=\rho/d$ for nontrivial zeta zeros $\rho$. There is no pole on the positive real axis, since zeta has no real zero there.

Under RH, shift the inversion line from $d+1$ to $\sigma=1/(2d)+\epsilon$ for arbitrarily small fixed $\epsilon>0$. For clarity we use the standard [zeta bounds recorded by Goldston and Suriajaya, Section 4](https://arxiv.org/pdf/2007.16099#page=10). In bounded vertical strips at large height, RH gives $\zeta(u+it)\ll_\eta (1+|t|)^{\max(1/2-u,0)+\eta}$ for every $\eta>0$, and $1/\zeta(u+it)\ll_\eta(1+|t|)^\eta$ with fixed positive margin to the right of $1/2$. The product of numerator zetas costs at most $O((1+|t|)^{d^2/2+d\eta})$ on this contour and the strip crossed. The denominator has the required margin. The rational factor gives $O((1+|t|)^{-r-1})$ and $r=d^2$. Choosing $\eta$ small gives absolute integrability and vanishing horizontal integrals. Mellin inversion applies by continuity and the integrable transform on the original line. Hence
$$
 F_d(X)=O_{d,\epsilon}(X^{1/(2d)+\epsilon}) .
$$
Substitute $X=m^d$ and rescale $\epsilon$ to prove statement 1.

For the converse, suppose there were a zero $\rho=\beta+i\gamma$ with $\beta>1/2$ and choose such a zero of smallest positive height. At $s=\rho/d$ the factor $K_d(s)$ is finite and nonzero since $0<\Re s<1$. The factors $\zeta(s-j)$ for $j\ge1$ have negative real argument and nonzero imaginary part, hence cannot vanish by the functional equation. If $\zeta(\rho/d)=0$ then reflection and conjugation would give a zero at $1-\bar\rho/d$ of real part greater than one half and smaller positive height. This contradicts the choice. Thus $T_d$ has a genuine pole there, with the multiplicity of $\rho$. Under RH the same reasoning by real parts shows that **every** nontrivial zero gives such a pole, with no simplicity assumption.

## 6. Why observations at the sparse indices suffice

Define the Dirichlet series
$$
 \mathcal U_d(w)=\sum_{m=1}^\infty U_d(m)m^{-w-1}.
$$
We show that
$$
 \mathcal U_d(w)=\frac1d T_d(w/d)+H_d(w),
 \qquad H_d\text{ holomorphic for }\Re w>0.                           \tag{4}
$$
The assertion first holds as an identity of absolutely convergent expressions for $\Re w>d^2$. The point is the continued regularity of the error term.

Indeed $\sum_{n\le X} A_d(n)\le\sum_{n\le X} B_d(n)\ll_d X^d$ by summing the first triangular diagonal entry first and using convergence of $\prod_{j=2}^d\zeta(j)$. Each term $(1-2^i n/X)_+^r$ and its first $r$ logarithmic derivatives are bounded by constants depending on $d$ on its support, with the last derivative interpreted almost everywhere. The derivatives through order $r-1$ are continuous, and the last of these is locally absolutely continuous. Consequently for $g_w(t)=F_d(t^d)t^{-w-1}$,
$$
 |g_w^{(j)}(t)|\ll_{\mathcal K,d}t^{d^2-\Re w-1-j},
 \qquad 0\le j\le r,\quad t\ge1,
$$
locally uniformly in $w$ on compact sets $\mathcal K$, almost everywhere for the final derivative. The integral of $g_w$ from one to infinity is $T_d(w/d)/d$ after changing variable. Euler–Maclaurin summation through order $r$ expresses the difference between its sum and integral as endpoint terms at one and an integral of the $r$-th derivative against a bounded periodic Bernoulli polynomial, initially for $\Re w>d^2$. Equivalently integrate by parts successively on unit intervals, starting with the periodic sawtooth. The endpoint terms are entire. The last integral is absolutely locally uniformly convergent for $\Re w>d^2-r=0$, proving (4). This explains the choice of $r$.

Statement 1 immediately makes $\mathcal U_d$ holomorphic on $\Re w>1/2$, contradicting the pole at $w=\rho$ if RH were false. For statement 2 take $1/2<a<\beta$ and $C>0$ with $C m^a-U_d(m)\ge0$ for all $m$. The Dirichlet series
$$
 C\zeta(1+w-a)-\mathcal U_d(w)
$$
therefore has nonnegative coefficients. Its continuation has a nonreal pole at $\rho$ and is regular at all real $w>a$. This is impossible. To recall Landau's argument, a Dirichlet series with nonnegative coefficients and a finite abscissa of convergence must be singular at that real abscissa. If regular there, expand at a real point just to the right, in powers of displacement to the left. The Taylor coefficients are sums of nonnegative terms involving powers of $\log m$. Convergence slightly past the abscissa would imply convergence of the Dirichlet series there by interchanging nonnegative sums. Here the pole forces the abscissa to be at least $\beta$ and the initial convergence gives a finite upper bound. The argument with the opposite sign proves the converse of statement 3.

## 7. What survives and how to read it

Equation (4) is stronger than just a bound. The following observation works under RH without assuming that zeros are simple. Fix a real angular frequency $\tau$ and let $w_0=1/2+i\tau$. For $\epsilon>0$ the sum
$$
 \sum_{m\ge1}\frac{U_d(m)}{m^{3/2+\epsilon}}e^{-i\tau\log m}
$$
converges absolutely and is $\mathcal U_d(w_0+\epsilon)$. If $\zeta(w_0)\ne0$ it stays bounded as $\epsilon\downarrow0$. If $w_0$ is a zero of order $h$, multiplying the sum by $\epsilon^h$ instead gives the nonzero limit
$$
 \frac{h!}{d\,\zeta^{(h)}(w_0)}
 K_d(w_0/d)\prod_{j=0}^{d-1}\zeta(w_0/d-j).                            \tag{5}
$$
Thus at the **root variable** $m$ the same set of angular frequencies and multiplicities occurs in every dimension. At the **index variable** $X$ the corresponding transform frequencies are divided by $d$. The constants, amplitudes and phases generally differ. This is a precise meaning of a shared spectrum, and it specifies the limiting measurement in which it is exact. A finite rectangular range or a short Fourier transform need not resolve every peak.

Under RH the exponent $1/2$ in the bound on $U_d$ cannot be reduced, even for a single sign. In fact
$$
 \limsup_{m\to\infty}\frac{U_d(m)}{\sqrt m}>0,\qquad
 \liminf_{m\to\infty}\frac{U_d(m)}{\sqrt m}<0 .
$$
To see this use any nontrivial zero $w_0$. If $U_d(m)\le c\sqrt m$ eventually, the triangle inequality on the nonnegative tail of $c\zeta(w+1/2)-\mathcal U_d(w)$ gives, at $w=w_0+\epsilon$, an absolute bound $c/\epsilon+O_c(1)$ because $\mathcal U_d$ is regular at the real point $1/2$. Finitely many initial terms contribute $O_c(1)$. Equation (5) rules out arbitrarily small $c>0$ and gives the other sign by negation. A zero of order greater than one would force both one-sided ratios to be unbounded.

## 8. Why this matters and what it does not imply

The finite geometry, the spectrum of a smoothed count and the possible sizes of a fluctuation are different ways to read the same scaling operation. They give no physical mechanism that makes elementary particles follow primes. Integer supercells and Hermite normal forms do have direct uses in [enumerating candidate crystal structures](https://arxiv.org/abs/0804.3544). The counts here apply before rotation identification and chemical labeling. They can check a raw enumeration or predict its size. A materials prediction needs symmetry, energetics and other information absent from this model.

The constant-order factorization (1) is elementary. The analytical reach comes from the zeta function in the denominator, the established RH theorem and the sampling argument. The [integer experiments](what-the-integer-grids-revealed.md) give separate finite evidence about what a short measurement can recover.
