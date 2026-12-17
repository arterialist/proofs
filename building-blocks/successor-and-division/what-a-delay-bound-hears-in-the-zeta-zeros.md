# What a delay bound hears in the zeta zeros

**17 December 2026 · Proposed criteria and an exact formula for review.** The first theorem is an equivalence with the [externally established Riemann hypothesis](https://math.mit.edu/~drew/shortgrh/). The second asks what happens at a finer scale where the multiplicity of each zero matters. We do not assume simplicity or independence of the zeros. No new proof of RH, proof of simplicity or priority claim is made.

## The question in ordinary language

One common random delay can suppress periodic bias on every short integer clock. Its smallest possible span is [a problem about nonnegative weights](the-shortest-fair-random-delay.md). The [lower-bound argument](why-positive-probabilities-cost-extra-time.md#3-a-finite-inequality-for-every-nonnegative-multiple) gives a family of tests. Each test can certify that the delay must be longer when negative weights are forbidden.

Vary the scale at which we apply the test. How fast does its power to certify an extra cost fade? Here are three different levels of answer.

* The exponent is exactly another expression of RH. One only has to check **increases** in one real quantity.
* To remove even a tiny power of slack in the estimate would require every nontrivial zeta zero to be simple. That question reaches beyond RH.
* There is an exact formula for the largest normalized increases seen arbitrarily far out. Its input is a family of finite matrices. Each entry asks whether the difference of two chosen frequencies coincides with a zero frequency. One useful matrix is a two-dimensional array built from the first two zeros. We checked its needed properties without presuming that all zero frequencies are independent.

These claims concern the family of lower bounds. They do not determine the shortest delay itself. In particular the scale variable below is **not** the largest allowed clock. No instrument data are needed for these theorems.

## 1. From finite clocks to a one-sided test

Let $P_D(z)=\prod_{k=2}^D\Phi_k(z)$, $m_D=\deg P_D$ and let $S(D)$ be the least degree of a nonzero polynomial with nonnegative coefficients divisible by $P_D$. Write $M(x)=\sum_{n\le x}\mu(n)$. Recall
$$
 F(a)=\lim_{D\to\infty}D^{-1}\log P_D(e^{-a/D})
     =\int_0^1 M(1/x)\log(1-e^{-ax})\,dx .
$$
For a fixed $\lambda>1$ define
$$
 h(a)=F(\lambda a)-F(a),\qquad
 B_\lambda(a)=\frac{2}{(\lambda-1)a}\max(0,h(a)).
$$
For every $a>0$ the reflection inequality gives
$$
 B_\lambda(a)\le\liminf_{D\to\infty}\frac{S(D)-m_D}{D^2}.
$$
We take the $D$ limit at fixed $a$ first. The question here is then how $B_\lambda(a)$ behaves for large $a$.

**Theorem 1.** For each fixed $\lambda>1$,
$$
 \boxed{\quad \mathrm{RH}\quad\Longleftrightarrow\quad
      B_\lambda(a)=O_\epsilon(a^{-3/2+\epsilon})
             \quad\text{for every }\epsilon>0.\quad} \tag{1}
$$
The exponent $-3/2$ cannot be improved to $-3/2-\delta$ for any $\delta>0$.

**Proof.** RH implies the classical bound $M(x)=O_\epsilon(x^{1/2+\epsilon})$. For $0<\epsilon<1/2$ insert this in the integral and rescale by $y=ax$. Since $\int_0^\infty y^{-1/2-\epsilon}|\log(1-e^{-y})|\,dy$ converges, $F(a)=O_\epsilon(a^{-1/2+\epsilon})$. This proves the forward bound.

From [the subtracted Mellin transform](why-positive-probabilities-cost-extra-time.md#4-why-a-rise-must-occur), for $-1<\Re s<0$ we have
$$
 \int_0^\infty a^{s-1}h(a)\,da
 =D_\lambda(s):=(\lambda^{-s}-1)K(s),\qquad
 K(s)=-\frac{\Gamma(s)\zeta(s+1)}{(1-s)\zeta(1-s)} . \tag{2}
$$
Here $h(a)=O(a)$ near zero. Thus the same integral restricted to $a\ge1$ continues to $\Re s>-1$ with the same poles. The expression is regular on $(-1,1)$, including 0. It has a pole of precisely the multiplicity of $\rho$ at $1-\rho$ for each nontrivial zero. The new factor cannot vanish for $\Re s>0$.

Suppose $h(a)\le C a^{-q}$ for large $a$ with $0<q<1$. If there were a zero with $\Re(1-\rho)<q$, the Mellin integral of the nonnegative difference $C a^{-q}-h(a)$ on a sufficiently late ray would have a nonreal pole to the left of $q$, yet would continue analytically along the whole real segment $(-1,q)$. This contradicts the positive-integral boundary argument in the companion proof. The bound in (1) permits every $q<1/2$ near $1/2$. Thus there can be no zero with real part exceeding $1/2$, and symmetry proves RH. Taking $q>1/2$ contradicts even one known zero on the line. This proves sharpness.

## 2. The exact endpoint

Use RH now. Set $t=\log a$ and $f(t)=e^{t/2}h(e^t)$. We study how large $f(t)$ can get as $t$ tends to infinity. If all nontrivial zeros are simple, define the coefficients on the entire real axis by
$$
 b(\gamma)=
 \begin{cases}
 \displaystyle
 (1-\lambda^{\rho-1})
 \frac{\Gamma(1-\rho)\zeta(2-\rho)}{\rho\zeta'(\rho)}
       &\rho=1/2+i\gamma\text{ a nontrivial zero},\\
 0     &\text{otherwise}.
 \end{cases} \tag{3}
$$
In particular $b(0)=0$ and $b(-\gamma)=\overline{b(\gamma)}$. For each nonempty finite set of distinct real numbers $E$ form a Hermitian matrix
$$
 H_E=(b(u-v))_{u,v\in E}.
$$

**Theorem 2.** In the extended real numbers,
$$
 \boxed{\quad \limsup_{t\to\infty} f(t)=
 \begin{cases}
 +\infty&\text{if any nontrivial zero is repeated},\\
 \displaystyle\sup_{E\text{ finite}}\lambda_{\max}(H_E)
        &\text{if all are simple}.
 \end{cases}\quad} \tag{4}
$$
For $\limsup(-f)$ replace $H_E$ by $-H_E$, with the same repeated-zero conclusion. The right-hand side is strictly positive and may be infinite even in the simple case. In particular
$$
 \limsup_{a\to\infty}a^{3/2}B_\lambda(a)
    =\frac{2}{\lambda-1}\limsup_{t\to\infty}f(t).
$$
No absolute convergence of a zero series, bound for reciprocal derivatives or rational independence is assumed. The smooth gamma factor helps with shifting contours. It alone would not justify assuming a sum of absolute residues converges.

Classical antecedents include the use of zeta-zero frequencies in oscillation bounds for the Mertens function. See [linear relations of zeros and the Ingham method](https://www.ams.org/mcom/2015-84-294/S0025-5718-2014-02916-5/S0025-5718-2014-02916-5.pdf) and [explicit formulas for sums of Möbius functions](https://jtnb.centre-mersenne.org/item/10.5802/jtnb.1162.pdf). Here the aim is an exact one-sided extremum for this particular smoothed clock statistic. Both directions of (4) matter.

### Lower bound and multiplicity

Assume first $\limsup f<C<\infty$. On a late ray $C-f$ is nonnegative. For $\epsilon>0$ small and $\xi\in\mathbb R$ consider
$$
 I_\epsilon(\xi)=\int_0^\infty e^{-\epsilon t-i\xi t}f(t)\,dt.
$$
Convergence follows from RH and §1. By (2) the value is $D_\lambda(1/2-\epsilon-i\xi)$ less a term analytic near the point of interest from $0<a<1$. Indeed the integral over $a\ge1$ continues by absolute convergence all the way to $\Re s<1/2$. At $\xi=0$ the value stays bounded. Consequently $|I_\epsilon(\xi)|=O(1/\epsilon)$ uniformly in $\xi$, by integrating $|f|\le 2|C|-f$ on the late ray and treating the bounded initial interval separately. A multiple zero would give a pole of order at least two. This rules it out under the assumed upper bound.

For simple zeros,
$$
 \lim_{\epsilon\downarrow0}\epsilon I_\epsilon(\xi)=b(\xi).
$$
The sign comes from approaching $1-\rho$ from the left. Integrate the nonnegative product of $C-f$ on the late ray with $|\sum_{u\in E}z_u e^{iut}|^2$ against $\epsilon e^{-\epsilon t}dt$. Restoring the initial finite interval costs $o(1)$. The limit is
$$
 C\sum_{u\in E}|z_u|^2-\sum_{u,v\in E}\bar z_u b(u-v) z_v\ge0 .
$$
This proves the lower bound by decreasing $C$. Using two frequencies with a nonzero coefficient already gives a strictly positive lower bound. Applying this argument to $-f$ gives the other sign.

### Converse, step one. A distributional formula

Suppose now that the zeros are simple and the matrix supremum $C$ is finite. Every two-point matrix gives $|b(\xi)|\le C$. This gives the needed bound on residues **as a consequence** of the proposed upper bound. In distributions on the real $t$ axis,
$$
 f(t)=\sum_\gamma b(\gamma)e^{i\gamma t}+e(t),
 \qquad e(t)=O_\lambda(e^{-t/2})\quad(t\to+\infty). \tag{5}
$$
The series is tested against smooth functions of compact support. The bound on the coefficients and the $O(T\log(2+T))$ zero count make these tested sums absolutely convergent.

To justify (5), invert (2) on $\Re s=-1/2$, then move to $\Re s=3/2$ along the heights described below. The factor $\lambda^{-s}-1$ removes the pole at zero. Subtracting the residues at $1-\rho$ gives exactly the coefficients in (3). The pole at 1 gives $2\zeta(2)(\lambda^{-1}-1)e^{-t/2}$ after multiplication by $e^{t/2}$. The new line contributes $O_\lambda(e^{-t})$ by the absolutely convergent integral using the functional equation as in [the finite estimate](why-positive-probabilities-cost-extra-time.md#5-a-finite-quantitative-estimate-without-rh). The latter two terms are continuous and form $e(t)$. On each compact $t$ interval the omitted horizontal integrals tend uniformly to zero. This proves (5), with no unsmoothed series convergence hypothesis.

Here are details for admissible heights. For large $T$, on a disk of radius 4 about $2+iT$, $|\zeta|$ is bounded by a fixed power of $T$. This follows on real parts at least $1/4$ from the fractional-part integral formula and on the remaining part by the functional equation and Stirling's formula. At the center $|\zeta|\ge1/\zeta(2)$. Jensen's formula gives $O(\log T)$ zeros within radius $7/2$. Choose a radius in $(13/4,7/2)$ with no boundary zero. In that disk divide out each zero by its Blaschke factor, of modulus one on the boundary. The remaining zero-free function has at most the same polynomial upper bound and at least the same center lower bound. Harnack's inequality applied to the log of the upper bound divided by its modulus gives a polynomial lower bound within radius $11/4$.

Choose $T'\in[T,T+1]$ avoiding all the indicated zero heights by at least $(\log T)^{-2}$, possible because their excluded lengths sum to $O(1/\log T)$. Each removed Blaschke factor then has modulus at least $(7\log^2 T)^{-1}$ on the segment from $-1/2+iT'$ to $3/2+iT'$, which is inside the smaller disk. Together this yields
$$
 |1/\zeta|\le\exp(O(\log T\log\log T))
$$
on that segment and its conjugate. This is dominated by the exponential decay of gamma in (2). The local Jensen count also gives the total zero count used above by summing unit intervals.

### Converse, step two. A bound from finite matrices

List the positive ordinates as $\gamma_1,\gamma_2,\ldots$. For each $N$ there is a finite nonempty set $E_N$ of real numbers such that
$$
 w_N(\gamma)=\frac{\#\{(u,v)\in E_N^2:u-v=\gamma\}}{|E_N|}
 \quad\text{satisfies}\quad w_N(\gamma_j)\ge1-1/N\quad (1\le j\le N).
$$
Indeed choose a basis of the rational vector space spanned by the first $N$ ordinates and divide the basis vectors by a common denominator so that every one of those ordinates is an integer combination of them. Take a sufficiently large integer box in these coordinates. Because the coordinates are rationally independent there is no duplication of points. Each of the finitely many translations loses only a small boundary fraction. This construction works regardless of relations among the original ordinates.

Using the vector of entries $e^{-iut}/\sqrt{|E_N|}$ in the matrix inequality gives, pointwise,
$$
 \sum_{\gamma} w_N(\gamma)b(\gamma)e^{i\gamma t}\le C .
$$
Only finitely many terms occur for each $N$. The weights are in $[0,1]$ and tend to 1 on each ordinate, including negatives by symmetry. Against any smooth test function of compact support, dominated convergence applies by the bounded coefficients and rapid Fourier decay. Hence the series in (5) is bounded above by $C$ in the sense of distributions. Since it represents the continuous function $f-e$, the bound holds at every point. Indeed a violation on a small interval would be detected by a nonnegative smooth test supported there. Taking $t$ to infinity proves the upper bound in (4). The same proof with signs reversed handles the other endpoint.

## 3. A concrete tensor calculation

A matrix in (4) can be large and still have a simple structure. Use $\lambda=2$ and the first two positive ordinates $\gamma_1,\gamma_2$. Take
$$
 E=\{i\gamma_1+j\gamma_2:0\le i<2048,\quad 0\le j<7\}.
$$
The [interval program](../../certificates/prime-birth/clock_spectrum.py) verifies that the points are distinct and that the only nonzero ordinate differences come from horizontal or vertical nearest neighbors. It evaluates $\zeta(1/2+i(m\gamma_1+n\gamma_2))$ directly with interval ordinates for all other differences in the rectangle, up to sign. The number of checks is
$$
 ((4095\cdot13)-1)/2-2=26{,}615 .
$$
The smallest certified lower bound on the modulus is above $9.6\cdot10^{-6}$. It also tests simplicity and the coefficients at the first two zeros. If any other zero is repeated the conclusion below already follows from the infinite case in (4).

The resulting 14,336-dimensional matrix is a **sum of tensor products**. After multiplying basis vectors by complex phases to make the edge weights real and positive it is
$$
 |b(\gamma_1)|\,A_{2048}\otimes I_7
 + |b(\gamma_2)|\,I_{2048}\otimes A_7,
$$
where $A_n$ is the adjacency matrix of a path with $n$ vertices. The vectors with entries $\sin(\pi k j/(n+1))$, $1\le j\le n$, have eigenvalues $2\cos(\pi k/(n+1))$, $1\le k\le n$. Product eigenvectors diagonalize the two terms at once. Thus the largest eigenvalue is the sum of the two largest weighted eigenvalues. We never need to store this matrix.

With $|b(\gamma_1)|=4.6500015675\ldots\cdot10^{-11}$ and $|b(\gamma_2)|=4.5962239174\ldots\cdot10^{-16}$, the rigorous consequence is
$$
\begin{aligned}
 \limsup_{a\to\infty}a^{3/2}B_2(a)
 &\ge4\left(|b(\gamma_1)|\cos(\pi/2049)+|b(\gamma_2)|\cos(\pi/8)\right)\\
 &>1.860014\cdot10^{-10}.
\end{aligned}
$$
The factor four includes the two in the definition of $B_2$. This number measures the **rescaled** obstruction. It cannot be substituted for the lower bound on $(S(D)-m_D)/D^2$ in the companion note.

This is a precise way in which tensors enter. They let us combine two independent directions of a finite grid once its edges have been checked. No assertion of statistical independence or of extra spatial dimensions is involved.

~~~sh
python3 certificates/prime-birth/clock_spectrum.py
~~~

The program uses python-flint 0.9.0 with assertions enabled.

## 4. What would a stronger independence assumption buy?

If the positive ordinates are rationally independent and simple, the supremum in (4) equals $2\sum_{\gamma>0}|b(\gamma)|$, including the possibility $+\infty$. For the upper bound use the sum of absolute values in each matrix row. For the lower bound use boxes of side length $k$ on the first $N$ frequencies. Independence makes their only nonzero ordinate edges the coordinate steps. The same tensor calculation gives $2\cos(\pi/(k+1))\sum_{j\le N}|b(\gamma_j)|$. Let $k$ and then $N$ grow. Negative extremes have the same magnitude in this case.

The independence assumption is **unneeded** in (1)–(5) and the finite two-frequency calculation. A finite endpoint in (4) would imply simplicity without needing independence. Simplicity alone has not been shown here to imply finiteness. Zeros extremely close together could make reciprocal derivatives large. For a complementary approach to simplicity through a different finite count, see [the earlier criterion](finite-count-and-zero-multiplicity.md).
