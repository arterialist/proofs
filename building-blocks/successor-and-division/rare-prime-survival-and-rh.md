# Counting farther and letting fewer primes survive

**16 December 2026 · Research draft.** The Riemann hypothesis (RH) is a proved input. See [Sutherland’s checks of the Alpöge–Claude proof](https://math.mit.edu/~drew/shortgrh/) and [the separate OpenAI verification](https://math.mit.edu/~drew/erh/). The converse clarifies what the theorem means for these counts. The finite experiment uses ordinary primes, multiplication, addition and a random decision for each prime. Its inspiration is the [original question](../../ORIGINAL_IDEA.md) about the new possibilities introduced by each step of counting. The deductions below have not been independently refereed or formalized.

## 1. Two operations, two limits

For an integer $m\ge2$, independently keep prime $p$ with probability $1-p^{-1/m}$. Count 1 and all integers built entirely from the primes kept. Write $N_m(x)$ for their number up to $x$ and set
$$
D_m(x)=N_m(x)-2N_m(x/2).
$$
In words, count survivors in the second half and subtract those in the first. One decision affects every multiple of the prime, however far out that multiple lies. Use the **same decisions** for every count being compared. Variance and covariance always refer to those decisions.

Let $\alpha=1-1/m$. Here is a number defined by a finite experiment,
$$
\mathcal V_m(X)=\frac{m}{\log 2}\int_X^{2X}
  \frac{\operatorname{Var}D_m(x)}{x^\alpha}\frac{dx}{x}.
$$
For integer $X$ the integral is a finite sum. Each variance at $n=X,\ldots,2X-1$ gets weight $m(n^{-\alpha}-(n+1)^{-\alpha})/(\alpha\log 2)$. No zeta values are needed.

**Theorem 1.** For $X$ real or integral the joint limit exists and equals one.
$$
\boxed{\lim_{\substack{m\to\infty\\X\to\infty}}\mathcal V_m(X)=1.}
\tag{1}
$$
The two variables tend to infinity independently. No relation between their rates is imposed. In particular even the existence of **some** uniform upper bound for all sufficiently large $m,X$ is equivalent to RH. Taking $m\to\infty$ first and then $X\to\infty$ always gives 1.

For $r,l>0$ fixed, let $\mathcal V_m(X;r,l)$ use $\operatorname{Cov}(D_m(rx),D_m(lx))$ in the same formula. For every fixed $B>0$,
$$
\boxed{
\mathcal V_m(X;r,l)=(2\min(r,l)-\max(r,l))_+
+O_{r,l,B}\big(m^{-1}+(\log X)^{-B}\big).}
\tag{2}
$$
Here $u_+=\max(u,0)$. In particular the normalized covariance vanishes in the joint limit for scales differing by a factor of two or more. This is the covariance of $B(r)-2B(r/2)$ for a standard Brownian motion $B$. A covariance formula alone does not imply a Gaussian limit. Section 7 gives a regime with a Poisson limit.

**What the limits ask.** If the survival probability goes to zero at a fixed horizon, the first change is almost entirely attributable to individual primes and all their powers. The large-count limit of this first variation needs only the prime number theorem. Going arbitrarily far out while reducing survival lets many-prime products enter. RH says this cannot leave any extra variance on the scale of (1). The calculation below identifies the part that could escape the fixed-horizon picture.

## 2. The elementary direction and the converse

Write $\kappa=1/m$, $q_p=p^{-\kappa}$, $c=\alpha/2$, $w(n)=\prod_{p\mid n}(1-q_p)$, $G(x)=\sum_{n\le x}w(n)$ and $W(x)=G(x)-2G(x/2)=\mathbb E D_m(x)$. Empty products are 1. All counts are zero for $x<1$.

For fixed $x\ge2$ let
$$
L_p(x)=\#\{j\ge1:p^j\le x\}-2\#\{j\ge1:p^j\le x/2\}.
$$
At $\kappa=0$ all primes are absent. The outcome with only $p$ present changes the imbalance by $L_p(x)$ and has probability $\kappa\log p+O_x(\kappa^2)$. Two or more primes survive with probability $O_x(\kappa^2)$. Thus
$$
\lim_{m\to\infty}m\operatorname{Var}D_m(x)
=\sum_{p\le x}(\log p)L_p(x)^2=x+o(x)\quad(x\to\infty).
$$
Indeed $L_p(x)^2=1$ for $\sqrt x<p\le x$. The smaller primes cost $O(\sqrt x\log^3 x)$, and the prime number theorem gives the main term. Convergence in $m$ is uniform on each bounded window. Integration gives the stated iterated limit and the upper bound 1 for the joint lower limit.

For the converse, fix **one** prime $p$ and force it present. Let $W^{(p)}$ be the mean imbalance with that decision fixed. Forcing it absent instead changes the mean by $-W^{(p)}(x/p)$, by dividing surviving multiples by $p$. Consequently
$$
\operatorname{Var}D_m(x)\ \ge q_p(1-q_p)\,W^{(p)}(x/p)^2,\qquad
W(x)=W^{(p)}(x)-q_p W^{(p)}(x/p).
\tag{3}
$$
If for fixed $m$ the quantities $\mathcal V_m(2^j)$ are bounded in $j$, then with $p=2$ the integrals of $|W(x)|^2x^{-\alpha}$ against $dx/x$ over all dyadic windows are bounded. Cauchy–Schwarz and a geometric sum make the Mellin integral of $W$ holomorphic for $\Re s>c$. But for $\Re s>1$ that transform is
$$
F_\kappa(s)=\frac{1-2^{1-s}}s\frac{\zeta(s)}{\zeta(s+\kappa)}.
\tag{4}
$$
This follows from $w(n)=\sum_{d\mid n}\mu(d)d^{-\kappa}$. For the converse, suppose for contradiction that there were a nontrivial zero $\rho$ with $\Re\rho>1/2$. For **every sufficiently large** $m$, the point $\rho-\kappa$ is to the right of $c$ and is a pole in (4). Isolation of the fixed zero excludes cancellation by $\zeta(\rho-\kappa)$, and the other numerator factor cannot vanish there. Therefore for each such $m$ even the dyadic windows are unbounded. Taking a diagonal sequence proves the infinite upper limit.

## 3. Which products contribute to the variance

Let $X_p$ be the indicator of deleting $p$. Center the prime choices by $q_p-X_p$. The convolution in [the independent deletion theorem](random-prime-deletion-exponents.md) gives
$$
D_m(x)=\sum_{n\le x}Y(n)W(x/n),\qquad
Y(n)=\prod_{p^j\parallel n}(q_p-X_p)q_p^{j-1}.
$$
For completeness the local generating series for $Y$ is $(1-X_p z)/(1-q_p z)$. Multiplying it by the local series $(1-q_p z)/(1-z)$ for $w$ gives exactly the surviving-integer indicator series. Products of centered choices on distinct squarefree supports are orthogonal, since some prime occurs only once.

Set $f_\kappa(u)=e^{-cu}W(e^u)$, extended by zero on $u<0$. Write $a(d)=\mu(d)^2w(d)$ and $h\mid d^\infty$ when every prime of $h$ divides $d$. Put
$$
R_d f(u)=\sum_{h\mid d^\infty} h^{-(1-c)} f(u-\log h),\qquad
f_r(u)=r^c f_\kappa(u+\log r).
$$
Grouping the terms $n=dh$ with $\operatorname{rad}(n)=d$ and using $2c+\kappa=1$ gives the exact formula
$$
e^{-\alpha t}\operatorname{Cov}(D_m(re^t),D_m(le^t))=
\sum_{d>1}\frac{a(d)}{d}
 R_df_r(t-\log d)\,R_df_l(t-\log d).
\tag{5}
$$
The mean is precisely the missing $d=1$ term. The expression is finite for fixed $t$. For $r=l=1$ every summand is nonnegative.

## 4. A uniform estimate for squarefree supports

The required elementary averaging on the logarithmic scale follows from the classical quantitative prime number theorem in the form $\sum_{d\le y}\mu(d)\ll_A y/\log^A(2y)$ for each $A>0$. See, for instance, [Lee and Leong](https://arxiv.org/abs/2208.06141). Here no RH is used. Uniformly for $0<\kappa\le1/2$, $y\ge2$ and any fixed $B>0$,
$$
\sum_{1<d\le y} a(d)
=\kappa y\left(1+O_B\left(\kappa+\log^{-B}(2y)\right)\right).
\tag{6}
$$

First prove $G(y)-1=y/\zeta(1+\kappa)+O_B(\kappa y\log^{-B}(2y))$. Subtract the identity $\sum_{d\le y}\mu(d)\lfloor y/d\rfloor=1$ and use
$$
(d^{-\kappa}-1)/\kappa=-\int_0^1(\log d)d^{-u\kappa}\,du.
$$
Uniformly in $v\in[0,1/2]$, partial summation gives
$\sum_{d\le z}\mu(d)(\log d)d^{-v}\ll_A z/\log^A(2z)$, using a sufficiently large power in the prime number theorem. The sum with one additional factor $d^{-1}$ over $d>Z$ is $O_A(\log^{-A}(2Z))$ by the same reasoning. Split the floor sum at $Z=y/\log^{B+3}(2y)$ for large $y$. Up to $Z$, replacing the floors by $y/d$ costs $O(Z\log y)$ after division by $\kappa$. Above $Z$ sum first over the cofactor $j\le y/Z$, applying the partial-sum bound on $(Z,y/j]$. The cost is $O_A(y(1+\log(y/Z))/\log^A(2Z))$. This proves the formula, since the difference of the two infinite main-term series is $1/\zeta(1+\kappa)-0$.

In particular $G(y)\le1+C\kappa y$. To discard nonsquarefree terms, group by an exact prime power $p^j\parallel n$, $j\ge2$. Their total weight is at most
$$
\sum_{j\ge2,\ p^j\le y}\kappa\log p\,G(y/p^j)
\ll\kappa\sqrt y\log^2(2y)+\kappa^2 y.
$$
The simple pole of $\zeta$ at one now gives (6).

Let $\nu=\sum_{d>1}a(d)d^{-1}\delta_{\log d}$. For any interval $I=(z,z+H]$ of fixed length $H>0$,
$$
\nu(I)\ll_H\kappa,\qquad
\frac{\nu(I)}{\kappa}=H+O_{H,B}(\kappa+z^{-B})\quad (z\ge1).
\tag{7}
$$
These follow by partial summation, including the subtraction of $d=1$. If $b>1$ is squarefree, restricting to $b\mid d$ gives
$$
\nu_b(I)\le\frac{a(b)}{b}
\left(\mathbf 1_{\log b\in I}+C_H\kappa\right).
\tag{8}
$$
Indeed write $d=be$, use multiplicativity on the coprime factors, and drop the coprimality restriction on $e$.

**Unconditional lower limit.** Take $T=\log X$, $H=\log 2$ in (5) with $r=l=1$. In each summand retain just the part of the time integral where $0\le u=t-\log d\le L$ for a fixed $L>0$. Restrict to $d$ having no prime factor $\le e^L$. Then $R_df_\kappa(u)=f_\kappa(u)$ there. For each such $u$, the interval for $\log d$ is $(T-u,T+H-u]$ up to endpoints of measure zero. Its mass after division by $\kappa$ tends uniformly to $H$ by (7). Removing the finitely many small prime factors costs $o(1)$ by (8), since for large $T$ none of their single atoms lie there. On $[0,L]$, $f_\kappa$ tends in $L^2$ to
$$
f_0(u)=e^{-u/2}\left(\mathbf 1_{u\ge0}-2\mathbf 1_{u\ge\log2}\right).
$$
Hence the joint lower limit is at least $\int_0^L f_0^2=1-e^{-L}$. Send $L$ to infinity. This proves the lower limit without using RH.

## 5. The one place RH enters

By RH the [two-halves energy calculation](two-halves-and-the-riemann-hypothesis.md), including its contour shift, gives
$$
\|f_\kappa\|_2^2=
\int_0^\infty\left(\frac{\sin(2\pi x)-2\sin(\pi x)}{\pi}\right)^2\frac{dx}{x^{1+\alpha}}
=1+O(\kappa).
\tag{9}
$$
Indeed on the Mellin line $\Re s=c$, the two zeta arguments $1-s$ and $s+\kappa$ are conjugate, so the modulus of their ratio cancels. The pole exclusion to the **right** of that line is what justifies moving the transform there. Boundary moduli alone would miss the obstruction in (3).

We need a uniform tail estimate. Put $b=c+1/2=1-\kappa/2$. Direct integration gives
$$
\langle f_\kappa,f_0\rangle
=2(1-2^{-b})/b-F_\kappa(b)=1+O(\kappa),
$$
since $W(x)=1$ on $[1,2)$, and the two simple poles at one in the ratio in (4) give $F_\kappa(b)=O(\kappa)$ as $\kappa\to0$. With (9) and $\|f_0\|^2=1$ this proves
$$
\|f_\kappa-f_0\|^2=O(\kappa),\qquad
\int_L^\infty f_\kappa(u)^2du\ll \kappa+e^{-L}\quad(L\ge0).
\tag{10}
$$
The same tail bound holds for $f_r$ with a constant depending on $r$.

## 6. The uniform covariance calculation

Integrate (5) over $[T,T+H]$ and divide by $\kappa H$. First use the $h=1$ term in both copies of $R_d$. This gives
$$
\frac1{\kappa H}\int_{\mathbb R}f_r(u)f_l(u)
\,\nu((T-u,T+H-u])\,du
=\langle f_r,f_l\rangle+O_{r,l,H,B}(\kappa+T^{-B}).
$$
For $u\le T/2$ use (7). For the rest use (10), the first bound of (7) and Cauchy–Schwarz. The inner product can be evaluated with the sine kernel exactly as in (9), because the Mellin multiplier for dilation is common to both transforms. For the undifferenced sines it is
$$
K_\alpha(r,l)=
\frac{(2\pi)^\alpha}{4\pi\Gamma(1+\alpha)\sin(\pi\alpha/2)}
\big((r+l)^\alpha-|r-l|^\alpha\big).
$$
Apply $U(r)\mapsto U(r)-2U(r/2)$ in both variables. Since $K_1(r,l)=\min(r,l)$ and $K_\alpha$ is differentiable in $\alpha$ near 1 for fixed positive arguments, the result is
$$
3\min(r,l)-\min(2r,l)-\min(r,2l)+O_{r,l}(\kappa)
=(2\min(r,l)-\max(r,l))_+ +O_{r,l}(\kappa).
$$

**All higher prime powers in the filters.** Expand the two copies of $R_d$ using indices $h,j\ge1$ with $hj>1$. Now $d$ is restricted to multiples of $b=\operatorname{rad}(hj)>1$. The factors of $(hj)^{-(1-c)}$ are bounded by $(hj)^{-1/2}$. After the change $u=t-\log d$ the remaining integrand is $f_r(u-\log h)f_l(u-\log j)$ against the restricted interval mass in (8), divided by $\kappa H$.

We record the summability needed here. For $\eta=1/8$,
$$
\sum_{hj>1}\frac{a(b)}{\kappa b\sqrt{hj}}\,(bhj)^\eta\ll 1.
\tag{11}
$$
Before division by $\kappa$, include $h=j=1$ in an Euler product. The excess over 1 in each local factor is
$$
(1-p^{-\kappa})p^{\eta-1}
\big((1-p^{\eta-1/2})^{-2}-1\big)
\ll \kappa(\log p)\,p^{-3/2+2\eta}.
$$
Summing and removing the initial term proves (11).

The $C_H\kappa$ part of (8) therefore costs $O_{r,l,H}(\kappa)$ by Cauchy–Schwarz and (9). For the atom at $b$, terms with $bhj>e^{T/2}$ cost $O_{r,l,H}(e^{-\eta T/2})$ by (11). Otherwise the atom requires $u\ge T-\log b$, so both translated arguments are at least $T/2$. By (10) the product integral is $O_{r,l}(\kappa+e^{-T/2})$. Summing by (11) finishes (2) and hence (1). The proof works for any fixed $H>0$ with normalization $1/(\kappa H)$.

The reverse iterated limit also exists. For fixed $\kappa$ each restricted translated interval mass in (8) has a limit as its left endpoint goes to infinity. Indeed $a(d)\mathbf 1_{b\mid d}$ has an ordinary mean by first imposing the conditions up to a prime cutoff, using periodicity, and then bounding the omitted mean error by $\sum_{p>P}(p^{-2}+p^{-1-\kappa})$. Partial summation gives the interval limit. Dominated convergence in the calculation above, using (9) and (11), proves existence for fixed $m$. Taking $m\to\infty$ then gives (2).

## 7. What the limiting covariance does and does not imply

The first derivative in the survival parameter sees precisely the prime powers. In fact $\partial_\kappa w(n)|_{\kappa=0}=\Lambda(n)$ for $n>1$. This is the amount by which the log of the least common multiple of $1,\ldots,n$ jumps. Multiplication changes one decision into an entire family of correlated outcomes. The orthogonality in (5) sorts the effects by distinct prime sets, with the filters recording all their repeated factors.

Here are three distributional checks. They use the prime number theorem and independence, without RH. Fix finitely many positive scales $r$ and take $x,m\to\infty$. For a standard rate-one Poisson process $P$ and a standard Brownian motion $B$,

* If $x/m\to\lambda\in(0,\infty)$, the vector $N_m(rx)-1$ tends in law to $P(\lambda r)$.
* If $x/m\to0$, with probability tending to one the only survivor up to the largest cutoff is 1.
* If $x/m\to\infty$ and $m/(\sqrt{x}\log^2 x)\to\infty$, then $(N_m(rx)-\mathbb E N_m(rx))/\sqrt{x/m}$ tends in law to $B(r)$.

To see this, the expected number of surviving composite integers up to $C x$ is at most
$$
O_C\big(\kappa\sqrt x\log^2 x+\kappa^2 x\log^2 x\big).
$$
Prime powers of exponent at least two account for the first bound. An integer with two distinct prime factors needs both to survive. This gives the second bound. The sum tends to zero in all three stated regimes. Surviving primes in disjoint intervals are independent and the largest survival probability is at most $\kappa\log(Cx)=o(1)$. On $(ax,bx]$ with $0\le a<b$ their mean and variance are asymptotic to $(b-a)x/m$ by the prime number theorem. For the Poisson limit multiply the Bernoulli generating functions and expand their logarithms. For the normal limit use the bounded-summand central limit theorem on the independent disjoint increments. The difference of halves follows by linear combination. These limits concern finite-dimensional distributions only.

The same covariance in (2) thus accommodates quite different distributions. In the second regime a rare success can carry a substantial second moment while almost every individual count is trivial. This is why a claim of independent Gaussian prime noise would go beyond the theorem.

## 8. Numerical checks

The [window calculation](../../certificates/prime-birth/rare_survival_covariance.py) follows changes of the centered product expansion at every integer event. Its coefficients are obtained directly from the prime indicators, independently of the filtered formula (5). All prime patterns up to 16 are compared with literal enumeration. In the larger test no random sample is used. Values are floating point.

Run `python3 certificates/prime-birth/rare_survival_covariance.py --bits 18`. For $X=2^{18}$ the integrated covariances are

| $m$ | $(1,1)$ | $(1,3/2)$ | $(1,2)$ |
|---:|---:|---:|---:|
| 2 | 0.694371 | 0.220768 | −0.049745 |
| 5 | 0.843645 | 0.387841 | 0.029252 |
| 20 | 0.958947 | 0.476300 | 0.025209 |
| 100 | 0.993495 | 0.497611 | 0.008872 |
| 1,000 | 1.001715 | 0.502313 | 0.003764 |
| 10,000 | 1.002549 | 0.502783 | 0.003221 |
| Joint limit | 1 | 0.5 | 0 |

The last row is a joint limit. The preceding rows hold $X$ fixed. No finite collection of these comparisons can establish RH.

[Deterministic energy and its proof](two-halves-and-the-riemann-hypothesis.md) · [Independent deletions](random-prime-deletion-exponents.md) · [Fixed-parameter covariance](random-prime-deletion-covariance.md)
