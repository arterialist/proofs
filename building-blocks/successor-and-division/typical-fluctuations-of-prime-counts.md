# A transition in the typical size of a count built from prime decisions

**16 December 2026 · Research draft.** The [original experiment](../../ORIGINAL_IDEA.md) makes one random decision at each prime. All multiples of that prime share the decision. Here we ask how large a fluctuation one usually sees. The [variance calculation](rare-prime-survival-and-rh.md) gives a square-root scale. The distribution on that scale can still change, even when the limiting variance is exactly the same. This note develops the distributional calculation. It has not been independently refereed or formalized.

## 1. What changes in a typical run

Put a switch on every prime $p$. Keep it with probability $1-p^{-1/m}$, independently of every other prime, and remove all multiples of the other primes. Retain 1. Increasing $m$ makes survival less likely at every fixed prime. The switch for 2 alone affects half the number line.

Call the surviving count through $x$ by the name $N_m(x)$. Subtract the number in the first half from the number in the second,
$$
D_m(x)=N_m(x)-2N_m(x/2).
$$
Use the same switch settings at every cutoff. For a large $X$, pick $x$ independently between $X$ and $2X$ with $\log x$ uniform. This last averaging is part of the statement. The scale of the root mean square is
$$
s_m(x)=\sqrt{x^{1-1/m}/m}.
$$
Assume $m,X\to\infty$ and $X/m\to\infty$. The latter condition excludes the case where only a few numbers survive. Write
$$
\eta_X=\frac{\log m}{\sqrt{2\log\log X}},\qquad
g(a)=\mathbb P(|G|\le a)=\frac1{\sqrt{2\pi}}\int_{-a}^a e^{-t^2/2}dt,
\quad G\sim N(0,1),\qquad g(\infty)=1.
$$

**Theorem 1.** Whenever $\eta_X\to\eta\in[0,\infty]$,
$$
\boxed{
\frac{D_m(x)}{s_m(x)}
\ \Longrightarrow\ \sqrt{g(\eta)}\,G,\qquad
\mathbb E\left|\frac{D_m(x)}{s_m(x)}\right|^2\longrightarrow 1.}
\tag{1}
$$
Here $\Longrightarrow$ denotes convergence in distribution, and all logarithms are natural.

* At $\eta=\infty$ a standard bell curve describes the fluctuations.
* At $\eta=1$ a bell curve remains, with about 68.27% of the original variance. The rest is carried by events that escape every fixed multiple of the scale in the limit.
* At $\eta=0$ the normalized deviation tends to zero in probability. Even then the mean square tends to one.

Precisely, for $U=D_m(x)/s_m(x)$,
$$
\lim_{M\to\infty}\lim_{X\to\infty}
\mathbb E\big[U^2\mathbf1_{|U|>M}\big]=1-g(\eta).
$$
Indeed the bounded contribution from $|U|\le M$ converges by (1) for each $M>0$. For $0<r<2$, $\mathbb E|U|^r\to g(\eta)^{r/2}\mathbb E|G|^r$ by uniform integrability.

There are **two distinct scales**. The [distribution of how many primes act together](prime-interactions-and-random-cycles.md) changes when $(\log X)/m$ is of order one. The fraction of variance seen in typical outcomes changes much later, when $\log\log X$ is of order $(\log m)^2$. At $X=2^m$ there is already a substantial contribution from interactions between primes and yet the full normal law holds. Very many interacting primes can coexist with a normal law as well.

### 1.1. The joint statement and the role of RH

Let $A_m=\prod_{p\ {\rm removed}}(1-1/p)$ denote the random natural density of survivors. Its existence and positivity for each fixed $m$ follow from $\sum_p p^{-1-1/m}<\infty$ as in the [independent deletion theorem](random-prime-deletion-exponents.md). For any finite list of positive $r$, let $B(r)$ denote standard Brownian motion, so its covariance is $\min(r,l)$. In the setting of (1),
$$
\left(\frac{N_m(rx)-A_mrx}{s_m(x)}\right)_r
\Longrightarrow\big(\sqrt{g(\eta)}\,B(r)\big)_r.
$$
To be precise about the random denominator, the second-moment assertion is
$$
\mathbb E\left[
\frac{(N_m(rx)-A_mrx)(N_m(lx)-A_mlx)}{s_m(x)^2}
\right]\longrightarrow\min(r,l).
\tag{2}
$$
Apply the difference of halves to get (1). We assert finite-dimensional convergence only. The density subtraction here is essential, since varying the small primes changes the density itself.

