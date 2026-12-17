# The shortest fair random delay

**17 December 2026 · An elementary model, exact designs through 230 and asymptotic bounds for review.**

A device samples a signal at a whole-number delay after a trigger. Another process may be repeating every two, three, four or more ticks. A fixed delay could hit the same part of the cycle each time. Can we draw **one** delay in such a way that, whatever the period up to a limit $D$, every phase gets exactly the same chance? How short can we make the wait?

## Five clocks and a bag of tickets

Here is a shortest answer for clocks with periods 1 to 5. Put 60 tickets in a bag with the following labels.

| Delay in ticks | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Number of tickets | 1 | 3 | 6 | 9 | 11 | 11 | 9 | 6 | 3 | 1 |

Draw one uniformly, use the delay and replace the ticket. The chance of an even delay is exactly one half. Each remainder on division by three has 20 tickets. The four-clock gets 15 per phase and the five-clock gets 12. The largest delay is **9**. Drawing a uniform integer from 0 through 59 would also work. It has a much longer worst-case wait.

Each clock is fair individually. Two phases that could never occur together still cannot occur together. For instance, seeing 0 on the four-clock rules out 1 on the two-clock. The guarantee is also statistical. Ten draws need not give two of each label on the five-clock. The [problem of balancing every short run of observations](when-fair-observation-counts-are-primes.md) has very different costs.

For periods through 64 the shortest span is **1,259 ticks**, or 2.518 milliseconds at two microseconds per tick. This is a maximum added delay starting at zero. It is an arithmetic illustration, without a claim that a specific instrument has that timing budget.

## What this could do in an instrument

Let $g$ be a repeatable disturbance of unknown integer period $k\le D$ and let $t$ be the fixed trigger tick in a trial. A delay $U$ with the property above satisfies
$$
 \mathbb E g(t+U)=\frac1k\sum_{j=0}^{k-1}g(j)
$$
for every trigger phase. It exactly removes the phase bias from a zero-mean disturbance, including any linear combination of such periodic disturbances. A product of two disturbances can have a period above $D$. The same conclusion need not hold then. The argument assumes a delay drawn independently of the disturbance.

If the desired signal also changes during the wait, its average can change too. A drift of at most $v$ units per tick gives a bias bounded by $v\,\mathbb E U$ relative to the trigger. A symmetric design of span $S$ starting at zero has mean $S/2$. A timing error, a fractional period or a clock drift can spoil an exact zero. Thus it is useful to separate the arithmetic guarantee from the requirements of a measurement system.

For a stored signal this is also a finite weighted average. The device can apply the weights to a window of data, with no random draws. Each of the periodic components above is replaced by its mean. This is an exact comb of frequency cancellations. A system caring about nearby frequencies, the number of nonzero weights, coefficient precision or the power of leftover noise has a different optimization problem.

## Why the minimum is at least a sum of totients

Shift all delays by the same integer so the minimum is zero. Write the probabilities, or unnormalized weights, as
$$
 Q(z)=q_0+q_1z+\cdots+q_Sz^S,\qquad q_0q_S>0,\qquad q_j\ge0 .
$$
At a $k$th root of unity the value depends only on the sums of weights in the $k$ residue classes. Those sums are all equal exactly when $Q$ vanishes at every $k$th root except 1, by the inverse finite Fourier transform. A root of exact order $j$ first occurs when $k=j$. Thus the condition for **all** clocks is
$$
 P_D(z)=\prod_{j=2}^D\Phi_j(z)\ \mid\ Q(z),\qquad
 S\ge m_D=\deg P_D=\sum_{j=2}^D\varphi(j).
$$
The $j$th cyclotomic polynomial $\Phi_j$ has as roots the complex numbers of exact order $j$, and their number is Euler's totient $\varphi(j)$. These polynomials have integer coefficients and are palindromic for $j\ge2$.

Allowing negative weights in a digital filter attains $m_D$ uniquely up to scaling. With genuine probabilities we call the minimum $S(D)$. It is finite, since the uniform distribution on a common period always works. It can be attained with rational probabilities by solving a feasible finite system of rational linear equalities and nonnegativity constraints, normalized to total one.

Thus $m_D$ counts distinct oscillations that need to disappear. For the leading term use the Möbius function $\mu$ and $\varphi(n)=\sum_{d\mid n}\mu(d)n/d$. Summing first over $d$ gives
$$
 1+m_D=\sum_{d\le D}\mu(d)\frac{\lfloor D/d\rfloor(\lfloor D/d\rfloor+1)}2
 =\frac{D^2}{2\zeta(2)}+O(D\log D).
$$
The leading constant is $3/\pi^2=0.30396355\ldots$.

### Where prime powers appear

At $z=1$ one has
$$
 P_D(1)=\operatorname{lcm}(1,\ldots,D)=\exp(\psi(D)).
