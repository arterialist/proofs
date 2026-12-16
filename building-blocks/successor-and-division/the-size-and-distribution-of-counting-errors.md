# Typical fluctuations and the largest counting mistakes

**17 December 2026 · Research draft for review.** The starting example is due to [Volodymyr Pavlenkov](https://arxiv.org/abs/2611.37453). This note studies its exact scale of oscillation and the distribution of its counting errors, including simultaneous measurements at several magnifications. The result is about a specific family of generalized integers. No claim of priority, independent refereeing or formal verification is intended.

## 1. Same arithmetic frequencies, new fluctuations

Take away a nonempty finite set $D$ of ordinary primes. Also replace the distinct ordinary primes $r_1,r_2,\ldots$ outside $D$ by their square roots $q_i=\sqrt{r_i}$, where
$$
r_{i+1}\asymp r_i^\lambda,\quad \lambda>2,\quad
\beta=\frac{\log2}{\log\lambda}. \tag{1}
$$
Assume the $r_i$ increase to infinity. Keep all other primes. As usual count every finite exponent vector, including the empty one. Squaring shows that different vectors give different products. The new zeta function divided by the old one is
$$
\prod_{p\in D}(1-p^{-s})\prod_i(1+q_i^{-s}).
$$
By (1) it is holomorphic and nonzero in the open right half-plane, so all the zeros and poles there are the same, including multiplicity.

Put $d=\prod_{p\in D}p$, $\alpha=\varphi(d)/d$ and $a=\alpha\prod_i(1+1/q_i)$. Write $E(x)=N_Q(x)-ax$. One can arrange $a=1$. In particular [Pavlenkov, Theorem 1.1 and §4](https://arxiv.org/pdf/2611.37453) takes $D=\{2,3,5\}$ and $\lambda=201/100$. His Proposition 4.3 permits any prescribed positive log-density increment and any finite lower cutoff for the primes used in the tail. We use his result for existence at density one. Our arguments about a given sequence satisfying (1) need no other part of that construction.

For a finite subset $S$ of positive indices let $u_S=\prod_{i\in S}q_i$, including $u_\varnothing=1$. Define
$$
\mathcal U=\{u_S\},\qquad M(X)=\#\{u\in\mathcal U:u\le X\},\qquad
V=\frac{2^{|D|}\alpha}{12}.
$$

**Theorem 1.** For this family the following hold.

1. $M(X)\asymp(1+\log X)^\beta$. Both $\sup_{1\le x\le X}E(x)$ and $\sup_{1\le x\le X}(-E(x))$ are of order $M(X)$ for all sufficiently large $X$.
2. At $x$ chosen uniformly from $[X,2X]$, the variable $E(x)/\sqrt{V M(X)}$ tends in distribution to a standard real Gaussian. Its mean tends to zero and its second moment to one.
3. At any finite list of fixed positive magnifications $t_1,\ldots,t_m$, the normalized errors $E(t_j x)/\sqrt{V M(X)}$ tend jointly to a centered Gaussian vector. Its covariance between coordinates $i,j$ is $K(t_i/t_j)$ given below, and the empirical second moments converge to that covariance.

In particular, the pointwise upper order in Pavlenkov's example is achieved in **both signs**, and the usual fluctuation at a uniformly chosen cutoff is of the order of the square root of that size. Only the random choice of observation point is used. No randomness of the primes or their replacements is assumed.

**The covariance.** For a positive rational in lowest terms put
$$
C(a_1/b_1)=\frac1{a_1 b_1}
 \prod_{\substack{p\mid d\\p\mid a_1 b_1}}\left(-\frac{p-1}{2}\right).
$$
The reuse of letters $a_1,b_1$ for rational numerator and denominator is independent of the density $a$. For $t>0$ let
$$
K(t)=
\begin{cases}
2^{-|F|}\displaystyle\sum_{J\subseteq F}
 C\left(c\prod_{j\in J} r_j\right),
& t=c\,u_F,\quad c\in\mathbb Q_{>0},\\
0,&\text{if there is no such representation}.
\end{cases} \tag{2}
$$
The representation, when it exists, is unique by squaring and comparing prime exponents modulo two. In particular $K(1)=1$. At an ordinary prime $p$ the two numbers $K(p),K(\sqrt p)$ distinguish the three possibilities for that prime. See [the recovery rule and experiment](reading-the-generators-by-changing-scale.md).

## 2. Decompose the clock into ordinary periodic functions

Each generalized integer has a unique description $nu_S$ with $(n,d)=1$. This follows by separating the parity and integer half of every exponent at a replacement. Put
$$
f(y)=\#\{1\le n\le y:(n,d)=1\}-\alpha y \quad(y\ge0)
$$
and extend periodically with period $d$. This bounded function has mean zero since $d>1$, by inclusion-exclusion and the mean $-1/2$ of $\lfloor y\rfloor-y$. Thus
$$
E(x)=\sum_{u\in\mathcal U} f(x/u). \tag{3}
$$
This identity includes the part beyond $x$, where $f(x/u)=-\alpha x/u$. Absolute convergence follows from $\sum_{u\in\mathcal U}1/u=\prod_i(1+1/q_i)<\infty$.

Write $\ell_i=\log q_i$ and $P_j=\prod_{i\le j}q_i$. From (1) we have $\ell_{i+1}=\lambda\ell_i+O(1)$. Solving the recurrence gives $\ell_i=c_0\lambda^i+O(1)$ for some $c_0>0$, since a zero leading constant would bound $\ell_i$. Consequently
$$
\ell_j-\sum_{i<j}\ell_i\asymp\lambda^j \quad\text{for large }j. \tag{4}
$$
Two distinct subset products whose last differing index is $j$ have log distance at least this difference when positive. We will use four consequences.

* Distinct consecutive $u$ have ratios bounded below by a constant greater than one, using distinctness for the finitely many small indices.
* In any interval of length $h$ on the log axis there are $O((1+h)^\beta)$ such points. All indices larger than $\log_\lambda(1+h)+O(1)$ are common to all the subsets there. In particular the $O(1)$ may depend on the fixed sequence.
* $M(X)\asymp(1+\log X)^\beta$ for $X\ge1$. For the lower bound take every subset of the initial indices through $j$ with $P_j\le X<P_{j+1}$. Then $\log P_{j+1}\asymp\lambda^{j+1}$ for large $j$.
* Only finitely many different ratios of members of $\mathcal U$ lie in any fixed compact subinterval of $(0,\infty)$. Also, for any fixed finite set $F$ of indices, each pattern of membership on $F$ occurs $2^{-|F|}M(X)+O_F(1)$ times among the $u_S\le X$. Toggling a fixed selection from $F$ is a bijection on all subsets and changes the log cutoff by at most a constant.

For fixed $t>0$ and $X\le x\le2X$ we may therefore use
$$
E(tx)=\sum_{u\le X,\ u\in\mathcal U} f(tx/u)+O_t(1). \tag{5}
$$
Indeed the scales between $X$ and $\max(1,2t)X$ have bounded number. Those beyond have a geometric tail after multiplication by $X$. The upper bound in Theorem 1(1) follows.

## 3. Large errors of both signs

For $m\ge1$ put $F_m(y)=\sum_{S\subseteq[1,m]}f(y/u_S)$, with integer indices understood. There are constants $A,\eta,c>0$ independent of $m$ such that **every** interval of length $A P_m$ contains an interval of length $\eta$ with $F_m\ge c$ and one of length $\eta$ with $F_m\le-c$.

Indeed the integral of $F_m$ over any interval is $O(\sum_{S\subseteq[1,m]}u_S)=O(P_m)$ since each summand has a bounded primitive before rescaling. Between jumps the slope is $-\alpha\sum_{S\subseteq[1,m]}1/u_S$, bounded in magnitude by $a$, and all jumps are upwards. The empty subset supplies a jump of at least one at every $1+kd$. Near such a jump either the value just after is at least $1/2$ or the left limit is at most $-1/2$. There is thus a fixed short interval adjacent to the jump on which $|F_m|\ge1/4$, by the one-sided slope bound. Choose its length less than $d/4$ so the intervals are disjoint. Hence the average of $|F_m|$ is bounded below on every long interval by a fixed constant. On a sufficiently long multiple of $P_m$, the bound on the signed integral forces both positive and negative parts to have averages bounded below. Apply this argument away from the interval endpoints, then use the slope bound again to obtain the two intervals claimed, decreasing $c,\eta$ if needed.

Choose $m$ fixed and large. For $j>m$, consider the $2^{j-m}$ tail products $v$ formed from indices $m+1$ through $j$. Distinct consecutive values in increasing order have ratio at least
$$
P_m\inf_{i>m}(q_i/P_{i-1})\ge (A/\eta)P_m
$$
by (4), increasing $m$ as needed. Beginning with the largest $v$, in an interval of length $A P_j$ there is a subinterval of length $\eta v$ where $F_m(x/v)$ has the desired sign and magnitude at least $c$. This is long enough to repeat the selection with the next smaller $v$. Continue to the end. The entire sum $F_j(x)$ is then at least $c2^{j-m}$ in the chosen sign at some point. This works separately for each sign.

Take the starting interval $[A P_j,2A P_j]$. Eventually it ends below $q_{j+1}$. By (3) the omitted terms have total magnitude $O(P_j\sum_{i>j}1/q_i)=o(1)$. Taking the greatest $j$ with $2A P_j\le X$ gives both lower bounds in Theorem 1(1), since $2^j\asymp M(X)$.

## 4. Compute the covariance on two scales

For a positive rational $s=a_1/b_1$ in lowest terms the mean of $f(y)f(sy)$ over a common period is $V C(s)$. For an irrational $s$ its long-interval mean is zero. Here are details. For $h\ne0$ the period-$d$ Fourier coefficient from the jumps is
$$
\widehat f(h)=\frac{c_d(h)}{2\pi i h},\qquad
c_d(h)=\mu(d)\prod_{\substack{p\mid d\\p\mid h}}(1-p).
$$
The formula follows by inclusion-exclusion on the residue classes. For a rational ratio the mean product is
$$
\frac1{2\pi^2 a_1 b_1}\sum_{j\ge1}
   \frac{c_d(a_1 j)c_d(b_1 j)}{j^2}.
$$
Relative to $\sum j^{-2}=\pi^2/6$, divisibility by each $p\mid d$ has weight $1/p^2$ independently. When $p\nmid a_1 b_1$ the factor is $1-1/p^2+(p-1)^2/p^2=2(1-1/p)$. When $p\mid a_1 b_1$ it is $(1-1/p^2)(1-p)+(p-1)^2/p^2=-(p-1)(1-1/p)$. This proves the asserted formula, including the variance $V$ at $s=1$. For irrational $s$, no pair of nonzero harmonics can cancel. The conclusion follows by trigonometric approximation in period mean square, as also justified below.

Let $\langle\cdot\rangle_X$ denote uniform averaging over $[X,2X]$. We record an estimate used for both the covariance and the limiting law. If $g$ is a zero-mean function of period $d$ with bounded variation, for $u\le v\le X$ and fixed positive $t,t'$,
$$
\left|\left\langle g(tx/u)g(t'x/v)\right\rangle_X\right|
\ll_{d,t,t'} \|g\|_{L^1[0,d]}
(\|g\|_\infty+\operatorname{Var}_{[0,d]}g)(u/v+u/X). \tag{6}
$$
Indeed the first factor has a primitive bounded by $(u/t)\|g\|_1$, and the second has variation at most $O_{d,t'}((1+X/v)\operatorname{Var}g)$ on this interval, counting the period boundary in the variation. Integrate by parts. For two different functions one uses the norm of each in its own place. As the $u$ are geometrically separated, summing the right side over $u\le v\le X$ costs $O(M(X))$ times the indicated norms. In particular replacing $f$ by its Fejér trigonometric approximations in (5), divided by $\sqrt{M(X)}$, has mean square cost tending to zero uniformly in $X$ for the finite sums. The differences have uniformly bounded sup norm and variation and tend to zero in $L^1$.

For two factors $f(tx/u_S)$ and $f(x/u_{S'})$, the ratio of their frequencies is $t u_{S'}/u_S$. Pairs of scales with ratio outside $[1/R,R]$ contribute $O_t(M(X)/R)$ by (6) and geometric summation. Inside it only finitely many different ratios occur. For each, the mean of a single product tends to the long-interval mean just computed as $X/u_S\to\infty$. The convergence is uniform over these finitely many ratios. Those with $u_S>X/H$ for any fixed $H$ account for only $O_{R,H}(1)$ pairs here. This justifies summing the long-interval means and then letting $R$ tend to infinity.

A rational ratio $t u_{S'}/u_S$ can occur exactly when $t=c u_F$ for rational $c>0$ and $S'=S\mathbin{\triangle}F$ (toggle membership on $F$). In that case the ratio is $c\prod_{j\in F\setminus S}r_j$. The membership frequencies from §2 give precisely $V M(X)K(t)+o(M(X))$ for the total covariance sum. The same calculation with two fixed magnifications gives their ratio in place of $t$. The means of the unnormalized sums are $O_t(1)$ since each term has average $O_t(u/X)$. The bounded remainder in (5) affects normalized second moments by $o(1)$ using Cauchy–Schwarz.

## 5. Why the fluctuations look Gaussian

We supply the argument because geometric spacing alone would not generally justify independence. First replace $f$ by a fixed zero-mean trigonometric polynomial and take any fixed real linear combination of the finitely many magnifications. The summands at scale $u$ are now finite linear combinations of $e^{2\pi i a x/u}$ with $a$ in a finite set of nonzero real numbers, using both signs. The normalized second moment has a limit by the same pair argument as in §4. A matching of two frequencies contributes if their sum is zero. The limiting second moment for the polynomial need not equal (2) until we pass to the limit in the approximation.

For each fixed integer $k\ge1$ there are positive constants $\kappa,R_0$ depending on $k$ and the frequency set with these properties.

* Every nonempty sum of at most $k$ terms $a_i/u_i$ with **no** nonempty zero subsum has absolute value at least $\kappa/\min u_i$.
* In a zero sum of at most $k$ terms minimal under deletion, the ratio $\max u_i/\min u_i$ is at most $R_0$.

To prove both, otherwise take a sequence of counterexamples, order their scales, fix the number and coefficients by a subsequence and multiply by the smallest scale. By §2 each ratio $u_i/\min u_i$ can be made constant or divergent to infinity along a further subsequence. The terms with bounded ratio then sum to zero exactly, because all others tend to zero after rescaling. In the first assertion that is forbidden. In the second, the unbounded ratio would have made this a proper nonempty zero subsum. This proves the properties.

Write $M=M(X)$. For a fixed moment order $k$, first retain only $u\le X/M^{k+2}$. The discarded $O_k(1+\log M)$ bounded terms are uniformly negligible after division by $\sqrt M$. In the expansion of the $k$th moment, any nonzero frequency sum may first have all zero subsums removed. The first property bounds its absolute value below by $\kappa M^{k+2}/X$. Consequently each such oscillatory integral, normalized by interval length, is $O_k(M^{-k-2})$. There are only $O_k(M^k)$ terms.

A tuple with total frequency zero splits into minimal zero sums. Each such group contains at least two terms, and has $O_k(M)$ possible assignments by the second property and geometric separation. Thus after dividing by $M^{k/2}$ the groups of size greater than two give $o(1)$. For even $k$ the remaining pairings give $(k-1)!!$ times the normalized zero-frequency second moment raised to power $k/2$. A tuple counted under two different pairings has a connected component of at least four entries linked by pair constraints. All its scales are within a fixed ratio, so such assignments lose at least one factor $M$ and are negligible. Odd moments tend to zero.

For clarity about the truncation, one may take a common cutoff $X/M^{2k+2}$ to calculate all moments through order $2k$. The retained normalized sums then have bounded $2k$th moments by the preceding count. Hölder and the uniform size of the omitted normalized tail justify putting it back for the $k$th moment. The second moment is unchanged in the limit. This gives convergence in law by the moments of a Gaussian, including the zero-variance case. Finally (6) permits passage to $f$ in mean square, hence also for characteristic functions. Applying this to each linear combination proves the joint convergence.

The appearance of the Gaussian does not make all the readings independent. The covariance (2) retains information about exactly which building blocks have changed. The next note uses it for [recovery and a test of calibration error](reading-the-generators-by-changing-scale.md).
