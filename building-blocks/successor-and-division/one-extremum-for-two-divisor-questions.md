# One extremum for two divisor questions

**17 December 2026 · Research draft for review.** This argument uses RH through the [analytic appendix](a-local-formula-for-smooth-numbers.md). It has no independent verification or priority claim.

Choose a whole number up to a prescribed size. Here are two competitions.

1. Count its divisors up to a much smaller ceiling $N$. Give every one the same weight.
2. Count **all** its divisors, giving divisor $d$ weight $1/d$.

In the first competition 99 and 100 are worth the same, and 101 gets nothing if the ceiling is 100. In the second competition the weight changes gradually and the ceiling does not exist. The first asks how many remainder readings can be fooled at the same time. The second gives the classical divisor sum divided by the number, since $\sum_{d\mid m}1/d=\sigma(m)/m$.

There is a range of sizes where a winner of either competition comes close to winning the other, to much higher accuracy than the first zero-dependent fluctuation. This explains the appearance of the same combination of constants and waves in [the clock problem](the-waves-in-a-damaged-remainder-clock.md) and in Ramanujan's result on divisor sums. For historical background see [Musin, §1](https://arxiv.org/pdf/1905.09327#page=1) and [Crim, equation (1)](https://hexagonmath.org/pdf/2611.00182v1#page=1). We do not need any higher-order formula for colossally abundant numbers here.

## 1. A comparison with power saving

Let $Z\to\infty$, let $N$ be an integer and fix $0<\delta<1/2$. Suppose
$$
 Z^{1+\delta}\le N\le Z^{2-\delta}.
$$
Put
$$
 F(N,Z)=\max_{m\le e^Z}\#\{d\le N:d\mid m\},\qquad
 G(Z)=\max_{m\le e^Z}\frac{\sigma(m)}m.
$$
All $m,d$ here are positive integers. Write $\gamma_E$ for Euler's constant. For $z>\sqrt N$, let
$$
 B(N,z)=N-\int_z^N\lfloor N/t\rfloor\frac{dt}{\log t}
$$
when $z\le N$. This is the simple case of de Bruijn's approximation in the appendix.

**Proposed transfer formula.** For every $\epsilon>0$,
$$
 \boxed{\frac{F(N,Z)-B(N,Z)}{N}
  =\log\left(\frac{G(Z)}{e^{\gamma_E}\log Z}\right)
    +O_{\delta,\epsilon}(N^{-1/2+\epsilon}).} \tag{1}
$$
Choose $\epsilon$ small relative to $\delta$. Then even after multiplication by $\sqrt Z(\log Z)^j$ for any fixed $j$, the error tends to zero. In particular all corrections on that scale in one extremum transfer to the other. The logarithm on the right is a natural logarithm of the ratio.

A maximizer of $G$ misses $F$ by at most $O_{\delta,\epsilon}(N^{1/2+\epsilon})$ counts. A maximizer of $F$ **in nonincreasing exponent order** misses $\log G$ by at most $O_{\delta,\epsilon}(N^{-1/2+\epsilon})$ in the logarithm of its weighted score. We do not assert that the exact optimizers coincide.

## 2. Two properties of the winners

