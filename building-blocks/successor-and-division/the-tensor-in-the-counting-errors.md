# The tensor in the counting errors

**17 December 2026 · Research draft for review.** This note gives an inverse rule for a specified family of hypothetical arithmetics, extending the [square-root calculation](the-size-and-distribution-of-counting-errors.md). The algebra and correlation limits for this family do not need RH. The [theorem using RH](when-the-prime-waves-identify-the-primes.md) gives a separate condition forcing membership in the finite part of the family. No formal verification, external refereeing or priority claim is intended.

## 1. What to measure

Imagine two systems that give exactly the same zeta zeros, counted with every multiplicity. In the class below, a second observation can still tell **every** building block apart. Compare the small fluctuations in the count of **all products** at $x$ and $tx$, after removing the best-fitting straight line in each record. Vary $t$.

The best choices of $t$ have a reason. To test an ordinary prime $p$, use the factor $p$ and then $\sqrt p$. If the possibilities are to keep $p$, delete it or use its square root, the limiting correlations are

| Change | At $p$ | At $\sqrt p$ |
|---|---:|---:|
| Keep the prime | $1/p$ | $0$ |
| Remove it | $-(p-1)/(2p)$ | $0$ |
| Replace it by its square root | $1/p$ | $(1+1/p)/2$ |

For instance the three predictions at 7 are $(1/7,0),(-3/7,0),(1/7,4/7)$. A probe at 7 alone cannot distinguish the first and third cases. A probe at $\sqrt7$ supplies exactly the missing information.

There is a rule for combining probes too. If $t$ and $u$ involve disjoint sets of primes, the predicted correlation at $tu$ is the product of the two separate correlations. The full table of correlations is a tensor product of much smaller tables, one per prime. This is a statement about an observable in this model. It does not require a physical space whose dimensions are primes.

## 2. The class and the precise observation

From the ordinary primes make the following changes at different primes.

* Delete a finite set $D$ outright, possibly empty.
* At each of finitely or infinitely many distinct primes $r_j$ outside $D$, use $q_j=r_j^{1/k_j}$ in place of $r_j$ for an integer $k_j\ge2$. For an infinite list assume
$$
\log q_j-\sum_{i<j}(k_i-1)\log q_i\longrightarrow+\infty . \tag{1}
$$

