# The waves in a damaged remainder clock

**17 December 2026 · Research draft for review.** This is a proposed consequence of RH. [The verified result about zeta zeros](https://math.mit.edu/~drew/shortgrh/) is an input. The new arguments in these notes are neither independently reviewed nor machine-verified. We make no claim of priority.

## The question in plain language

Suppose time moves forward one tick at a time, and a dial only reports the remainder after division by its period. Start with one dial of each whole-number period through $N$. Some of them can lie. How long until two different times can produce exactly the same report?

A prime affects this experiment because it creates a new period. A square of a prime can also matter. It asks for one more copy of a prime that we already knew about. With enough dials lying, the worst case gets to choose **which** of those copies matter.

Here are three predictions from the calculation below.

* Replace the primes by a smooth density and account for the whole ticks exactly. This gives a first estimate for the logarithm of the time until confusion.
* In the limit of very large banks with a fixed positive fraction of bad readings below one half, the true log repeat is **larger**. Its first correction is about 0.83 times the square root of that estimate. It need not be this close at ordinary laboratory sizes.
* The small variation around 0.83 contains every Riemann zero frequency, with its multiplicity. Changing the fixed percentage of damage changes the time scale. After the right rescaling, it leaves the same wave.

These waves describe a list of mathematical optima as the instrument size changes. They are not oscillations measured by a microphone. The last section explains what a test of this claim would entail.

## 1. A prediction that uses no prime list

Allow $h$ erased dials and $t$ arbitrary wrong readings among the others. Set $k=N-h-2t$. Two possible times must agree on at least $k$ dials. Conversely any $k$ can form that common set, with the rest split between erasures and the two accounts. Thus the repeat is
$$
 D(N,k)=\min\{m\ge1:\#\{d\le N:d\mid m\}\ge k\}.
$$
We use positive integer divisors. With additional small circular errors of size at most $\delta<1/4$ tick, the sharp boundary for recovery within $\delta$ is a span of $D-2\delta$, with equality excluded. See [the finite theorem](periods-that-can-withstand-a-bad-reading.md).

Let $k/N\to a\in(0,1)$. Let $u>1$ solve $\rho(u)=a$ for the Dickman function, which is 1 on $[0,1]$ and satisfies $v\rho'(v)=-\rho(v-1)$ for $v>1$. Define $Y$ by
$$
 B(N,Y)=k,\qquad \log N/\log Y\longrightarrow u. \tag{1}
$$
Here $B$ is [de Bruijn's smooth-number approximation with exact floors](a-local-formula-for-smooth-numbers.md#1-statement-and-context). Its inclusion-exclusion formula uses $dt/\log t$ in place of a prime at $t$. It uses no prime table or zeta zeros. For $1<u<2$ this simplifies to just
$$
 \int_Y^N \left\lfloor N/t\right\rfloor\frac{dt}{\log t}=N-k .
$$
For example losing a quarter of the readings to unknown faults, with none erased, gives $a=1/2$ and $u=\sqrt e$ where $e$ denotes Euler's number. The solution near the stated scale exists and is unique for large $N$, by the Dickman limit and positive derivative in [the analytic appendix, §5](a-local-formula-for-smooth-numbers.md#5-differentiation-for-the-inverse-problem).

**Proposed law.** With both signs of each zero ordinate, and counting multiplicities, put
$$
 W(Y)=\sum_{\lambda=1/2+i\gamma}\frac{Y^{i\gamma}}{1/4+\gamma^2}.
$$
Then
$$
 \boxed{\frac{\log D(N,k)-Y}{\sqrt Y}
        =2\sqrt2-2-W(Y)+o(1).} \tag{2}
$$
The series is real and uniformly absolutely convergent. Its absolute value is bounded by $\beta=2+\gamma_E-\log(4\pi)=0.0461914\ldots$, where $\gamma_E$ is Euler's constant. Thus the left side is eventually between **0.782 and 0.875**. These rounded limits include a little slack. The proof gives no practical threshold for the word "eventually".

The same wave appears in Ramanujan's work on the sum of divisors. Compare [Nicolas on the integrated error in the prime number theorem](https://arxiv.org/pdf/1202.0729#page=8) and [the historical formula in Crim, equation (1)](https://hexagonmath.org/pdf/2611.00182v1#page=1). In the range $1<u<2$ a [separate argument](one-extremum-for-two-divisor-questions.md) relates the two optimization problems more accurately than (2) alone.

## 2. Derivation

Choose the first prime $y$ for which at least $k$ integers through $N$ use only primes up to $y$. In the notation of [the calculation of the prime-power prices](the-powers-in-a-damaged-remainder-clock.md),
$$
 \Psi(N,y)=k+O(N/y),\qquad
 \log D(N,k)=\theta(y)+2\sqrt{2y}+o(\sqrt y). \tag{3}
$$
The first error is bounded by the number of multiples of $y$. The second result comes from optimizing the cost of the second and further copies of each prime. Both $Y$ and $y$ have logarithm asymptotic to $(\log N)/u$.

Write $b(z)=B(N/z,z)/\log z$, which is the derivative of $B(N,z)$ almost everywhere. By [the local formula](a-local-formula-for-smooth-numbers.md),
$$
 B(N,Y)-B(N,y)= b(y)
 \left(\theta(y)-y+(2+W(y))\sqrt y+O(\sqrt y/\log y)\right)+O(N/y).
$$
Throughout the interval between the cutoffs, $b(z)\asymp N/(z\log z)$ since $\rho(u-1)>0$. The RH bound on $\theta(y)-y$ first gives $|\log(Y/y)|\ll y^{-1/2}\log^2 y$, by integrating the lower bound for the derivative. Hence $|Y-y|\ll\sqrt y\log^2 y$. On this shorter interval the derivative ratio is $1+O(|Y-y|/y+y/N)$ by the appendix. Divide by $b(y)$, using $N/y$ at least a fixed positive power of $y$, to get
$$
 Y-y=\theta(y)-y+(2+W(y))\sqrt y+O(\sqrt y/\log y).
$$
The overshoot of one prime in (3) costs only $O(\log y)$ here. This shows why retaining the same endpoint multiplier on both sides was important. The much rougher $\theta(y)-y$ cancels from $\theta(y)-Y$. Substitute into (3). Since $W(e^v)$ is uniformly continuous in $v$, one can replace $W(y)$ by $W(Y)$ with error $o(1)$. This proves (2).

There are two square effects. Charging for prime-square layers adds $2\sqrt2$ in the normalized answer. Correcting the smooth count for the distinction between primes and prime powers subtracts 2. The remaining zero sum has total amplitude below 0.047. This sign calculation needs no assumption that the zero ordinates are independent or that the zeros are simple.

## 3. The inverse experiment

Suppose we have only the optimal repeats $D(N,k_N)$, with $k_N=aN+O(1)$ for a fixed $a\in(0,1)$. Take $Y_N$ from (1). Define
$$
 R_N=\frac{\log D(N,k_N)-Y_N}{\sqrt{Y_N}}.
$$
For any real frequency $\omega$, let $m(\omega)$ count nontrivial zeta zeros with imaginary part $\omega$, with multiplicity. Then for any sufficiently large fixed starting point $N_0$,
$$
 \boxed{\lim_{X\to\infty}\frac1{\log X}
  \sum_{N=N_0}^{\lfloor X\rfloor}\frac{R_N e^{-i\omega\log Y_N}}N
  =(2\sqrt2-2)\,\mathbf1_{\omega=0}
    -\frac{m(\omega)}{1/4+\omega^2}.} \tag{4}
$$
A single damage rate suffices. This is an infinite-data identification result. It does not promise an efficient zero-finder.

**Proof.** We need just the phase approximation
$$
 \log Y_N=(\log N+\gamma_E-1)/u+o(1). \tag{5}
$$
To derive it write $v=\log N/\log Y_N$, $L=\log Y_N$ in (1) of the analytic appendix. After subtracting the main term $\rho(v)$ in $B(N,Y_N)/N$, the correction is
$$
 -\frac1L\int_0^{(v-1)L}
     \rho'(v-s/L)\frac{\{e^s\}}{e^s}\,ds.
$$
Its leading value is $-(1-\gamma_E)\rho'(u)/L$ by dominated convergence, since $\int_1^\infty\{t\}\,dt/t^2=1-\gamma_E$ by summing over unit intervals. As $\rho'(u)\ne0$, $v=u+(1-\gamma_E)/L+o(1/L)$, proving (5). Use (5) **only for phases**. Substitution for $Y_N$ in the numerator of $R_N$ at this precision would spoil the result.

For every fixed $b\ne0$, $\sum_{N\le X}N^{-1+ib}=O_b(1)$ by comparing to the integral with an integrable derivative error. Thus logarithmic averaging of $e^{i(\gamma-\omega)\log Y_N}$ selects exactly $\gamma=\omega$. The error in (5) vanishes under the average. Absolute convergence of $W$ permits termwise averaging of (2), giving (4).

**One sharp endpoint.** The lower limit of $R_N$ is exactly $2\sqrt2-2-\beta$ under this bounded rounding convention. To see it, take finitely many frequencies carrying all but $\epsilon$ of the mass. Simultaneous approximation on a torus gives arbitrarily large $v$ with each of their phases $e^{i\gamma v}$ as close to 1 as desired. This follows by putting integer multiples of the frequency vector in finitely many small boxes and differencing distant visits to the same box. Choose $N$ nearest $\exp(uv+1-\gamma_E)$. Equation (5) makes $\log Y_N-v=o(1)$, so $W(Y_N)$ approaches $\beta$ along a subsequence. The reverse inequality is the absolute bound. Reaching the opposite endpoint would require a different phase-alignment argument. We make no such assumption.

## 4. Changing the question from time to reliability

Suppose two fixed integer answers differ by at most $\exp Z$ in magnitude, and are unequal. Draw one divisor uniformly from $1,\ldots,N$ and compare remainders. The largest possible probability of missing the discrepancy is $F(N,Z)/N$, where
$$
 F(N,Z)=\max_{1\le m\le\exp Z}\tau_N(m).
$$
The deliberately simple experiment includes the uninformative choice 1. The probability for a uniform choice from 2 through $N$ is $(F-1)/(N-1)$. It can be much smaller with a different distribution.

For $Z\to\infty$ and $\log N/\log Z\to u>1$ finite, the dual of (2) is
$$
 \boxed{F(N,Z)=B(N,Z)-
  \frac{N\rho(u-1)}{\sqrt Z\log Z}
       \left(2\sqrt2-2-W(Z)+o(1)\right).} \tag{6}
$$
Indeed $F\ge k$ exactly when $\log D(N,k)\le Z$. Take cutoffs $Y_\pm=Z-(2\sqrt2-2-W(Z)\mp\epsilon)\sqrt Z$, one on each side of the proposed transition. Round $B(N,Y_\pm)$ to integers. The cutoff moves by $O(Z\log Z/N)=o(\sqrt Z)$ by (9) of the appendix. Applying (2) to both choices brackets $F$. Integrate the derivative of $B$ between $Z$ and the cutoffs and let $\epsilon\downarrow0$. This proves (6). Reversing the question reverses the direction of the correction.

**What is usable?** Exact optima can guide choices in a small calibrated bank. Formula (6) addresses a worst case over fixed discrepancies chosen before a fresh random measurement. The small term in (6) is of scientific interest because it connects two different arithmetic questions. At sizes used in equipment, a finite bound or an exact calculation is preferable. The proposed inverse experiment requires exact optima across an unbounded range. Room acoustics, faulty calibration and time-varying signals introduce other sources of error that the theorem does not control.