The proved Riemann hypothesis is used in §7 to transfer the result to actual surviving counts. See [Sutherland’s record for the Alpöge–Claude proof](https://math.mit.edu/~drew/shortgrh/) and [the OpenAI verification](https://math.mit.edu/~drew/erh/). The probabilistic calculation in §§2–6 uses the quantitative prime number theorem. The normal law is for this explicitly randomized arithmetic experiment. The ordinary prime sequence has no switch randomness.

### 1.2. Related work

The proof builds on the ideas of [Harper on low moments](https://arxiv.org/abs/1703.06654), [Gorodetsky and Wong on martingale limits](https://arxiv.org/abs/2405.20311) and [their critical case](https://arxiv.org/abs/2508.12956). For sums over integers free of small primes, [Xu](https://arxiv.org/abs/2303.06774) found the threshold in the first absolute moment. In a different experiment involving sums on short intervals, [Harper, Soundararajan and Xu](https://arxiv.org/abs/2606.29040) obtain the same Gaussian probability as a variance factor, with the inverse relative interval length playing the role of $m$. Compare also [Zhu and Zhang](https://arxiv.org/abs/2611.30763) for random signs. Those results concern different coefficients or sets. The proof below treats a changing Bernoulli law, its induced counts and a moving prime cutoff. At $g(\eta)=0$ we prove collapse on the root mean square scale. A nondegenerate limit after a further rescaling would be a stronger conclusion.

## 2. Reduction to products of centered decisions

Use the notation
$$
T=\log X,\quad \kappa=1/m,\quad \alpha=1-\kappa,\quad c=\alpha/2,\quad
\lambda=T/m,\quad q_p=p^{-\kappa},\quad B_p=q_p-X_p,
$$
where $X_p$ is 1 for a removed prime. Write $B_d=\prod_{p\mid d}B_p$ for squarefree $d$, $B_1=1$, and set $B_d=0$ on other integers. Put $v_d=\mathbb E|B_d|^2$, so
$$
v_p=p^{-\kappa}(1-p^{-\kappa}),\quad
a(d)=d^\kappa v_d=\mu(d)^2\prod_{p\mid d}(1-p^{-\kappa}).
$$
The $B_d$ are orthogonal. Define
$$
Z(rX)=\sum_{1<d\le rX}B_d .
$$

**Theorem 2.** At deterministic $X$, with the same assumptions on $m,X,\eta_X$,
$$
(Z(rX)/s_m(X))_r\Longrightarrow\big(\sqrt{g(\eta)}\,B(r)\big)_r.
\tag{3}
$$
The second moments before taking the limit have limiting covariance $\min(r,l)$, even when $g(\eta)<1$.

We give details since a simple fourth moment argument misses much of the range. The uniform estimate (6) of the [variance proof](rare-prime-survival-and-rh.md) and partial summation imply
$$
V(y):=\sum_{1<d\le y}v_d\ll\kappa y^\alpha,\qquad
V(y)\sim\kappa y^\alpha\quad(y,m\to\infty).
\tag{4}
$$
The main factor from integrating $t^{-\kappa}$ is $1/\alpha\to1$. This proves the second moment assertion. In particular, for fixed $h>0$ and $\epsilon>0$, uniformly for $z\ge\epsilon T$,
$$
V(e^{z+h})-V(e^z)\ll \kappa e^{\alpha z}\big(e^h-1+o(1)\big).
\tag{5}
$$

We may take subsequences so $\lambda$ tends to a limit in $[0,\infty]$. If $\lambda\to0$, the primes alone supply the variance in (4) at every $y=rX$. Indeed $v_p=(1+o(1))\kappa\log p$ uniformly for $p\le rX$ and $X^\alpha\sim X$. The other terms have negligible second moment. The bounded independent prime variables satisfy the ordinary central limit theorem for increments since $s_m(X)\to\infty$ and $g(\eta)=1$. In §§3–6 take $\lambda$ bounded below by a positive constant. Then $m\ll T$.

## 3. The random Euler product estimate

For fixed $a\in(0,1]$, $b\ge0$, set $Y=X^a$, $\sigma=c+b/(2T)$ and
$$
Y_p(t)=\frac{|1+B_p p^{-\sigma-it}|^2}{1+v_p p^{-2\sigma}},
\quad
L_y(t)=\prod_{p\le y}Y_p(t).
$$
Each factor has expectation one. For every bounded integrable function $w$ supported on a compact interval,
$$
\int w(t)L_Y(t)dt-g(\eta)\int w(t)dt\ \xrightarrow{\mathbb P}\ 0 .
\tag{6}
$$
The same conclusion holds for $w$ varying with $X$ and converging in $L^1$ to an integrable function. Indeed the expected cost of changing the weight is bounded by its $L^1$ distance. For the main assertion we may first restrict to $t$ in an interval $I=[d,D]$ with $0<d<D$ fixed. Evenness handles the negative side, and Markov’s inequality handles a small neighborhood of zero.

### 3.1. Local calculations

Put $A_p=v_p p^{-2\sigma}=(1-e^{-(\log p)/m})e^{-b\log p/T}/p$. Tilt the original probability distribution by the density $L_Y(t)$, writing $\mathbb E_t$ for expectation with this density. The prime variables remain independent. Write $\theta_p=t\log p$. Uniformly on $I$ as $m\to\infty$,
$$
\begin{aligned}
\mathbb E_t\log Y_p(t)&=2A_p\cos^2\theta_p+O(A_p p^{-\sigma}),\\
\operatorname{Var}_t\log Y_p(t)&=4A_p\cos^2\theta_p+O(A_p p^{-\sigma}),\\
\log\mathbb E[Y_p(t)Y_p(s)]&=4A_p\cos(t\log p)\cos(s\log p)+O(A_p p^{-\sigma}).
\end{aligned}
\tag{7}
$$
Indeed $Y_p(t)=1+\xi_p(t)$ with
$$
\xi_p(t)=\frac{2B_p p^{-\sigma}\cos\theta_p+(B_p^2-v_p)p^{-2\sigma}}{1+A_p}.
$$
Use $\mathbb E\xi_p=0$, $|B_p|\le1$, $\mathbb E|B_p|^j\le v_p$ for $j\ge2$, and Taylor expansion. All $Y_p$ lie in a fixed compact subset of $(0,\infty)$ for $\sigma\ge1/4$. Third absolute moments of $\xi_p$ are $O(A_p p^{-\sigma})$. The same estimates hold for the logarithms. The errors sum to $o(1)$ by dominated convergence.

We also use the two-point tilt with density $L_Y(t)L_Y(s)/\mathbb E[L_Y(t)L_Y(s)]$. It is a product distribution. In its mean of $\log Y_p(t)$ add $4A_p\cos(t\log p)\cos(s\log p)$ to the first formula in (7), keeping the same error. The variance is unchanged to that precision. The covariance of the two log variables is $4A_p\cos(t\log p)\cos(s\log p)+O(A_p p^{-\sigma})$. These statements follow by multiplying the Taylor expansions. Finally,
$$
\mathbb E_t\partial_t\log Y_p(t)=0,\qquad
\mathbb E_t|\partial_t\log Y_p(t)|^2\ll A_p(\log p)^2 .
\tag{8}
$$
The first follows by differentiating $\mathbb E Y_p(t)=1$, the second from the displayed $\xi_p$ and the uniform positive lower bound.


### 3.2. Sums over primes

Here are the estimates behind the dependence on distance between two arguments. With $1\le R\le aT$,
$$
\sum_{\log p\le R}A_p=\log^+(R/m)+O(1),\qquad
\sum_{\log p\le R}A_p(\log p)^2\ll R^2 .
\tag{9}
$$
Here $\log^+ y=\max(\log y,0)$. For bounded $|\xi|$, partial summation of the quantitative prime number theorem replaces
$$
\sum_{R_1<\log p\le R_2} A_p e^{i\xi\log p}
\quad\text{by}\quad
\int_{R_1}^{R_2}\frac{(1-e^{-r/m})e^{-br/T}}r e^{i\xi r}\,dr
\tag{10}
$$
with an $o(1)$ error uniform on subintervals of $[0,aT]$. For example on each unit interval starting at $j$ estimate against $d(\vartheta(e^r)-e^r)$ as in (5) of the [interaction proof](prime-interactions-and-random-cycles.md), now with the extra bounded oscillation and shift. The error is $O_{b,D}(m^{-1}(1+j)^{-2})$. Formula (9) follows by integration and the Chebyshev bound. For $\xi\ne0$ the integral in (10) is $O(1/(|\xi|\max(m,R_1)))$, since the nonoscillating factor is decreasing and at most $\min(1/m,1/R_1)$.

It follows that for fixed distinct $t,s$ in $I$, the sum of the cross terms in (7) is $o(1)$ on every prefix, using the frequencies $t-s$ and $t+s$. For $|t-s|\ge1/m$ the cross sum is uniformly $O_I(1)$. For smaller separations the same bound holds on the tail $\log p>R$ whenever $R|t-s|$ is bounded below by a fixed positive constant. The mean and variance of $\log L_{\exp R}(t)$ under the one-point tilt are $\log^+(R/m)+O(1)$ and $2\log^+(R/m)+O(1)$, respectively. They have the same estimates under the two-point tilt at fixed distinct arguments. These results hold on all prefixes.

If $\lambda$ stays bounded then the second moment of $L_Y(t)$ is bounded uniformly by (7) and (9). The pair expectation tends to 1 for fixed distinct positive arguments. Integration and dominated convergence prove (6) in mean square with $g(\eta)=1$.

### 3.3. Why a Gaussian probability appears

Suppose $\lambda\to\infty$. Write $k_0=\log m$, $l=\log(aT/m)\to\infty$ and $n=\lfloor l\rfloor$. Use prefixes $R_j=m e^j$, $0\le j\le n$, followed by $R_{n+1}=aT$. Denote their products by $L_j^*(t)=L_{\exp R_j}(t)$. Under the one-point tilt,
$$
\left(\frac{\log L_{\lfloor lu\rfloor}^*(t)-\lfloor lu\rfloor}{\sqrt{2l}}\right)_{0\le u\le1}
\Longrightarrow (W(u))_{0\le u\le1}
\tag{11}
$$
with linear interpolation at the mesh points and with the last partial block included, where $W$ denotes standard Brownian motion. Under the two-point tilt, at fixed distinct $s,t$ the two processes converge jointly to independent Brownian motions.

To verify (11), center each independent prime contribution under the relevant tilt. The error in replacing the cumulative mean by $j$ is $O(1)$ uniformly on the grid. Each full block after the initial prefix has bounded variance by (7)–(10), as does the initial one. Each block has bounded fourth centered moment by independence, the bounded prime log terms and the uniform variance bound. The total variance up to $j$ is $2j+O(1)$ and the cumulative cross covariance for the two processes is $O(1)$. Thus the triangular array central limit theorem applied to disjoint groups of blocks, with the fourth moments giving Lindeberg, gives the asserted finite-dimensional limits. Tightness follows directly. For a sum of $r\ge1$ adjacent centered blocks the fourth moment is $O(r^2)$, and the same bound holds for the fourth moment of its largest absolute partial sum by Doob’s inequality. Cover the grid with $O(1/\delta)$ groups of length at most $\delta l+2$. After scaling, the probability of an oscillation larger than $\epsilon$ within any group is $O(\delta/\epsilon^4)$ in the upper limit. Adjacent groups suffice for the modulus of continuity. A final partial block has negligible normalized size.

Take $A=4\log(l+2)$. Call a point $t$ good for sign $\pm$ if, for every prefix in the grid,
$$
\log L_j^*(t)\le\log R_j\pm A.
$$
The minus condition is the stronger one. Because $A=o(\sqrt l)$, $k_0/\sqrt{2l}\to\eta$ and $\log R_j=k_0+j$ except for the final fractional step, the probabilities of either condition under the one-point tilt tend to
$$
\mathbb P\{\max_{0\le u\le1}W(u)\le\eta\}=g(\eta)
$$
by the reflection principle. This holds for $\eta=0$ and $\infty$ too. Indeed when $\eta$ is finite, $\log m=O(\sqrt{\log T})$ so $l\sim\log T$. When $\eta=\infty$ the ratio also diverges with $l$ in the denominator. Under the two-point tilt the joint good probability at fixed distinct points tends to $g(\eta)^2$.

### 3.4. The good mass concentrates

By (8), independence under the tilt and (9),
$$
\mathbb E \sup_{t\in I}L_j^*(t)
\le 1+\int_I \mathbb E|\partial_t L_j^*(t)|dt
\ll_I R_j.
$$
The derivative estimate follows on rewriting the last expectation as the tilted expectation of the absolute log derivative. By the union bound the probability that any point fails the plus condition is $O_I((l+2)e^{-A})=o(1)$. The expected integral of $L_Y$ over points satisfying the plus but failing the minus condition tends to zero by the one-point probabilities and dominated convergence. We can therefore impose the minus condition in (6) with error tending to zero in probability.

Let $L^-(t)=L_Y(t)$ on the minus condition, zero elsewhere. Its integral against $w$ has expectation tending to $g(\eta)\int w$. On $|s-t|\ge1/m$ the expectation $\mathbb E[L^-(t)L^-(s)]$ is uniformly bounded by (7) and (10). At fixed distinct points it tends to $g(\eta)^2$ by the two-point tilt. The integral on this region therefore gives the square of the limiting mean for a real test.

For $0<|s-t|<1/m$ take the largest grid value $R_j\le1/|s-t|$. On the minus condition $L_j^*(t)\le R_j e^{-A}$. Drop the other restrictions. The expectation of $L_j^*(s)$ is 1. The tail factors are independent of this prefix and their pair expectation is $O_I(1)$, since the tail is empty or $R_j|s-t|\ge e^{-1}$. Thus
$$
\mathbb E[L^-(t)L^-(s)]\ll_I R_j e^{-A}.
$$
For each $j$ the region in $s$ has length at most $2/R_j$. Its sum over all $j$ costs $O_I((l+2)e^{-A})=o(1)$. This proves mean-square concentration of the restricted integrals, hence (6). The unrestricted integrals need not converge in mean square. This distinction permits the loss of variance in (1).

## 4. From Euler products to the energy in a range of sizes

To treat a fixed real linear combination of the counts in (3), let $b_i$ be its coefficients and $r_i>0$ the cutoffs. Put
$$
F_Y(z)=\sum_i b_i\sum_{\substack{d\le r_i z\\ P^+(d)\le Y}} B_d,
\qquad L_0=\min(0,-\log\max_i r_i).
$$
Here $P^+(d)$ is the largest prime factor with $P^+(1)=1$. Keep the term $d=1$ in these inner sums. Define a positive measure by
$$
\int f(v)\,d\mathcal M_a(v)=
\frac1{\kappa T}\int_{L_0}^\infty
 f(u/T)e^{-\alpha u}|F_{X^a}(e^u)|^2du .
$$
For each fixed $a>0$, $a\le1$, this measure satisfies
$$
\int f\,d\mathcal M_a-g(\eta)\int f\,d\mathbb E\mathcal M_a
\ \xrightarrow{\mathbb P}\ 0
\tag{12}
$$
for bounded continuous $f$ supported on a compact subinterval of $(0,\infty)$, and also for interval restrictions of these tests.

Here is the reason for choosing a measure. For $f(v)=e^{-bv}$, $b\ge0$, Mellin–Plancherel on $\Re s=\sigma=c+b/(2T)$ gives exactly
$$
\int f\,d\mathcal M_a=
\frac{\prod_{p\le X^a}(1+A_p)}{\kappa T}
\int_{\mathbb R}
\left|\frac{\sum_i b_i r_i^{\sigma+it}}{\sigma+it}\right|^2
L_{X^a}(t)\,\frac{dt}{2\pi}.
\tag{13}
$$
The sum on squarefree numbers with primes up to $X^a$ is finite. The prefactor is bounded by (9) and the positive lower bound on $\lambda$. The deterministic test converges in $L^1$ by dominated convergence. Apply (6), noting that the deterministic average in (13) is obtained by removing the factor $L_{X^a}$. The expected total mass is uniformly bounded by the case $b=0$. Polynomials in $e^{-v}$ approximate continuous tests on $[L_0,\infty]$ with a limit at infinity. This proves (12) for the continuous tests. On compact subintervals of $(0,\infty)$, $\mathbb E\mathcal M_a$ has a uniformly bounded density for large $T$, by (4) and the separate $d=1$ term. Thus approximation at endpoints costs arbitrarily little in expectation, as required for intervals. We may also use tests converging uniformly there.

## 5. Revealing the largest prime last

Reveal the prime decisions in increasing order. For the fixed linear combination in §4, the normalized martingale differences are
$$
\Delta_p=\frac{B_p}{s_m(X)}\sum_i b_i
\sum_{\substack{d\le r_i X/p\\P^+(d)<p}} B_d .
$$
Their sum is $\sum_i b_i Z(r_i X)/s_m(X)$. Write
$$
Q_X=\sum_p\mathbb E(|\Delta_p|^2\mid \text{primes below }p).
$$
We prove
$$
Q_X-g(\eta)\,\mathbb E Q_X\xrightarrow{\mathbb P}0.
\tag{14}
$$
The mean tends to $\sum_{i,j} b_ib_j\min(r_i,r_j)$ by orthogonality and (4).

### 5.1. The two ends

For fixed $0<\epsilon<1/4$ the sum over $p\le X^\epsilon$ has expectation $O(\epsilon)+o(1)$. Here are details of a bound uniform in $\lambda$. On logarithms use the squarefree measure
$$
\nu_z=\sum_{P^+(d)\le z}\frac{a(d)}d\,\delta_{\log d}
$$
including $d=1$, with $z=X^\epsilon$. Its total mass is at most $C(1+\kappa\log z)$ by (9). Multiplying the measure by its argument $t=\log d$, and summing over the primes in $d$, gives the measure inequality
$$
t\nu_z\ \le\
\left(\sum_{p\le z}\frac{(1-q_p)\log p}{p}\delta_{\log p}\right)*\nu_z .
$$
We have dropped coprimality on the right. On every unit interval the first factor has mass $O(\min(1,\kappa\log z))$ by Chebyshev. Hence on each unit interval with $t\ge T/2$ the mass of $\nu_z$ is $O(\epsilon)$ times $\kappa$, since $(1+u)\min(1,u)\le2u$. Integrate $e^{\alpha t}$ up to $T+O(1)$ and use the total mass for the part below $T/2$. After division by $\kappa X^\alpha$ this proves the estimate because $1/\kappa\ll T$.

For $p>X^{1-\epsilon}$ first remove the inner $d=1$ term. The expected sum of conditional variances of the rest is at most
$$
C\sum_{X^{1-\epsilon}<p\le C X}\frac{1-q_p}{p}
\ll\epsilon+o(1)
$$
by (4) and the prime number theorem. Restoring $d=1$ adds a deterministic contribution and a cross term whose expected absolute value is $O(\sqrt\epsilon)+o(1)$ by Cauchy–Schwarz. The deterministic term is bounded and is $O(1/\lambda)$ since $\sum_{p\le CX}p^{-\kappa}\ll X^\alpha/T$. It is negligible when $\lambda\to\infty$, and when $\lambda$ has a finite limit $g(\eta)=1$. Thus both ends are controlled for (14).


### 5.2. The middle and replacement of the prime sum

Split $[\epsilon,1-\epsilon]$ into finitely many intervals $(a,d]$ of width at most $\Delta$ for the variable $(\log p)/T$. In each interval replace the inner restriction $P^+<p$ by $P^+\le X^a$. The sum over the middle of the expected squares of the changes in the normalized differences is $O_\epsilon(\Delta)+o(1)$. Indeed any newly omitted integer has at least two prime factors in the same interval. With a nontrivial cofactor, by (4) their total normalized weight on each interval is bounded by a constant times
$$
\left(\sum_{X^a<p\le X^d}\frac{1-q_p}p\right)^2 .
$$
The largest sum is $O_\epsilon(\Delta)+o(1)$ and the sum of the sums is bounded in terms of $\epsilon$. For cofactor 1, fix the larger prime $p$. The sum of $v_q$ over possible other primes $q$ in its interval with $q\le C X/p$ is
$$
\ll_\epsilon (X/p)^\alpha/T
$$
by the prime number theorem since $q>X^\epsilon$. Sum over $p$ and normalize, obtaining $O_\epsilon(\Delta/\lambda)+o(1)$ since each $p$ now costs a factor $(1-q_p)/p$ and **only intervals that can reach $pq$ of size $X$ matter**. To justify the last restriction, first discard $pq\le X e^{-\sqrt T}$. By orthogonality their total normalized weight is $o(1)$ by (4), since a squarefree product of two primes determines its factors. For the rest, $|\log p/T-1/2|\le\Delta+O(T^{-1/2})$, and the sum of $(1-q_p)/p$ there is $O(\Delta)+o(1)$. Cauchy–Schwarz now bounds the change of the bracket in $L^1$ by $O_\epsilon(\sqrt\Delta)+o(1)$.

With the inner restriction frozen, the bracket for this interval is
$$
\sum_{X^a<p\le X^d}\frac{1-q_p}{\kappa p}\,
J(T-\log p),\qquad
J(u)=e^{-\alpha u}|F_{X^a}(e^u)|^2.
$$
It differs in $L^1$ by $o(1)$ from
$$
\int_{aT}^{dT}\frac{1-e^{-\kappa w}}{\kappa w}\,
J(T-w)\,dw
=\int_{1-d}^{1-a}\frac{1-e^{-\lambda(1-v)}}{1-v}\,d\mathcal M_a(v).
\tag{15}
$$
To check this replacement, partition the $w$ range in pieces of fixed length $0<h\le1$ and possibly one shorter piece. For arguments within $h$ of one another, orthogonality and (5) bound the mean square of the difference of $e^{-\alpha u/2}F_{X^a}(e^u)$ by $O(\kappa(h+o(1)))$, uniformly for $\epsilon T\le u\le(1-\epsilon)T$. Each of the original mean squares is $O(\kappa)$, including the exponentially small $d=1$ term. Cauchy–Schwarz gives an $O(\kappa\sqrt{h+o(1)})$ expected change of $J$. Replace $J$ by one endpoint in each piece, in both expressions. This costs $O_\epsilon(\sqrt h)+o(1)$ since their positive deterministic weights sum to $O_\epsilon(1/\kappa)$. For the endpoint tests (10) with $b=\xi=0$, summed in absolute value over the pieces, gives $o(1)$ after using $\mathbb E J=O(\kappa)$. Indeed a unit interval meets $O(1+1/h)$ pieces. Send $h\downarrow0$ after $X\to\infty$.

The test in (15) converges uniformly on this fixed interval. By (12), (15) differs in probability from $g(\eta)$ times its own expectation by $o(1)$. Sum the finitely many pieces. Send $\Delta\downarrow0$ and then $\epsilon\downarrow0$, using the error estimates just proved and Markov’s inequality. This proves (14).

## 6. Absence of single large martingale jumps

For fixed $\epsilon>0$ the sum of fourth moments of $\Delta_p$ over $p\ge X^\epsilon$ is $o(1)$. For clarity, a crude but sufficient bound for the fourth moment of the unnormalized inner sum, with arguments bounded by $Y\ge1$, is $O_\delta(Y^{2+\delta})$ for any $\delta>0$. In the expansion of the fourth power, any prime appearing in just one of the four squarefree factors makes the expectation zero. Hence their product, at most $Y^4$, has every prime repeated. Such integers are of the form $a^2 b^3$ and there are $O(Y^2)$ of them by summing $Y^2/b^{3/2}$. Each has at most $O_\delta(Y^\delta)$ ordered representations by the standard divisor bound. All prime variables are bounded by one. Taking $Y=C X/p$ gives
$$
\sum_{X^\epsilon\le p\le C X}\mathbb E|\Delta_p|^4
\ll_{\epsilon,\delta} m^2 X^{2\kappa+\delta-\epsilon}
=o(1)
$$
with $\delta<\epsilon/2$, since $m\ll T$. For smaller primes use §5.1 and then send $\epsilon\downarrow0$. Thus the unconditional Lindeberg sums tend to zero, and the conditional ones tend to zero in probability by Markov’s inequality.

The [martingale central limit theorem](https://galton.uchicago.edu/~lalley/Courses/383/Lindeberg.pdf) and (14) prove the asserted normal limit for each real linear combination with positive limiting bracket. For zero limiting bracket the result is convergence to zero in probability. Indeed predictably discard the first difference for which cumulative conditional variance would exceed $\tau$, and all subsequent differences. The stopped second moment is at most $\tau$, while the probability of any discard tends to zero. Then send $\tau\downarrow0$. Cramér–Wold proves (3).

## 7. Transfer to the count of surviving integers

We now use the RH-dependent estimates from the [two-halves variance proof](rare-prime-survival-and-rh.md). First fix $x$ with $\log x$ uniform on $[T,T+\log 2]$, independent of the choices, and define
$$
\mathcal D(x)= Z(x)-2 Z(x/2).
$$
The same assertions below hold for each fixed dilation of the window, and the expectation includes that window unless only the prime choices are specified. We claim
$$
\mathbb E\left|\frac{D_m(x)-W_m(x)-\mathcal D(x)}{s_m(x)}\right|^2=o(1),
\qquad W_m(x)=\mathbb E_{\rm primes}D_m(x).
\tag{16}
$$
Indeed use the exact orthogonal expansion (1) of the [interaction note](prime-interactions-and-random-cycles.md). In the difference first retain just the terms $h=1$ of that formula. Equation (5) of the variance proof then replaces its basic function $f_\kappa(u)=e^{-cu}W_m(e^u)$ by
$$
f_\kappa(u)-e^{-cu}\big(\mathbf1_{u\ge0}-2\mathbf1_{u\ge\log 2}\big).
$$
Its squared norm is $O(\kappa)$ by (10) of that proof and the $O(\kappa)$ norm change on replacing $1/2$ by $c$ in the elementary exponential. Integrating over the window and applying the local bound (7) there gives $O(\kappa)$ after normalization. For the omitted terms with $h>1$, use the absolute estimate for pairs $h,j>1$ in §6 there, giving $o(1)$ for their normalized second moment. This proves (16).

The mean itself is negligible here. Let $f_0(u)=e^{-u/2}(\mathbf1_{u\ge0}-2\mathbf1_{u\ge\log2})$. The measures
$$
\frac1\kappa |f_\kappa(u)-f_0(u)|^2du
\quad\text{pushed forward to } v=\kappa u
$$
converge weakly to a finite absolutely continuous measure with convergence of the total mass, by (7) of the [multiplicity calculation](finite-count-and-zero-multiplicity.md). Thus their mass on intervals of length $\kappa\log2$ tends to zero uniformly in position. To see this, use tightness outside a compact interval and a finite grid of intervals of arbitrarily small limiting mass inside it. The contribution of $f_0^2/\kappa$ on the original window is $O(m/X)=o(1)$. Consequently
$$
\mathbb E\left|W_m(x)/s_m(x)\right|^2=o(1).
\tag{17}
$$
Equations (16) and (17) also give a uniform constant upper bound on the normalized second moments for all windows farther out, by (4). The joint-limit estimates used here hold on every sequence with $X,m,X/m\to\infty$.

Finally, writing $E_m(x)=N_m(x)-A_m x$, telescoping gives
$$
E_m(x)=-\sum_{j\ge1}2^{-j}D_m(2^j x),\qquad
Z(x)=-\sum_{j\ge1}2^{-j}\mathcal D(2^j x).
$$
The first identity follows pointwise from the density. The second follows in $L^2$ from (4). Both series converge in normalized $L^2$, since the tail is bounded in norm by a constant times $\sum_{j>J}2^{-j(1-\alpha/2)}$. Apply (16)–(17) for each fixed $j$ and then let $J\to\infty$ to get
$$
\mathbb E\left|\frac{N_m(x)-A_m x-Z(x)}{s_m(x)}\right|^2\longrightarrow0 .
\tag{18}
$$
For $r x$ use $\log(rX)$ as the left endpoint and $s_m(rx)/s_m(x)=r^c$. The convergence of (3) for fixed deterministic arguments holds along every sequence of choices $x\in[X,2X]$, since $\eta_x$ and all limiting regimes agree. Integrate bounded continuous tests over $x$. Equations (3), (4) and (18) give (1)–(2). This proves Theorem 1.


## 8. Fixed probabilities and the original numerical experiment

The original simulation holds $m$ fixed. For any fixed $0<\kappa<1$, put $\alpha=1-\kappa$ and keep the same probabilities $1-p^{-\kappa}$. At deterministic $x\to\infty$ we have
$$
\frac{D_m(x)}{x^{\alpha/2}}\xrightarrow{\mathbb P}0,\qquad
\frac{\mathbb E|D_m(x)|^2}{x^\alpha}\longrightarrow V_\alpha>0.
\tag{19}
$$
Here $m=1/\kappa$ need not be integral. The [fixed-parameter covariance note](random-prime-deletion-covariance.md) proves the second assertion and gives $V_\alpha$ explicitly. The first also implies convergence of every absolute moment of order strictly between zero and two on the same scale. Thus the [almost sure exponent](random-prime-deletion-exponents.md) and the typical size can tell different things about the same experiment.

To prove the first assertion condition on the outcomes at all primes $p\le y$ for fixed $y$. The proof of (5) of the covariance note gives
$$
\lim_{x\to\infty}\frac{\mathbb E(|D_m(x)|^2\mid X_p,\ p\le y)}{x^\alpha}
=\int_{\mathbb R}w_\alpha(t)
\prod_{p\le y}\frac{|1-X_p p^{-c-it}|^2}{\mathbb E|1-X_p p^{-c-it}|^2}\,dt,
\tag{20}
$$
where $c=\alpha/2$ and $w_\alpha$ is the nonnegative integrable density of the unconditional second moment in that formula, including $1/(2\pi)$. Indeed the local factor for the random convolution at a conditioned prime changes from the mean squared modulus of $(1-X_p p^{-s})/(1-q_p p^{-s})$ to its actual squared modulus on $\Re s=c$. In the two-variable series it is enough to change those finitely many local factors before extracting $\zeta(s_1+s_2+\kappa)$. Each new factor still has an absolutely convergent coefficient norm on the same lines. The same dominated convergence proof applies. No inversion of the unconditional factor as a power series is required.

For this product repeat §3 with $b=0$ and $T=\log y$, $a=1$, retaining fixed $m$. The new factor minus one is
$$
\frac{(q_p-X_p)(2p^{-c}\cos(t\log p)-p^{-2c})}
 {1-q_p(2p^{-c}\cos(t\log p)-p^{-2c})}.
$$
The estimates (7)–(8) therefore hold with errors $O_\alpha(A_p p^{-c})$ summable in $p$ and $A_p=(1-q_p)/p$. At fixed $m$ errors in (10) are bounded instead of tending to zero, which suffices for the one-point limit (11). The parameter is $\eta=0$. Only the plus condition is needed. Its failure anywhere on $I$ has probability tending to zero, and its expected mass at good points tends to zero by (11). Approximate $w_\alpha$ in $L^1$ as before. Thus the right side of (20) tends to zero in probability as $y\to\infty$. Conditional Markov with upper bound truncated at 1 now proves (19), taking the $x$ limit before the $y$ limit. This argument does not rely on any conjecture about simple zeros.

## 9. A comparison with a sharp cutoff on the same prime directions

There is a closely related check on the arithmetic origin of the scale in (1). Use independent fair signs on primes or independent uniform points of the complex unit circle. For squarefree $d$ multiply the corresponding values to get $f(d)$ and put $f(d)=0$ for nonsquarefree $d$. Replace the soft Bernoulli weights by the sharp restriction that all prime factors of $d$ exceed $R$. Let $\Phi(X,R)$ count all such integers through $X$, including 1 without a squarefree restriction. Suppose $R\to\infty$ and $\log X/\log R\to\infty$. If $\log\log R/\sqrt{2\log\log X}\to\eta$, then
$$
\frac1{\sqrt{\Phi(X,R)}}\sum_{\substack{1<d\le X\\P^-(d)>R}} f(d)
\ \Longrightarrow\ \sqrt{g(\eta)}\,G .
\tag{21}
$$
For the complex case $G$ has independent real and imaginary parts of variance $1/2$. Here $P^-(d)$ denotes the least prime factor. The statement holds for the completely multiplicative Steinhaus function as well, by the negligible contribution in $L^2$ from repeated prime factors. We give the modifications for clarity. This corollary uses no RH.

* In §§2–6 take $m=\log R$, $\kappa=1/m$ as the density scale, set the exponent $\alpha=1$, and let $B_p$ be zero below or at $R$ and the chosen unit variable above. Thus $A_p=\mathbf1_{p>R}p^{-1-b/T}$ in §3. The role of (4) is played by $\Phi(y,R)-1\ll y/\log R$ for all $y$ and $\Phi(y,R)\sim e^{-\gamma_{\rm E}}y/\log R$ when $R,\log y/\log R\to\infty$. These are the classical rough-number estimates from [de Bruijn’s estimate as given by Fan](https://arxiv.org/abs/2306.03347), Mertens’ product and Buchstab’s limit. The count of nonsquarefree terms is $O(y/R)$ since they are divisible by a square above $R^2$. With this correction (5) holds for the restricted squarefree count. One can use normalization $\sqrt{X/\log R}$ initially, with limiting second moment $e^{-\gamma_{\rm E}}$.
* The analogues of (9)–(10) now use the integral with lower cutoff $\max(R_1,m)$ and without $1-e^{-r/m}$. Partial summation above that moving cutoff gives the same bounds. For real signs (7)–(8) are unchanged with the new $A_p$. For a uniform complex unit the linear term in $\xi_p(t)$ is $2p^{-\sigma}\Re(B_p e^{-it\log p})/(1+A_p)$. Its covariance with the linear term at $s$ is $2A_p\cos((t-s)\log p)+O(A_p^2)$. Thus the one-point log mean and variance are $A_p$ and $2A_p$ up to the stated errors, and only the difference frequency occurs. The argument of §3 works on either sign of $t$, now without the evenness reduction. The real case still uses evenness.
* Use absolute squares in (13)–(15). The prime weights in (15) now have numerator 1 since $X^\epsilon>R$ eventually. The small-prime mass estimate in §5.1 uses the same renewal inequality with $a(p)=\mathbf1_{p>R}$, and $(\log z)/m\to\infty$ for fixed $\epsilon$. The fourth-moment argument uses centering and boundedness as before. In the complex case take any real projection $\Re(\overline{w}\Delta_p)$ for fixed $w\in\mathbb C$. Its conditional second moment is $|w|^2/2$ times the conditional absolute second moment by rotational symmetry of the last prime. This gives the asserted circular normal law. For the completely multiplicative Steinhaus function the nonsquarefree terms have mutually orthogonal coefficients and their normalized second moment is $O((\log R)/R)$.

This supplies a comparison for [Xu’s rough-number setting](https://arxiv.org/abs/2303.06774). The two prime rules give the same crossover at the root mean square scale. No claim is made about priority for the sharp-cutoff result. The proof also indicates why a density calculation alone cannot predict the typical fluctuation. The central input is the probability of staying below the increasing thresholds in §3, where the effects of the same primes at several sizes are accumulated.

[Prime interactions and permutations](prime-interactions-and-random-cycles.md) · [Multiplying steps and the simplicity problem](prime-steps-and-their-products.md) · [Counting by one and dividing](counting-projection-and-tensors.md)
