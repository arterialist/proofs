# Building a short random delay for every clock limit

**17 December 2026 · Constructive upper bounds and an integer certificate for review.** The [problem](the-shortest-fair-random-delay.md) is to choose a single nonnegative integer delay, uniform modulo each integer through $D$. Let $S(D)$ denote the least span of its possible values. We give a simple design with leading constant $1/3$ and a finite refinement with
$$
 \boxed{\ \limsup_{D\to\infty} S(D)/D^2\le0.316947222.\ }
$$
The signed lower limit is $3/\pi^2=0.30396355\ldots$. The [positivity argument](why-positive-probabilities-cost-extra-time.md) puts the true lower limit strictly above that. Thus the second design is within 4.3% of the optimum asymptotically, without a finite-$D$ performance claim.

## 1. A design without a computer

Use $[m]_z=1+z+\cdots+z^{m-1}$ and $\Phi_j$ for a cyclotomic polynomial. Each polynomial with nonnegative coefficients is a distribution after dividing by its value at one. Multiplying polynomials adds independent random delays. A factor $[m]_{z^t}$ is one uniform choice among $0,t,2t,\ldots,(m-1)t$.

Take every $D/3<n\le D$. For odd $n$ use a factor $[n]_z$. For even $n$ use $1+z^{n/2}$. Multiply all these factors. Every order $2\le k\le D$ has a multiple $n$ with $n/k$ odd in the chosen interval. Indeed take $n=3^j k$ with $j$ as large as possible. For odd $n$ the factor vanishes at every primitive $k$th root. For even $n$, $k$ is even and the odd quotient gives the same conclusion. This proves exact uniformity on all the clocks.

The span is
$$
 \sum_{\substack{D/3<n\le D\\n\ {\rm odd}}}(n-1)
 +\sum_{\substack{D/3<n\le D\\n\ {\rm even}}}n/2
 =D^2/3+O(D).
$$
For $D=12$, for example, use the odd factors at 5, 7, 9 and 11 and binary choices of 0 or 3, 4, 5, 6 at the four even sizes. The total span is 46. The exact minimum is 45.

## 2. A way to combine clocks with small prime factors

Let $B$ be the set of primes through 23. Separate every $k$ uniquely into $rm$ with all prime factors of $m$ in $B$ and none of the prime factors of $r$ in $B$. Include 1 in both families. Write $\mathcal S$ and $\mathcal R$ for the allowed values of $m$ and $r$, respectively. For each integer $X\ge1$ construct a polynomial $W_X$ with nonnegative coefficients divisible by all $\Phi_m$ for $2\le m\le X$ in $\mathcal S$. Then use
$$
 Q_D(z)=\prod_{\substack{r\le D\\r\in\mathcal R}}
      [r]_z\, W_{\lfloor D/r\rfloor}(z^r).\tag{1}
$$
To check a primitive $k$th root $\xi$ take the factor for its own $r$. If $m=1$, the first factor vanishes for $k>1$. Otherwise $\xi^r$ has exact order $m$ and the second factor vanishes. This proves the necessary divisibility. All the coefficients of $Q_D$ are nonnegative and $Q_D(1)>0$.

### The inner factors

Put $L=600$. For $X\le L$ form
$$
 P_X^B=\prod_{2\le m\le X,\ m\in\mathcal S}\Phi_m .
$$
At each of the 268 allowed orders from 2 through $L$, the [table](../../certificates/prime-birth/smooth_delay.csv) supplies a length $k$ and exponent $e$ making $W_X=P_X^B[k]_z^e$ coefficientwise nonnegative. Between orders keep the previous choice. Before the first use $W_1=1$. The [checker](../../certificates/prime-birth/random_delay.py) recomputes every polynomial product and checks every coefficient, including the interior of each polynomial. The choices were found by trying several lengths and powers, with no optimality requirement.

For $X>L$, start from $W_L$ and multiply one extra factor for each new allowed order $m$. Use $[p]_{z^{m/p}}$, where $p$ is the smallest prime dividing $m$. It vanishes at a primitive $m$th root, has nonnegative coefficients and degree $m(1-1/p)$. This proves the construction beyond the finite table.

## 3. Calculating the cost

Let $f(1)=1$ and for $m\ge2$ let $f(m)=\deg W_m-\deg W_{m-1}$, zero off $\mathcal S$. Some early increments may be negative because we allow a new correction term at each size. The degree in (1) is exactly
$$
 \sum_{m\le D,\ m\in\mathcal S} f(m)
      \sum_{r\le D/m,\ r\in\mathcal R} r
 -\#\{r\le D:r\in\mathcal R\}.
$$
The inner sum through $Y$ is $\alpha Y^2/2+O_B(Y)$ by periodicity with
$\alpha=\prod_{p\in B}(1-1/p)$. Also $\sum |f(m)|/m^2$ converges since the tail is bounded by $\sum_{m\in\mathcal S}1/m=\alpha^{-1}$. Thus dominated convergence gives
$$
 \lim_{D\to\infty}\frac{\deg Q_D}{D^2}
 =\frac{\alpha}{2}\sum_{m\in\mathcal S}\frac{f(m)}{m^2}.
$$
Only finitely many rational operations are required. For the tail rule applied to all $m>1$, group the reciprocal sums by smallest prime and use geometric series. The limit is
$$
 \frac{\alpha}{2}\left(
 1+\sum_{p\in B}\frac1p\prod_{\substack{t\in B\\t>p}}(1-1/t)^{-1}
 +\sum_{\substack{m\in\mathcal S\\2\le m\le L}}
 \frac{f(m)-m(1-1/p_{\min}(m))}{m^2}\right).
$$
The expression is $0.316947221009\ldots$. The [program](../../certificates/prime-birth/random_delay.py) checks a rational bound and also verifies every residue sum for the constructed distributions at nine test limits, including 625, where both parts of the rule are used.

~~~sh
python3 certificates/prime-birth/random_delay.py --test-universal > /tmp/delays.csv
cmp /tmp/delays.csv certificates/prime-birth/shortest_delays.csv
~~~

The mathematical upper bound uses no hypothesis about zeta zeros. A system optimizing computation, memory, random bits or jitter could make a different choice. We optimize only the maximum delay minus the minimum.