The last assumption includes the infinite family in [the companion calculation](the-size-and-distribution-of-counting-errors.md#1-same-arithmetic-frequencies-new-fluctuations). Let $k(p)$ be the root index at a changed prime and 1 elsewhere, including deletions. Count all formal products as $N_Q$. Distinct exponent vectors give distinct numbers, as seen by raising a proposed equality to a common multiple of the finitely many relevant root indices. The zeta quotient on $\Re s>1$ equals
$$
\frac{Z_Q(s)}{\zeta(s)}
=\prod_{p\in D}(1-p^{-s})
\prod_j\sum_{b=0}^{k_j-1} q_j^{-bs}. \tag{2}
$$
Condition (1) implies at least geometric growth of the $q_j$ eventually. The product converges locally normally and is nonzero for $\Re s>0$. Every system therefore has the ordinary zeros and pole there.

For $x$ uniform on $[X,2X]$, denote by $R_{X,t}(x)$ the residual after orthogonal projection of $N_Q(tx)$ onto the span of $1,x$. Both coefficients are fitted separately for each $t>0$. Write
$$
K_X(t,t')=\frac{\langle R_{X,t} R_{X,t'}\rangle_X}
{\sqrt{\langle R_{X,t}^2\rangle_X\langle R_{X,t'}^2\rangle_X}}.
$$
Here $\langle\cdot\rangle_X$ denotes uniform averaging as above. We use the full interval to state the limiting law. Sampling is studied [separately](reading-the-generators-by-changing-scale.md).

## 3. The reconstruction theorem

Define $G$ to consist of the finite products $\prod_p p^{m_p/k(p)}$ with integer $m_p$ of either sign. These representations are unique. For $t\notin G$, put $K(t)=0$. For $t\in G$, write
$$
K(t)=\prod_p \kappa_p(m_p)
$$
using the following factors, all with $\kappa_p(0)=1$.

* At an outright deletion, $\kappa_p(m)=-(p-1)p^{-|m|}/2$ for $m\ne0$.
* At every other prime, divide $m=h k(p)+r$ with $0\le r<k(p)$, using the same convention for negative $m$. Put
$$
\kappa_p(m)=
\left(1-\frac{r}{k(p)}\right)p^{-|h|}
+\frac{r}{k(p)} p^{-|h+1|}. \tag{3}
$$
For $k(p)=1$ this is just $p^{-|m|}$.

**Theorem 1.** For every fixed $t,t'>0$ we have
$$
\lim_{X\to\infty}K_X(t,t')=K(t/t'). \tag{4}
$$
This determines the complete list of generators. A negative value at $p$ detects an outright deletion. Otherwise, for each $b\ge2$,
$$
K(p^{1/b})=
\begin{cases}
1-1/b+1/(bp),& b\mid k(p),\\
0,& b\nmid k(p).
\end{cases} \tag{5}
$$
Thus the nonzero probes together with 1 give the divisors of $k(p)$. If a finite upper bound on the indices is known, this is a finite list of tests per prime. Without such a bound, ruling out every larger index requires the full set of probes. The square-root row of the table in §1 assumes $k(p)\le2$. In general the square-root probe detects an **even** index.

As a direct consequence, [the exact classification](when-the-prime-waves-identify-the-primes.md) and (4) together recover an unknown system from the classification's count and wave hypotheses plus these correlations, even when the density is unspecified. At density one its hypotheses alone force the ordinary system. The infinite case here has different hypotheses and permits nonordinary examples of density one.

## 4. Proof

Set $d=\prod_{p\in D}p$, $\alpha=\varphi(d)/d$, and use the set
$$
\mathcal U=\left\{\prod_j q_j^{b_j}:0\le b_j<k_j,\ b_j=0\text{ eventually}\right\},
\qquad M(X)=\#\{u\in\mathcal U:u\le X\}.
$$
Every product of the system is uniquely $nu$ where $u\in\mathcal U$ and $(n,d)=1$. The residual digits $b_j$ are what remains of each exponent modulo $k_j$. Put $f(y)=\#\{1\le n\le y:(n,d)=1\}-\alpha y$ as a periodic function and $g=f-\bar f$, where $\bar f=0$ if $d>1$ and $-1/2$ if $d=1$. The count has density $a=\alpha\sum_{u\in\mathcal U}1/u$. For fixed $t>0$,
$$
N_Q(tx)=a t x +\bar f M(X)+\sum_{u\le X,\ u\in\mathcal U}g(tx/u)+O_t(1). \tag{6}
$$
When $\mathcal U$ is finite, the remainder is zero for large $X$. In the infinite case, (1) implies a fixed lower bound greater than one on the ratio of consecutive $u$, and only finitely many different ratios in any compact subinterval of $(0,\infty)$. Compare the last differing digit of two products. These facts prove the bounded tail in (6) exactly as in [§2 of the square-root calculation](the-size-and-distribution-of-counting-errors.md#2-decompose-the-clock-into-ordinary-periodic-functions).

The sum of the $g$ terms has inner product $O_t(\sum_{u\le X}u/X)$ against each of $1,x/X$ by a bounded primitive and integration by parts. This is $O_t(1)$ in the infinite case and tends to zero in the finite case. Since the Gram matrix of $1,x/X$ is fixed and nonsingular, fitting these two coefficients changes the centered fluctuation by $o(\sqrt{M(X)})$ in normalized $L^2$ in either case. Here normalized $L^2$ uses the probability measure $dx/X$ on $[X,2X]$. The remainder in (6) has the same negligibility.

The proof of [the two-scale average](the-size-and-distribution-of-counting-errors.md#4-compute-the-covariance-on-two-scales) uses only geometric separation, finitely many ratios on compact sets, and the periodic mean. It therefore applies to (6), with $g$ replacing $f$. For $d=1$ the nonzero Fourier coefficients are the same formula with the empty product. The mean square for one $g$ is $V=2^{|D|}\alpha/12$. Two dilates with frequency ratio $s$ have common-period mean product $V C(s)$ at rational $s$, and limiting mean product zero at irrational $s$, with
$$
C(a_1/b_1)=\frac1{a_1b_1}\prod_{p\mid(d,a_1 b_1)}(-(p-1)/2)
$$
in lowest terms. In particular, in the variance only the identical digit vectors give rational ratios, so the mean square after fitting is $V M(X)+o(M(X))$.

For the cross average at $t/t'$, a term with denominator $u$ in the first sum and $v$ in the second contributes only if $(t/t')v/u$ is rational. This is impossible outside $G$. Inside $G$, at each root prime write $m_p=h k(p)+r$ as in (3). If the digit for $u$ is $b$, the digit for $v$ must be $b-r$ modulo $k(p)$. In the rational ratio the exponent is $h$ for $b\ge r$ and $h+1$ otherwise. Every pattern on the finitely many affected coordinates occurs in proportion $1/\prod k(p)$ over those coordinates. This is exact for the full finite set, and valid up to $O(1)$ exceptions in the infinite count, by permuting the digits on the fixed coordinates and using geometric separation near the cutoff. The cutoff for $v$ also loses only $O(1)$ pairs in the infinite case.

The mean of $C((t/t')v/u)$ over these independent digits is the product of the factors in (3), with the stated deletion factors at $p\in D$. This proves (4). Formula (5) follows by checking membership of $p^{1/b}$ in $G$ and then using (3).

## 5. The tensor and its frequency representation

Choose a finite set of primes $S$ and a finite set $I_p$ of integer exponents for each $p\in S$. Measure at all magnifications $t_{\mathbf i}=\prod_{p\in S}p^{i_p/k(p)}$ with $\mathbf i\in\prod I_p$. The limiting correlation matrix is precisely the Kronecker product
$$
\mathcal K=\bigotimes_{p\in S}\big[\kappa_p(i-j)\big]_{i,j\in I_p}. \tag{7}
$$
For example, with changes at 3 and 7 only, two measurements in each coordinate give four joint measurements. Each entry comparing two of the four is the product of the corresponding two single-coordinate entries. Actual inputs can include many other primes. They drop out of this normalized comparison.

There is a concrete distribution of angles behind (7). Write $r=1/p$ and
$$
P_r(\theta)=\frac{1-r^2}{1-2r\cos\theta+r^2},\qquad
F_k(\theta)=\frac1k\left|\sum_{j=0}^{k-1}e^{ij\theta}\right|^2.
$$
With respect to $d\theta/(2\pi)$ on the circle take the density
$$
w_p(\theta)=
\begin{cases}
(1+r)(1-\cos\theta)/(1-2r\cos\theta+r^2),&p\in D,\\
P_r(k(p)\theta)F_{k(p)}(\theta),&p\notin D.
\end{cases} \tag{8}
$$
These are nonnegative. The geometric series for $P_r$ has Fourier coefficients $r^{|m|}$. The coefficients of $F_k$ are $\max(1-|m|/k,0)$. Multiplying gives (3), since only the two adjacent multiples of $k$ can contribute. The deletion formula follows by summing its geometric cosine series. In particular all densities have constant coefficient one. For independent angles with these laws, the expectation of $\exp(i\sum m_p\theta_p)$ equals $K(\prod p^{m_p/k(p)})$.

This is a representation of the **second moments**. The phases are auxiliary variables. The limit with infinitely many separated replacements is Gaussian in the setting of the companion result, while the individual angle variables need not be Gaussian. In a finite system even the count fluctuations may have a quite different distribution.

An [exact rational check](../../certificates/prime-birth/verify_scale_tensor.py) integrates each piece of the two sawtooth functions directly between successive jumps. It verifies 1,421 rational-period comparisons. Enumerating the possible residual digits in each coordinate and using these integrals independently verifies 1,715 three-coordinate cases, including off-grid probes and root indices through four. Run `python3 certificates/prime-birth/verify_scale_tensor.py`. The calculations do not test limiting convergence.

## 6. Calibration and loss of agreement

Correlations in (4) involve *ratios*. A fixed common positive scale error in all channels cancels in the limit. A mismatch between two channels can be more serious. Here is its effect for infinitely many replacements under (1).

**Theorem 2.** Fix $t>0$, let $t_X=t(1+\varepsilon_X)$ with $\varepsilon_X\to0$, and extend $M(y)=0$ for $0\le y<1$. Then
$$
K_X(t_X,1)=K(t)\left(1-\frac{M(X|\varepsilon_X|)}{M(X)}\right)+o(1). \tag{9}
$$
For the growth law of [the square-root family](the-size-and-distribution-of-counting-errors.md), a sufficient condition for recovering the full limit is $\log(2+X|\varepsilon_X|)=o(\log X)$. In the other direction, if $\varepsilon_X\ne0$ and $\log(1/|\varepsilon_X|)=o(\log X)$ then the signal tends to zero. At intermediate precision one must keep the actual counting function $M$. Replacing its order estimate by an asymptotic with a fixed constant is not justified here.

**Proof.** The estimates in §4 are uniform for $t_X$ in a compact neighborhood of $t$. By the bounded-variation estimate in [the covariance calculation](the-size-and-distribution-of-counting-errors.md#4-compute-the-covariance-on-two-scales), first replace $g$ by a fixed zero-mean trigonometric polynomial, incurring arbitrarily small normalized mean square error. Restrict the pair ratios $v/u$ to $[1/R,R]$. The omitted normalized covariance is $O(1/R)$ with the constant controlled by the variation bounds. There are now finitely many ratios and harmonics.

For any pair of nonzero harmonics $h,k$, a contributing phase is proportional to $(h t_X/u-k/v)x$. If $ht/u\ne k/v$, the frequency difference is bounded below by a positive constant times $1/u$ eventually, by finiteness of the ratios. Integration gives $O(u/X)$ per such term, hence $O_R(1)$ in total before normalization. If $ht/u=k/v$, the average is that of $\exp(2\pi i h t\varepsilon_X x/(du))$. Put $Y=X|\varepsilon_X|$. When $u\le Y$ its magnitude is $O(Y^{-1}u)$. When $u>Y$ it equals $1+O(Y/u)$. The errors sum to $O(1)$ for each fixed ratio and harmonic pair by geometric separation, also with the evident interpretation for $Y=0$. We are left with the exact resonant sum for $Y<u\le X$.

On this interval the same membership-pattern count as in §4 holds, with the difference $M(X)-M(Y)$ and bounded endpoint errors. For each fixed polynomial all exact resonant ratios can be included by increasing $R$. The variances have their previous limits since each variance uses two identical magnifications. Passing back to $g$ proves (9). In the square-root case use $M(X)\asymp(1+\log X)^\beta$ for $X\ge1$ and the uniform bound $O((1+h)^\beta)$ on the number of log scales in any interval of length $h$ from (4) of the companion proof. This proves both stated regimes.

**One measurement per stable channel.** Suppose a command $y$ in channel $j$ returns $N_Q(g_j y)$ with unknown fixed $g_j>0$. Take one reading at $X$ in each channel, including channel 0. In channel $j$ replace the intended command $t_j x$ by
$$
t_j x\,\frac{N_Q(g_0 X)}{N_Q(g_j X)} . \tag{10}
$$
In the infinite square-root family $N_Q(y)=ay+O((1+\log y)^\beta)$, so the effective magnification relative to channel 0 is $t_j(1+O((\log X)^\beta/X))$. By (9) the limiting correlation is unchanged. A constant scaling of the base interval by $g_0$ causes no difficulty. For a finite family with bounded count error one can use a pilot cutoff $X'$ with $X'/X\to\infty$. The absolute displacement of the subsequent arguments is then $o(1)$, and the finitely many periodic terms change by $o(1)$ in mean square by continuity of translation in period mean square, or directly by bounding the measure near jumps. A pilot at exactly $X$ in the finite case has no such general guarantee.

The [finite tests](reading-the-generators-by-changing-scale.md) include coarse commands and fresh errors at every reading. This formula assumes that a channel retains the same scaling after its pilot reading and that commands can be set precisely. It does not cancel arbitrary fluctuations in the readout locations.