$$
Indeed $\prod_{j\mid n,\,j>1}\Phi_j(1)=n$ by factoring $(1-z^n)/(1-z)$, so induction gives $\Phi_j(1)=p$ when $j=p^a$ and 1 for all other $j>1$. This is exactly the rule for the [new contributions to the common period](when-fair-observation-counts-are-primes.md#4-fairness-can-take-an-extraordinarily-long-time). For integer weights the total must be divisible by every $k\le D$. The shortest signed filter with constant coefficient 1 meets this requirement at equality. For a shortest positive design the total can be higher. Span, total integer weight and the number of random bits needed in one implementation are distinct quantities.

## The first obstructions

For $D\le230$ the [exact computation](../../certificates/prime-birth/shortest_delays.csv) gives the following selected values.

| Clock limit | Signed minimum | Probability minimum | Additional ticks |
| ---: | ---: | ---: | ---: |
| 5 | 9 | 9 | 0 |
| 12 | 45 | 45 | 0 |
| 64 | 1,259 | 1,259 | 0 |
| 94 | 2,701 | 2,701 | 0 |
| 95 | 2,773 | 2,774 | 1 |
| 96 | 2,805 | 2,806 | 1 |
| 217 | 14,393 | 14,394 | 1 |
| 221 | 14,917 | 14,921 | 4 |
| 230 | 16,153 | 16,153 | 0 |

Only 95, 96 and 217 through 229 need extra ticks in this range. There is no monotonicity of the *extra* cost, even though both minima are nondecreasing.

Here is how the [checker](../../certificates/prime-birth/random_delay.py) proves the finite minima even against alternatives with arbitrary real probabilities.

1. Compute $t=\max(0,-[z]P_D)$, where $[z]$ reads the coefficient of $z$. Verify $t\le4$ in the table and check every coefficient of $P_D(z)(1+z)^t$ for nonnegativity. This proves the upper bound $m_D+t$.
2. Suppose a positive design of degree $m_D+r$ exists, with $r<t$. Add its reciprocal polynomial to itself and rescale the constant to one. It remains nonnegative and divisible by $P_D$. Since $P_D$ is palindromic, so is the multiplier of degree $r$.
3. For $r=0,1,2,3$ the only possibilities are $1$, $1+z$, $1+az+z^2$ and $1+az+az^2+z^3$. Each product coefficient must satisfy $A+Ba\ge0$ with integer $A,B$. Intersecting these half-lines with exact rational arithmetic rules out each smaller degree.

The first coefficient is $1-M(D)$, where $M(x)=\sum_{j\le x}\mu(j)$, by the factorization in [the analytic note](why-positive-probabilities-cost-extra-time.md#2-a-limit-on-a-shrinking-circle). Its success in this table does **not** extend to a universal rule. At 793 one has $M(793)=0$ and $M(396)=2$, giving $P_{793}=1+z-z^2+\cdots$. The first coefficient would charge nothing. The next one rules out zero overhead.

## How much will positive weights eventually cost?

Our two arguments for review give
$$
 \frac3{\pi^2}+2.195\cdot10^{-39}
 <\liminf_{D\to\infty}\frac{S(D)}{D^2}
 \le\limsup_{D\to\infty}\frac{S(D)}{D^2}
 \le0.316947222 .
$$

* The [lower bound](why-positive-probabilities-cost-extra-time.md) uses the oscillation from a nonreal zeta zero to show that every sufficiently large limit requires extra time on the scale of $D^2$. The numerical estimate uses a finite interval calculation without RH. The [rate of decay of the bound at different scales](what-a-delay-bound-hears-in-the-zeta-zeros.md) has a separate equivalence with RH. The lower estimate is far too small to predict the cost in a device.
* The [upper bound](building-a-short-random-delay.md) is constructive. There is a simple design with constant $1/3$ and a refinement using a checked finite table. The latter asymptotically costs at most 4.3% over the optimum.

We have no proof here that the two limiting quantities agree. The finite checks and analytic estimates are offered for independent review. No claim of priority is made.

## Reproduction

Use Python 3.10 or newer with python-flint 0.9.0 and assertions enabled. The first command gives one integer weight per tick. Divide by the reported sum. The second demonstrates draws with a fixed seed. The last two verify the bounds and reproduce the finite table.

~~~sh
python3 certificates/prime-birth/random_delay.py --design 64
python3 certificates/prime-birth/random_delay.py --design 64 --sample 10
python3 certificates/prime-birth/random_delay.py --test-universal > /tmp/delays.csv
cmp /tmp/delays.csv certificates/prime-birth/shortest_delays.csv
~~~

For $D>230$ the program returns a construction without claiming minimality. Expanding all the coefficients is intended only for moderate sizes.