An optimizer for either question can be chosen with nonincreasing exponents $e_p$ at the successive primes. For the first question exchange exponents at inverted primes as in [the price calculation, §2](the-powers-in-a-damaged-remainder-clock.md#2-preliminaries-about-divisors). This injects the old divisors into new divisors of no greater size. For the second question the same map strictly increases the reciprocal sum at any inversion. Denote the last prime of such a winner by $P$.

**Support.** For either contest,
$$
 P=Z+O(\sqrt Z\log^2 Z). \tag{2}
$$
The upper bound follows from $\theta(P)\le Z$ and RH. For the lower bound take $z_0=Z-C\sqrt Z\log^2 Z$ for a sufficiently large fixed $C$. Form a candidate from all primes through $z_0$ once, with all powers through $Z$ for primes up to $\sqrt Z$. Its log size is at most $\theta(z_0)+O(\sqrt Z\log Z)\le Z$. The first missing powers $r_p=p^{e_p+1}$ at its represented primes satisfy
$$
 \sum_{p\le z_0}1/r_p\le \sqrt Z/Z+\sum_{n>\sqrt Z}1/n^2\ll Z^{-1/2}.
$$
It loses at most $O(N/\sqrt Z)$ divisors from $\Psi(N,z_0)$, and its log reciprocal sum differs from $\log\prod_{p\le z_0}(1-1/p)^{-1}$ by $O(Z^{-1/2})$.

Suppose $P<z_0$. In the first contest each prime between $\max(P,z_0/2)$ and $z_0$ gives at least $N/(2Z)$ distinct missing divisors relative to $\Psi(N,z_0)$, by its multiples through $N$. These primes exceed $\sqrt N$ and each multiplier is smaller than the prime. In the second contest each such prime costs at least $1/Z$ from the upper bound for the log reciprocal sum. Comparison with the candidate shows that there can be only $O(\sqrt Z)$ such primes. The prime number theorem forces $P\ge z_0/2$, and $\theta(z_0)-\theta(P)=O(\sqrt Z\log Z)$. RH now gives (2).

**Missing powers.** For either winner every $r_p=p^{e_p+1}$ with $p\le P$ exceeds $\sqrt N$. For the weighted problem, if $r_p\le\sqrt N$, multiply by $p$ and divide by $P$. The gain factor from $p$ is
$$
 \frac{1-1/(p r_p)}{1-1/r_p}\ge1+\frac1{2r_p}.
$$
Losing one $P$ costs a factor at most $1+1/P$, strictly smaller. This contradicts optimality.

For the unweighted problem the same operation loses at most $\lfloor N/P\rfloor=o(\sqrt N)$ divisors. It gains all $r_p b$ with $b\le\sqrt N$ squarefree and coprime to $p$, since all primes up to $\sqrt N$ are represented and $P>\sqrt N$. There are $\gg\sqrt N$ such $b$ uniformly in $p$. For instance the squarefree density is $6/\pi^2>1/2$, by summing $\sum_{d\le\sqrt X}\mu(d)\lfloor X/d^2\rfloor$ through $X$, and at most half the integers are divisible by $p$. Again there is a contradiction.

## 3. Why the scores agree

Take either ordered winner $m$. Its first forbidden powers $r_p$ for $p\le P$ and its missing primes $p>P$ all exceed $\sqrt N$. No two can divide the same integer up to $N$. This is the reason for the upper limit on $N$ in the proof. We have the exact identity
$$
 \tau_N(m)=N-\sum_{p\le P}\lfloor N/r_p\rfloor
              -\sum_{P<p\le N}\lfloor N/p\rfloor .
$$
For the first sum,
$$
 -\sum_{p\le P}\lfloor N/r_p\rfloor
   =N\sum_{p\le P}\log(1-1/r_p)+O(\sqrt N).
$$
For $p\le\sqrt N$ the rounding error and $N/r_p^2$ are each at most 1 per prime. For $p>\sqrt N$ the floors vanish and $N\sum_{p>\sqrt N}p^{-2}=O(\sqrt N)$.

For the second sum, (3) of [the analytic appendix](a-local-formula-for-smooth-numbers.md#2-a-prime-discrepancy-and-its-convolution-with-the-floor) gives
$$
 \tau_N(m)= B(N,P)+N\left(\sum_{p\le P}\log(1-1/r_p)-D_P(1)\right)
             +O_\epsilon(N^{1/2+\epsilon}).
$$
Here $D_P(1)$ is the limit of the prime reciprocal sum above $P$ minus its logarithmic integral. It satisfies
$$
 -D_P(1)=\log\prod_{p\le P}(1-1/p)^{-1}
      -\gamma_E-\log\log P+O(1/P).
$$
Indeed subtract $I_P(s)=\int_P^\infty t^{-s}dt/\log t$ from the logarithm of the Euler product and let real $s\downarrow1$. Use $\log\zeta(s)=-\log(s-1)+o(1)$ and $I_P(s)=-\gamma_E-\log((s-1)\log P)+o(1)$, the standard exponential integral expansion, also obtained by integrating by parts in $\Gamma'(1)=-\gamma_E$. The omitted higher powers above $P$ cost $O(\sum_{n>P}n^{-2})$.

Finally
$$
 B(N,P)-B(N,Z)=N(\log\log P-\log\log Z)+O(|P-Z|/\log Z)
$$
by the floor in the integral. By (2) this error is $O_\delta(\sqrt N)$, as is $N/P$. We have proved the **same identity for either ordered winner**,
$$
 \frac{\tau_N(m)-B(N,Z)}N=
 \log\left(\frac{\sigma(m)/m}{e^{\gamma_E}\log Z}\right)
     +O_{\delta,\epsilon}(N^{-1/2+\epsilon}).
$$
Using the unweighted winner bounds the left side of (1) from above. Using the weighted winner bounds it from below. This proves (1) and the two statements about transferring a winner. No classification of superabundant or colossally abundant numbers was required.

## 4. How large must a uniform random check be?

Let $a\in(1-\log 2,1)$ be a fixed target miss probability. In particular $a=1/2$ is allowed. Put $u=\exp(1-a)\in(1,2)$. Define $X_a(Z)$ as the least integer such that $F(N,Z)/N\le a$ for **every** integer $N\ge X_a(Z)$. This avoids assuming the discrete proportion decreases at every step. The discrepancy is nonzero, fixed before drawing the divisor, and at most $\exp Z$ in absolute value.

For real $x$ near $Z^u$, define
$$
 H_Z(x)=\frac1x\int_Z^x \lfloor x/t\rfloor\frac{dt}{\log t}.
$$
Let $x_0$ solve $H_Z(x_0)=1-a$, and let $x_1$ solve
$$
 H_Z(x_1)=1-a+\log\left(\frac{G(Z)}{e^{\gamma_E}\log Z}\right).
$$
Use the solutions with $\log x_i/\log Z\to u$. The following two precisions follow from (1) and [the wave law, §4](the-waves-in-a-damaged-remainder-clock.md#4-changing-the-question-from-time-to-reliability):
$$
 \begin{split}
 X_a(Z)&=x_1+O_{a,\epsilon}(x_1^{1/2+\epsilon}),\\
 \frac{X_a(Z)}{x_0}
 &=1-\frac{u}{\sqrt Z}
      \left(2\sqrt2-2-W(Z)+o(1)\right),\\
 x_0&\sim e^{1-\gamma_E} Z^u.
 \end{split} \tag{3}
$$
One must keep $x_0$ itself in the second formula. Its equivalent on the third line has a much larger possible error. At $a=1/2$ this refines the leading exponent $\sqrt e$ in the uniform test of [Grigoriev and Tenenbaum, Theorems 1.2 and 2.2](https://tenenb.perso.math.cnrs.fr/PPP/multiplication.pdf#page=2), for the envelope over all discrepancies in a given size budget.

**Proof.** If $\log x/\log Z$ stays in a compact subset of $(1,2)$, the change of variables $v=x/t$ gives
$$
 H_Z(x)=\log\frac{\log x}{\log Z}-
 \int_1^{x/Z}\frac{\{v\}}{v^2\log(x/v)}\,dv
 =\log\frac{\log x}{\log Z}
     -\frac{1-\gamma_E+o(1)}{\log x}.
$$
Use dominated convergence after multiplying the integral by $\log x$. Differentiating the lower-order integral in $\log x$ gives a boundary term $O(Z/(x\log Z))$ and an interior term $O(1/\log^2 Z)$. Thus $H_Z$ is locally absolutely continuous and strictly increasing there, with derivative in $\log x$ equal to $(1+o(1))/\log x$ almost everywhere. This proves existence and local uniqueness of $x_0$ and its equivalent.

Combine (1) with (6) of the wave law at $N=\lfloor Z^u\rfloor$, where $\rho(u-1)=1$. It gives
$$
 \log\left(\frac{G(Z)}{e^{\gamma_E}\log Z}\right)
 =-\frac{2\sqrt2-2-W(Z)+o(1)}{\sqrt Z\log Z}.
$$
Consequently $x_1$ exists and the derivative gives the stated relative shift of $x_1$ from $x_0$. Near $x_1$, (1) brackets the last failure of the bound $F(N,Z)/N\le a$ within $O_{a,\epsilon}(x_1^{1/2+\epsilon})$ of $x_1$. More explicitly, use (1) with a smaller positive error exponent. On $[x_1/2,2x_1]$ the derivative lower bound makes the main change at distance $x_1^{1/2+\epsilon}$ dominate that error on both sides. Beyond $2x_1$ with $N\le Z^{u+\eta}$ and $u+\eta<2$, the derivative bound still applies. Choose $\epsilon$ sufficiently small compared with $u-1$ to transfer the relative shift to $X_a$.

For completeness, no new failures occur beyond $Z^{u+\eta}$ for large $Z$. The ordered supports of all eligible integers have last prime at most $2Z$ by $\theta(P)\le Z$ and the prime number theorem. We can order them before bounding their scores. Thus $F(N,Z)\le\Psi(N,2Z)$. On every compact interval $u+\eta\le\log N/\log Z\le A$ the Dickman limit bounds the proportion strictly below $a$ for large $Z$. For larger exponents use
$$
 \Psi(N,2Z)\log N
 \le N\sum_{p\le2Z}\frac{\log p}{p-1}
      +\sum_{d\le N}\log(N/d)\ll N\log Z.
$$
To see it, split $\log N=\log d+\log(N/d)$ on smooth $d$ and count their prime powers by all multiples. Taking $A$ large proves the global statement.

**What this adds to the question about technology.** This is a limit on an elementary way to spot errors in exact arithmetic. It describes a particular choice of random measurement. When a period table can be chosen in advance, uniform sampling wastes many queries on divisors of other available periods. [The finite comparison](which-remainder-to-check.md) measures that cost and gives a different design. Neither the technology nor the proof requires storing a list of zeta zeros to run a check.
