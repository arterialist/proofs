# Four design costs and the prime count

**17 December 2026 · Research draft.** The mean-square argument uses [RH as proved externally](https://math.mit.edu/~drew/shortgrh/). The Brownian correction for finite sizes is a heuristic. The [test protocol](../../certificates/prime-birth/interaction-protocol.md) separates data used in development from two larger ranges. No independent review or priority claimed.

## 1. Four readings of a price difference

At each ceiling $N$, find the fewest installed dials that preserve all the signals obtainable with at most $h-k$ readings per term. Here $h$ is the number of independent prime directions. Do the design twice. First keep all the dials that added new information when they arrived. Then allow replacements. Let $\Delta_k(N)$ be the number of dials saved by this freedom. These are the two [optimal sizes derived here](the-price-of-leaving-out-more-readings.md), subtracted in that order.

Suppose only the difference survives. We lose the lists of periods, both original sizes and every individual frequency. What can we recover? There is a way to estimate the fluctuation
$$
 A(x)=\frac{\psi(x)-x}{\sqrt x},\qquad
 \psi(x)=\log\operatorname{lcm}(1,\ldots,\lfloor x\rfloor).
$$
The readings use ceilings near $x^2/2,x^2,2x^2$. There are two readings at the middle ceiling. Asymptotically even one difference has information about the fluctuation. The four-reading version gives another route and a more accurate finite experiment.

To specify the limiting formula put $k\ge1$ fixed, $x$ real and sufficiently large. Let $a=a_k(x)$ be the root near $\sqrt k$ of
$$
 a^2\log(x/a)=k\log(xa).
$$
For $k=1$ take $a=1$. Set $z=x/a$, $w=xa$, $C_k(x)=k\operatorname{li}(z)+\operatorname{li}(w)-\operatorname{li}(x)$ with $\operatorname{li}(x)=\operatorname{Ei}(\log x)$, and
$$
 Z_k(x)=\frac{\log x}{\sqrt x}\big(\Delta_k(\lfloor x^2\rfloor)-C_k(x)\big)
   -\left(1-2k+k^{3/4}-k^{1/4}\right).
$$
For functions of $x$ write $f\simeq g$ if $X^{-1}\int_X^{2X}|f(x)-g(x)|^2\,dx\to0$. This permits exceptional sizes. Put
$$
 B_k f(x)=k^{3/4}f(x/\sqrt k)+k^{1/4}f(x\sqrt k).
$$

**Proposed reconstruction.**
$$
 Z_k\simeq (B_k-I)A,\qquad
 \boxed{ A\simeq \frac{Z_k+B_k Z_k-Z_{k^2}}{2k}. } \tag{1}
$$
In the box, $k=2$ uses the four readings above. The second formula follows from the first since $B_k^2=B_{k^2}+2kI$ and fixed changes of scale preserve $\simeq$. In the limiting normalization, four measurement errors each bounded by $\eta$ change the reconstructed value by at most $(2+k^{3/4}+k^{1/4})\eta/(2k)$.

This is a question about information, with no speed claim. The exact price simulator uses a prime table to avoid enumerating astronomically many subsets of periods. It computes $\psi$ separately for the score. The reconstruction receives the size and the price differences alone.

## 2. An exact maximum becomes a smooth minimum

Fix $k$. With $N=\lfloor x^2\rfloor$ use $q_k,t,G,R,u_p,a_p,\mu_j$ as in [the design theorem](the-price-of-leaving-out-more-readings.md#2-forced-pairs). Note that $\pi(\sqrt N)=\pi(x)$. For large $x$ equations (2)–(4) there give
$$
 \Delta_k(N)=k\pi(t)-\sum a_p-\sum \mu_j+|R|-B,
$$
where $B$ is the maximum shortage, including the option of zero. **The count of compulsory gap products cancels exactly.** By RH $q_k-x\ll_k\sqrt x\log^2 x$, and $x-t$ has the same bound. This uses the prime count estimate $\pi(v)=\operatorname{li}(v)+O(\sqrt v\log v)$ on the two endpoints.

Define for $N^{1/3}\le y\le t$
$$
 J(y)=\#\{p<y:u_p\ge y\}.
$$
Subtracting an individual shortage from the formula before maximization gives
$$
 k\pi(y^-)+\pi(N/y)-\pi(x)-kJ(y)
       -\sum_{u_p<y}a_p-\sum\mu_j. \tag{2}
$$
Indeed the missing primes $R$ are all eligible in the supply before their removal, and
$\#\{p:u_p\ge y\}=\pi(t)-\pi(y^-)+J(y)$. Taking $y=t$ changes the zero-shortage option by $O_k(1)$ at most, since at most one $u_p=t$ and $0\le N/t-q_k<q_k/t=O(1)$. We can therefore take the minimum in (2) with this error.

Here are bounds on the exceptional terms, uniform in $y$.

* There are $O_k(\log^3 x)$ automatic links. Each arises from a power of exponent at least two in $(t,x]$, with a bounded number of partners. The spacing at each such exponent is $\gg\sqrt x$ there.
* Each participant in a paired link satisfies $\sqrt t<u_p\le N/(q_1\sqrt t)\le x/\sqrt t$. That interval has length $O_k(\log^2 x)$. Thus $\sum\mu_j\ll_k\log^2 x$.
* Each square in $[y,t]$ of a prime contributes to $J(y)$ since $y>\sqrt t$. Any further base is at most $t^{1/3}$. Hence $J(y)=\pi(\sqrt x)-\pi(\sqrt y)+O_k(x^{1/3})$, using $\sqrt x-\sqrt t\ll_k\log^2 x$. Also $\pi(N/y)$ differs from $\pi(x^2/y)$ by at most one.

It follows pointwise that
$$
 \Delta_k(N)=\min_{N^{1/3}\le y\le t} F_x(y)+O_k(x^{1/3}),
 \qquad
 F_x(y)=k\pi(y)+\pi(x^2/y)-\pi(x)-k\big(\pi(\sqrt x)-\pi(\sqrt y)\big). \tag{3}
$$
An infimum can be used at discontinuities. The rounded values are from a finite set.

The minimum occurs with $y\ge c_k x$ for a sufficiently small positive $c_k$, by comparing $\pi(x^2/y)-\pi(x)$ with the value at $t$ using the prime number theorem. On $[c_k x,x]$ use
$$
 f_x(y)=k\operatorname{li}(y)+\operatorname{li}(x^2/y)-\operatorname{li}(x).
$$
Its second derivative is
$$
 -\frac{k}{y\log^2 y}
 +\frac{x^2}{y^3}\left(\frac2{\log(x^2/y)}-\frac1{\log^2(x^2/y)}\right)
 \asymp_k\frac1{x\log x}.
$$
The derivative vanishes at the root $z$ in §1, with $z/x\to1/\sqrt k$. This follows directly from the derivative equation and the positive second derivative, taking $c_k$ small enough. Moreover $F_x(y)=f_x(y)+O_k(\sqrt x\log x)$ by RH. Compare with $y=z$ for $k>1$, or $y=t$ for $k=1$. In the latter case $z=x$ and $f_x(t)-f_x(z)\ll\log^3 x$. Quadratic growth now puts every minimizer within $O_k(x^{3/4}\log x)$ of $z$.

## 3. Bounding the effect of choosing the minimum

We describe the analytic input so a mean-square assertion is kept separate from any assumption on random primes. Write $D(v)=\pi(v)-\operatorname{li}(v)$ and $H=X^{4/5}$. On any fixed interval $v\asymp X$,
$$
 \frac1X\int_{v\asymp X}
 \sup_{|h|\le H}|D(v+h)-D(v)|^2\,dv\ll H\log^3 X . \tag{4}
$$
Constants may depend on the fixed comparison factors. Here and below the integration interval is bounded away from zero on the scale $X$.

For $\psi(v)-v$ the [short-interval estimate (4)](many-arithmetics-with-one-count.md#3-the-prime-input) gives a mean square $O(j\log^3 X)$ at every length $1\le j\le 2H$. Subdivide a displacement to the right with integer length into dyadic blocks, at most one of each length $j=2^b$, with endpoints on the translated grid $v+j\mathbb Z$. By Cauchy–Schwarz the square of its sum is bounded by $O(\log X)$ times the sum of squares of **all** candidate blocks. There are $O(H/j)$ at each of $O(\log X)$ lengths. The mean of the maximum square is therefore $O(H\log^5 X)$. The same argument works to the left, and fractions of a unit cost $O(\log X)$ in absolute value. Higher powers contribute at most $O((1+H/\sqrt X)\log^2 X)$ by spacing, so the same bound holds with $\theta$ in place of $\psi$. Partial summation against $1/\log v$ using the local increments of $\theta(v)-v$ proves (4).

Write $w=x^2/z$. Both $x\mapsto z$ and $x\mapsto w$ have derivatives bounded above and below by positive constants for large $x$. Indeed implicit differentiation gives $x a_k'(x)=O_k(1/\log^2 x)$. All arguments $y,x^2/y$ in the minimizing window differ from $z,w$ by at most $H$ on $X\le x\le2X$ for large $X$. By (4) and change of variables, the supremum of the changes of the two discrepancies has root mean square $O_k(\sqrt H\log^{3/2}X)$. The change at $\sqrt y$ is bounded even pointwise by $O_k(1+H/\sqrt X)$. These are $o(\sqrt X/\log X)$. Use the nonnegativity of $f_x(y)-f_x(z)$ for the lower bound and the same comparison points as in §2 for the upper bound. Thus
$$
 \frac{\log x}{\sqrt x}(\Delta_k(N)-C_k(x))
 \simeq \frac{\log x}{\sqrt x}\left(
 kD(z)+D(w)-D(x)-k\big(\pi(\sqrt x)-\pi(\sqrt z)\big)\right). \tag{5}
$$
At a fixed finite scale, the discarded change from optimizing can be larger than the wave one wants to measure. Section 6 tests this effect.


## 4. A scale change in the prime error

We justify changing $z,w$ to $x/\sqrt k,x\sqrt k$ **inside the normalized fluctuations only**. Making the same change in $C_k$ could swamp the answer.

On intervals $[X,2X]$ the normalized error $A$ has bounded mean square and is approximated there, in the following sense, by finite sums of the waves of the nontrivial zeros $\rho=1/2+i\gamma$, with multiplicity.
$$
 \lim_{T\to\infty}\limsup_{X\to\infty}\frac1X\int_X^{2X}
 \left|A(v)+\sum_{|\gamma|\le T}v^{i\gamma}/\rho\right|^2\,dv=0. \tag{6}
$$
Use the [truncated explicit formula and count per unit interval](many-arithmetics-with-one-count.md#3-the-prime-input) at a common height comparable to $X$. The remainder after normalization tends uniformly to zero. Majorize the integral by a nonnegative smooth weight in $v/X$ compactly supported in $(0,\infty)$ and at least 1 on $[1,2]$. Two integrations by parts in $\log(v/X)$ bound its kernel in absolute value by $O((1+|\gamma-\gamma'|)^{-2})$. Its absolute row sums are $O(\log(2+|\gamma|))$ by the zero count. The inequality $2|bc|\le |b|^2+|c|^2$ bounds the mean square of the tail by
$$
 O\left(\sum_{|\gamma|>T}\log(2+|\gamma|)/|\rho|^2\right)=o_T(1).
$$
This proves (6), with no restriction on multiplicity. For related mean-square estimates see [Brent, Platt and Trudgian](https://arxiv.org/abs/2008.06140).

By partial summation,
$$
 D(v)=\frac{\theta(v)-v}{\log v}+O(1)
       +\int_2^v\frac{\theta(u)-u}{u\log^2 u}\,du .
$$
Since $\theta(u)-u=\sqrt u(A(u)-1)+O(u^{1/3}\log^2 u)$ by RH, the integral is $O(\sqrt v/\log^2 v)$ by Cauchy–Schwarz on dyadic intervals and the bounded mean square just proved. Consequently
$$
 \frac{\log v}{\sqrt v}D(v)=A(v)-1+O(1/\log v). \tag{7}
$$
Equation (6) also gives $A(z)\simeq A(x/\sqrt k)$ and $A(w)\simeq A(x\sqrt k)$. In fact the tails remain small after those substitutions by the derivative bounds in §3, and each fixed finite sum changes by $o(1)$ since the arguments have ratio tending to one. A pointwise estimate for the change of a single prime count on the full displacement is unnecessary.

In (5), the coefficients of the first two normalized errors tend to $k^{3/4}$ and $k^{1/4}$. The bounded mean squares justify replacing the coefficients by those limits. The prime number theorem gives the contribution $-2k(1-k^{-1/4})$ from the last two counts. Together with the constants from (7) this gives $1-2k+k^{3/4}-k^{1/4}$, proving (1).

In particular, by taking logarithmic averages of (6), the coefficient at any real frequency $\omega$ in $Z_k$ is
$$
 \lim_{X\to\infty}\frac1{\log X}
 \int_{x_0}^X Z_k(x)x^{-i\omega}\frac{dx}{x}
 =-\frac{m_\omega}{1/2+i\omega}
 \left(k^{3/4}e^{-i\omega\log(k)/2}
       +k^{1/4}e^{i\omega\log(k)/2}-1\right).
$$
Here $x_0$ is fixed and sufficiently large, and $m_\omega$ is the multiplicity at ordinate $\omega$, zero when absent. For a finite sum the integral picks out just that frequency, and for the tails use Cauchy–Schwarz on each dyadic interval. The bracket never vanishes. For $k=1$ it is 1. For $k>1$ a zero would require the sine of the angle to vanish, and then the real part is nonzero. Thus **a single record of optimal cost differences over unbounded test sizes contains every ordinate and multiplicity**. This statement uses a limiting operation. With finitely many sizes, resolving close frequencies is a separate problem.

## 5. Why the smooth formula can miss badly

The operation of taking the minimum matters. One candidate interval has an unusually low prime count and another has a high one. The optimizer tends to pick the low fluctuation. Equation (4) bounds this effect in the limit. At accessible sizes there are three further considerations.

1. The displacement $z-x/\sqrt k$ is small relative to $x$ but can move a short wave far enough to spoil the reconstruction. In place of the limiting outer scales for $k=2$ the finite calculation uses $z,w$ and the weights
$$
 a_0=k\sqrt{z/x}\,\log x/\log z,\qquad b_0=\sqrt{w/x}\,\log x/\log w.
$$
The combination uses numerator $a_0 Z_k(z)+Z_k(x)+b_0 Z_k(w)-Z_{k^2}(x)$ and denominator $2a_0b_0$, with the adjusted observable described next. These weights approach those in (1). At finite $x$ the further scale changes in the outer terms do not cancel exactly.
2. Model the smooth component of the prime count by the [Riemann $R$ function](https://mathworld.wolfram.com/RiemannPrimeCountingFunction.html), evaluated by Gram's series. For each argument use the trend
$$
 kR(z)+R(w)-R(x)-k\sum_{2\le j\le \lfloor\log_2 x\rfloor}
       \big(R(x^{1/j})-R(z^{1/j})\big).
$$
The last sum approximates the additional powers in (2). A base can contribute to several terms. This smooth approximation can differ from $J(y)$. With this trend the separate constant in §1 is omitted. The adjusted observable is the difference between saving and trend multiplied by $\log x/\sqrt x$.
3. We also try adding a predicted local minimum bias to the saving before centering. The next section gives the exact prescription. Only this last change distinguishes the adjusted and corrected columns of the experiment.

These choices were made while working with the smaller ranges. The mean-square theorem in §§1–4 does not establish a power law, a random process limit for the optimizers, or the accuracy of these adjustments at a given size.


## 6. An estimate borrowed from Brownian motion

This section proposes a testable noise model. None of §§1–4 uses it.

Near its minimizer $z$, the smooth part increases by about $c h^2$ under a displacement $h$, where direct differentiation gives
$$
 c=\tfrac12 f_x''(z)=
 \frac{k}{z\log z}\left(1-\frac1{2\log z}-\frac1{2\log w}\right).
$$
At the same time two local prime counts change, on intervals of lengths approximately $|h|$ and $|h|w/z$. The variance prediction of [Montgomery and Soundararajan](https://arxiv.org/pdf/math/0409258#page=2) for $\psi$ on a short interval of length $H$ near $v$ is $H\log(v/H)$. Divide by $\log^2 v$ for a prime count heuristic. Treat the two increments as independent and ignore the higher powers on this small window. This suggests variance
$$
 V|h|\log(z/|h|),\qquad V=\frac{k^2}{\log^2 z}+\frac{w/z}{\log^2 w}.
$$
For $k=1$ use a one-sided window at $z=x$ with the two intervals on opposite sides. The independence and process assumptions are stronger than the cited variance prediction.

Choose $H$ by $c^2H^3=V\log(z/H)$, the point where the smooth cost equals this predicted standard deviation. The root is unique in $(0,z)$. On this scale, approximate the local fluctuations by Brownian motion in the displacement parameter. In units $cH^2$ the approximate objective is Brownian motion plus $t^2$. The expected drop to its minimum is the expected maximum of Brownian motion minus $t^2$. Thus the calculation adds back
$$
 cH^2\,2^{-1/3}\times
 \begin{cases}0.6955289995&k=1,\\0.9961930199&k>1.\end{cases}
$$
The numbers are the one-sided and two-sided means in [Janson, Louchard and Martin-Löf, §§1–2](https://arxiv.org/pdf/1002.0497#page=2). The factor $2^{-1/3}$ converts their $t^2/2$ to $t^2$. No coefficient was fitted to the evaluation sample. The predicted drop has size $x^{1/3}/(\log x)^{1/3}$ for fixed $k$. This size and the Brownian limit for the prime-count objective remain conjectural.

## 7. Testing the reconstruction on larger sizes

We used 2,112 development points with $2^{13}\le x<2^{24}$. The leading formula did poorly. In the largest development band the error was 0.512218 compared with 0.204794 for predicting zero. The three changes above gave 0.091303. All these data informed the choice of method.

We [fixed the code and protocol in commit 3aeaed2](https://github.com/arterialist/proofs/commit/3aeaed2f99e9a13572c94e74031e265448d8a24c) before evaluating a further 2,048 integers. These were drawn one per subinterval of two larger bands, with a fixed seed. The primary score is the root mean square of the error in $A(x)$, smaller is better.

| Estimate | $2^{24}$ to $2^{25}$ | $2^{25}$ to $2^{26}$ | All 2,048 |
| --- | ---: | ---: | ---: |
| Zero | .201046 | .232848 | .217529 |
| Leading four prices, (1) | .514001 | .482734 | .498613 |
| Adjusted scales and smooth count | .204871 | .191518 | .198307 |
| **Four prices with Brownian correction** | **.089012** | **.087046** | **.088035** |
| One price with one-sided correction | .125335 | .113897 | .119753 |

The corrected estimate had mean signed error $-0.000794$ and Pearson correlation $0.916583$ with the target. It lowered root mean squared error by **59.5%** relative to predicting zero. Most of the correlation was already present with the adjusted scales and smooth count ($0.914918$). The Brownian correction primarily removed a bias. It would be misleading to attribute the entire effect to Brownian motion.

There were substantial errors too. The corrected estimate gave the wrong sign 261 times and was closer than zero 77.5% of the time. At $x=56{,}202{,}344$ the answer was about $+0.0813$ and the estimate was $-0.2581$. These descriptive checks were added after scoring. Values at neighboring sizes are dependent. The test does not provide thousands of independent observations of a random law.

[Reproduction instructions](../../certificates/prime-birth/interaction-protocol.md) cover the [integer cost simulator](../../certificates/prime-birth/interaction_prices.cpp) and the [fixed reconstruction](../../certificates/prime-birth/prime_error_from_prices.py). The simulator only reports a price when the lower bound meets the construction. It checks for spare primary partners and can stop matching once every remaining demand fits. The leading formula requires no zeta zeros. The numerical adjustments use $\zeta$ at positive integers in Gram's series and a published Brownian expectation. Computing the prices already uses a sieve, so this experiment supports a mathematical relationship. It offers no shortcut to obtaining $\psi$ from scratch.

[The saved observations](../../certificates/prime-birth/interaction-holdout.csv) contain the seven cost columns needed for the comparisons and a separate final column with $\psi$ for scoring. A second simulator pass reproduced all 2,048 predictions. [A replay](../../certificates/prime-birth/replay_interaction_prices.py) can also recompute the targets with a separate sieve summing in disjoint intervals. The maximum observed discrepancy in $A$ was below $5\cdot10^{-10}$, a numerical check with floating-point logarithms.

~~~sh
python3 certificates/prime-birth/replay_interaction_prices.py --check-targets
~~~

**What could transfer to a real measurement?** If a measurement procedure optimizes over a parameter and reports only the best value, reading that value as an ordinary observation can produce bias. A local quadratic cost and rough fluctuations give one specific model for correcting it. The local variance, correlation across candidate settings and curvature would have to be established independently in the instrument. A smooth noise process can give a different correction.
