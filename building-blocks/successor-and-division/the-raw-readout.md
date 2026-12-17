# What the raw distance hides

**17 December 2026 · Proposed bounds and two interval checks.** Input from [Suzuki](https://arxiv.org/pdf/2206.03682#page=1) and the [externally checked RH](https://math.mit.edu/~drew/shortgrh/). The bounds here use no global independence conjecture for the zeros. The arguments and software are drafts for independent review.

A [test at five distances](how-many-primes-the-raw-dial-skips.md) improves the 15% and 57.5% bounds below to 35% and 67.5% respectively. This page gives the shorter single-scale proof and the finite count.

## 1. The same signal, two instruments

A point on a curve can be a corner and still never be the best choice for a tilted ruler resting on the curve. This happens to primes.

Use [the rotation distance](where-the-rotations-change-direction.md) $F(s)=2\sum_{\gamma>0}(1-\cos\gamma s)/\gamma^2$ with multiplicities. The corrected dial subtracts a known curve $B$ before applying a linear tilt and shows every prime power. The **raw** dial finds the maxima of
$$
 F(s)-\frac{(s-y)^2}{2},\qquad s,y\ge\log 2. \tag{1}
$$
Equivalently the tilted profile is $F(s)-s^2/2+ys$. Call a prime power **visible** when $s=\log(p^k)$ is a global maximizer for at least one $y$, even just in a tie. Call the others **hidden**. All winners are prime powers by the strict convexity between consecutive corners. All satisfy $|s-y|<\sqrt{0.188}<1/2$.

**Finite check.** Of the 198 corners through 1,024, only 66 are visible. The raw dial visits 63 of the 172 primes and just 3 repeated powers, namely 4, 8 and 9. It goes directly from 31 to 41, missing 37. A perfect measurement of the raw winner at every setting would still miss it.

**Proposed bounds at arbitrarily large scales.**

1. There is an absolute $c>0$ such that, for every sufficiently large $X$, at least $c\pi(X)$ primes up to $X$ are hidden. There are whole intervals of fixed positive length on the logarithmic axis where no point can win. This conclusion uses no computation.
2. On a different, logarithmically weighted scale the hidden share is **at least 15%** for the primes and separately for each fixed power. Specifically for every fixed integer $k\ge1$,
$$
 \liminf_{X\to\infty}\frac1{\log X}
     \sum_{\substack{p\le X\\p^k\ {\rm hidden}}}\frac{\log p}{p}>0.15. \tag{2}
$$
This uses a finite calculation of spectral moments with a tail bound. The 15% refers to the weights in (2). It is not an estimate of the constant $c$ in statement 1.
3. Despite the losses, at least 57.5% of the **knob range** in the long run returns an actual prime. This is a third sampling rule. Drawing a prime and drawing a knob position do not give the same distribution.

## 2. A necessary condition and recurring gaps

If $s\ge\log 2+h$ wins, compare it at the same setting with $s+h$ and $s-h$. Adding the two inequalities gives
$$
 F(s+h)+F(s-h)-2F(s)\le h^2 . \tag{3}
$$
This test does not depend on the tilt. Pick a short closed interval $I$ strictly between $\log 2$ and $\log 3$ and choose $h>0$ so that $I+[-h,h]$ remains strictly between them. There $F''=B''>1$, so (3) fails throughout $I$ with a uniform positive margin.

Arbitrarily accurate uniform almost periods of $F$ have bounded gaps. Indeed the tail is uniformly small. For the finitely many remaining phases the closure of the one-parameter orbit in the finite torus is compact. Finitely many small balls centered at orbit times $t_j$ cover it. For every $t$, some $t-t_j$ brings every retained phase close to zero. Such a translation changes the finite sum by uniformly little and the discarded tail adds at most twice its uniform bound. The finitely many $t_j$ have bounded spread. This proves the assertion even if some frequencies are dependent.

Choose the accuracy less than one quarter of the failure margin in (3). Translates of $I$ by these almost periods remain forbidden, with bounded gaps. In particular for some fixed $C>0$ and every large $X$, the interval $[\log X-C,\log X]$ contains a full forbidden interval of the same fixed length. The prime number theorem on the corresponding multiplicative interval of numbers, whose lower endpoint is at least $e^{-C}X$, proves statement 1. This also works for any fixed power by dilating the log axis.

## 3. From a time average to a count of primes

For a bounded uniformly almost periodic function write $\langle f\rangle$ for its long-time average. We only use uniform limits of trigonometric polynomials. For each fixed $k\ge1$,
$$
 \frac1{\log X}\sum_{p\le X}\frac{\log p}{p}\, f(k\log p)
 \longrightarrow\langle f\rangle . \tag{4}
$$
For $f(s)=e^{i\omega s}$ this follows by partial summation against $\theta(x)=x+o(x)$. Replacing $d\theta$ by $dx$ costs $o(\log X)$ since the multiplier has derivative $O_{\omega,k}(x^{-2})$. The integral has size $O_{\omega,k}(1)$ if $\omega\ne0$ and equals $\log X+O(1)$ at zero. Uniform approximation now proves (4). In particular the total mass tends to one.

We can transfer any continuous trigonometric **lower bound** for failure of (3) by (4), even without knowing whether the boundary of the failure set has positive measure.

## 4. A certificate using four moments

Take $h=3/1000$. With each positive height listed according to its multiplicity set
$$
 Z(s)=\frac{F(s+h)+F(s-h)-2F(s)}{2h^2}
 =\sum_{j\ge1} a_j\cos(\gamma_j s),\qquad
 a_j=\left(\frac{\sin(\gamma_j h/2)}{\gamma_j h/2}\right)^2 .
$$
The series converges absolutely and uniformly. The obstruction is $Z>1/2$. Split $Z=S+T$ after the first 1,024 terms. The [finite check](../../certificates/prime-birth/hidden_corners.py) and §5 give
$$
 \begin{gathered}
 V=\langle S^2\rangle>210,\qquad \langle T^2\rangle<11/5,\\
 \langle S\rangle=\langle S^3\rangle=0,\qquad
 \langle S^4\rangle\le3V^2,\qquad
 \langle T\rangle=\langle ST\rangle=\langle S^2T\rangle=0. \tag{5}
 \end{gathered}
$$

Here is an explicit polynomial lower bound that only charges the tail through its **variance**. Define
$$
 X_0=S/\sqrt V,\quad c=1/28,\quad d=7/4,\quad
 z=(X_0-c)/d,\quad u=T/(d\sqrt V).
$$
If $z+u>0$ then $Z>c\sqrt V>1/2$. For every real $z,u$,
$$
 {\bf 1}_{z+u>0}\ \ge\
 Q(z,u)=\underbrace{\tfrac12(z+1)^2 z(3/2-z)}_{P(z)}
    +\tfrac34(1-z^2)u-\tfrac98u^2. \tag{6}
$$
Indeed the unrestricted maximum in $u$ occurs at $u_*=(1-z^2)/3$ and satisfies
$$
 Q(z,u_*)=\frac{(z+1)^2(1+4z-3z^2)}8
 =1-\frac{(z-1)^2(3z^2+8z+7)}8\le1.
$$
If this maximum is positive, then $-1/4<z<2$, so $1+3z-z^2>0$ and $u_*>-z$. For $u\le-z$ the maximum under the constraint then occurs at $-z$, where $Q(z,-z)=-z^2(2z-1)^2/8\le0$. This proves (6).

The mixed term averages to zero by (5). To evaluate $\langle P(z)\rangle$ write it as the mean of
$$
 \frac{(X_0-b)^2(X_0-c)(e-X_0)}{2401/128},
 \qquad b=c-7/4,\quad e=c+21/8 .
$$
Because the quartic coefficient is negative, substituting 3 as the fourth moment gives a lower bound. The other three moments are $0,1,0$. Thus
$$
 \langle Q\rangle\ge
 \frac{901036}{5764801}-\frac98\,\frac{11}{5\cdot210}\left(\frac47\right)^2
 =\frac{21971269}{144120025}>0.1524. \tag{7}
$$
Apply (4) to $Q$ and discard the bounded initial range where we cannot use both comparison points. This proves (2). The method does not simply assign independent phases to an infinite list.

## 5. What the numerical check has to prove

**Finite resonances.** We need to rule out nontrivial signed sums of at most four of the first 1,024 ordinates vanishing, and sums or differences of two of them matching a later ordinate. Repetition of indices is allowed. Use the [source isolation check](reading-a-thousand-steps-from-zeros.md#5-checking-the-source-and-reproducing-the-run) through height $A=74921$. Refine the first 2,600 enclosures with Arb, checking each against its isolated interval. The last refined height exceeds twice the 1,024th. Round the refined values to the nearest multiple of $10^{-15}$, checking the enclosures.

Form the positive sums $\gamma_i+\gamma_j$ with $i\le j\le1024$, positive differences $\gamma_j-\gamma_i$ with $i<j\le1024$, and the first 2,600 single heights. These 1,051,176 positive forms have minimum separation 1,249,920 in the rounded integer units. The required separation is greater than 2 since a two-term form moves by at most one unit. Positivity was checked separately. Every forbidden relation reduces to equality of two distinct forms after canceling common terms and moving terms across the equality. In particular a three-against-one relation can be tested as a sum against a difference. No full conjecture on rational relations among heights is needed.

Now expand cosines into exponentials. Only paired terms survive in the fourth moment, just as for independent uniform angles, giving
$$
 V=\tfrac12\sum_{j\le1024}a_j^2,\qquad
 \langle S^4\rangle=3V^2-\tfrac38\sum_{j\le1024}a_j^4 .
$$
The odd and mixed moments in (5) vanish by the finite check and the cutoff for the mixed relation. Each height through $A$ was isolated as a simple zero, so the corresponding contribution to the variance of $T$ is again half a sum of squares. The interval computation gives $211.7252<V<211.7254$ and this part of $\langle T^2\rangle$ is below 2.107.

**Unseen multiplicities.** For a distinct height $\gamma>A$ write $m_\gamma$ for its multiplicity. We give the loose bound $m_\gamma\le4\log\gamma$ to make explicit that no assumption of simplicity is made beyond the table. At $s=2+i\gamma$ the paired product for the completed xi function and RH give
$$
 \frac23m_\gamma\le\Re\frac{\xi'}{\xi}(s)
 =\Re\left[\frac1s+\frac1{s-1}
 -\frac{\log\pi}2+\frac12\frac{\Gamma'}{\Gamma}(s/2)
 +\frac{\zeta'}{\zeta}(s)\right].
$$
Indeed the product in opposite pairs about $1/2$ has logarithmic derivative equal to the sum of the paired reciprocals, with no remaining constant by symmetry. Each real part is positive, and each occurrence of the chosen zero gives $2/3$. See [Suzuki, §2](https://arxiv.org/pdf/2206.03682#page=6) for the product and the completion.

The rational terms have absolute sum at most $3/2$. The zeta term has modulus at most $\sum_{n\ge2}(\log n)/n^2<2$ by an integral comparison. The [digamma series](https://dlmf.nist.gov/5.7#E6) gives
$$
 \Re\frac{\Gamma'}{\Gamma}(1+ix)
 =-\gamma_{\rm E}+\sum_{n\ge1}\frac{x^2}{n(n^2+x^2)}
 \le \log(2x)+2\qquad(x=\gamma/2).
$$
Split at $\lceil x\rceil$ and bound the remaining sum by comparison with $x^2/n^3$. These estimates give the claimed multiplicity bound in the stated range.

From the classical sum over zeros, subtracting the counted part gives
$$
 M=\sum_{\gamma>A\ {\rm distinct}}\frac{m_\gamma}{\gamma^2}
 \le\frac{1+1/(4A^2)}2
 \left[2+\gamma_{\rm E}-\log(4\pi)
      -2\sum_{j\le100000}\frac1{1/4+\gamma_j^2}\right].
$$
Heights beyond $A$ give the remaining variance at most
$$
 \frac8{h^4}\sum_{\gamma>A\ {\rm distinct}}\frac{m_\gamma^2}{\gamma^4}
 \le\frac8{h^4}\frac{4\log A}{A^2}M<0.0175.
$$
Here $a_j\le4/(\gamma_j^2h^2)$ and $\log x/x^2$ is decreasing in the tail. This completes (5).

## 6. Which settings return primes?

As the knob $y$ increases, the winning position moves right. Except for the first constrained endpoint, the set of $y$ giving any particular corner $\log m$ has length at most $\Lambda(m)/\sqrt m$. Indeed the derivative of (1) with respect to $s$ must be nonnegative on the left and nonpositive on the right. Their difference is exactly the downward jump in $F'$. Ties occur at at most countably many settings since distinct candidate lines intersect at most once.

A winner for $y\le Y$ must have $m\le\exp(Y+1/2)$. All powers $p^k$ with $k\ge3$ occupy bounded total length over all settings by convergence of $\sum_p\sum_{k\ge3}(\log p)p^{-k/2}$. For squares the length through $Y$ is at most
$$
 \sum_{\substack{p\le\exp((Y+1/2)/2)\\p^2\ {\rm visible}}}
 \frac{\log p}p \le (0.85+o(1))Y/2
$$
by (2) and the prime number theorem. The lower limit of the share returning an actual prime is therefore at least $1-0.85/2=0.575$. A finite example can have a quite different share.

We also get many visible primes in ordinary counting. In $[\log X-1/2-\log 8,\log X-1/2]$, winners lie between $X/(8e)$ and $X$ using the coarse locality bound of $1/2$. Even counting every square, their intervals have total length at most $(\log 8+1)/2+o(1)$ by the prime number theorem on this fixed ratio. The higher powers have total length $o(1)$ there. Each prime occupies at most $\sqrt{8e/X}\log X$. Thus $\gg\sqrt X/\log X$ distinct visible primes occur in this range for large $X$. The estimate leaves room for a very sparse visible list.

## 7. Replaying the two calculations

Use Python 3.10 or later with python-flint 0.9.0 and NumPy (tested with 2.4.6). Follow the [download instructions](reading-a-thousand-steps-from-zeros.md#5-checking-the-source-and-reproducing-the-run) and run from the root.

```sh
python3 certificates/prime-birth/hidden_corners.py /tmp/zeros1.gz
python3 certificates/prime-birth/raw_sweep.py --csv /tmp/raw_sweep.csv
cmp /tmp/raw_sweep.csv certificates/prime-birth/raw_sweep.csv
```

The [moment check](../../certificates/prime-birth/hidden_corners.py) rechecks the source list by default. The [finite sweep](../../certificates/prime-birth/raw_sweep.py) computes $F$ at the candidate locations from the arithmetic side of the identity. It compares the gains to the separate spectral reconstruction. For evaluating $B$, sum the constant series as $(\pi^2+8G_{\rm Catalan})/4$, evaluate the exponentially decreasing series through 80 terms, and enclose the omitted terms by $2\cdot4^{-80}$ since $m\ge2$.

Each candidate is a line of slope $\log m$ and intercept $F(\log m)-(\log m)^2/2$ after removing the common $-y^2/2$. Process in increasing slope order. If the new line crosses the last line before that last line first became optimal, remove the last line and try again. Such a line can no longer win anywhere. Otherwise append the new line with its first winning tilt. This constructs the upper envelope by induction. All comparisons use strict interval separation, so a triple tie would require additional handling and would stop the script.

The sweep extends to $\log1024+1/2$ and includes candidates through 3,072. Locality excludes larger candidates and excludes later wins by any of the queried numbers. The [display table](../../certificates/prime-birth/raw_sweep.csv) records the intervals rounded to 13 decimal places. Blank endpoints mean the corner is hidden. The finite sweep and the asymptotic argument have separate roles. In particular the measured 66 out of 198 is not extrapolated.
