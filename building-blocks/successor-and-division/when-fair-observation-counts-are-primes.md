# When fair observation counts are primes

**17 December 2026 · A proposed characterization, a cost bound and finite checks.** Start with a common sequence of ticks and clocks that repeat at different periods. Ask for the fairest possible measurements. Prime numbers appear in the answer even though no primality test is part of the specification.

## 1. An experiment with twelve clocks

A clock of size 5 shows the sequence 0, 1, 2, 3, 4, 0, 1, … . To observe the clocks, write down some whole-number times. At each chosen time read **all** the clocks, from size 1 up to a limit $D$.

We want every continuous stretch of each clock face, including a stretch crossing zero, to receive a fair share of the observations. Take the expected share for uniform sampling and allow rounding to either adjacent integer. For example, on a clock with twelve marks, any run of four marks must get two or three of seven observations. A run of six must get three or four. If a fair share is already an integer it must be attained exactly.

For $D=12$ and between 2 and 12 observations, only **7 and 11** work. Here are two shortest schedules.

| Number of readings | Times, starting at zero | Last tick |
| ---: | --- | ---: |
| 7 | 0, 4, 17, 19, 23, 141, 146 | 146 |
| 11 | 0, 4, 17, 19, 32, 69, 86, 155, 178, 181, 183 | 183 |

For the seven readings, the marks hit on the twelve-clock are 0, 2, 4, 5, 7, 9 and 11, in sorted order. Every four-mark run contains two or three. The much harder part is doing this on **all** twelve clocks at the same times.

Why does 8 fail? On the twelve-clock, each run of three must contain exactly two readings. Sliding by one mark forces the leaving mark and the entering mark to have equal counts. So the counts repeat every three marks. On folding the clock down to size 3, each count must be a multiple of four. No such count can equal two or three, which are the only fair answers on the three-clock.

## 2. A general answer

For positive integers $n,D$ allow an integer list of $n$ times, with repetitions. For a circular interval of $w$ consecutive residues modulo $k$, require the number of observations inside to differ from $nw/k$ by **strictly less than one**. A schedule meeting all these conditions is called balanced here. The exact criterion is
$$
 \boxed{\ \text{A balanced schedule exists}\quad\Longleftrightarrow\quad
       \text{every }k\le D\text{ either divides }n\text{ or is coprime to }n.\ } \tag{1}
$$
The same statement holds for any finite collection of clock sizes closed under taking divisors. There is no bound on the time allowed in this statement. If distinct times are needed we can always add different whole multiples of the common period.

**Necessity.** For a clock $k$ with $g=\gcd(n,k)>1$, put $d=k/g$. Every arc of length $d$ has exactly $n/g$ observations. Sliding that arc one mark at a time makes the individual counts repeat with period $d$. Folding down to clock $d$ adds $g$ identical copies. The resulting counts are multiples of $g$ and differ by at most one, so all must be equal. Therefore the original counts are equal too, forcing $k\mid n$. This includes the case $d=1$.

**Sufficiency.** Let $U$ be the least common multiple of the clocks dividing $n$, and $V$ that of the others. Empty lists have least common multiple one. Then $U\mid n$ and $\gcd(V,n)=1$. Choose an integer $s$ satisfying
$$
 s\equiv1\pmod U,\qquad ns\equiv-1\pmod V.
$$
It exists by the Chinese remainder theorem. Observe at $0,s,2s,\ldots,(n-1)s$. The first group of clocks receives perfectly uniform counts. For each other clock $k$ the residues are the multiset
$$
 \left\{\left\lfloor\frac{jk}{n}\right\rfloor:0\le j<n\right\}.
$$
Indeed multiplying these by $n$ modulo $k$ gives the negatives of the remainders of $jk$ modulo $n$, which run through all integers from 0 to $n-1$. This is also what multiplying the proposed observations by $n$ gives, and $n$ is invertible modulo $k$. The count on the interval $[a,a+w)$ is
$\lceil(a+w)n/k\rceil-\lceil an/k\rceil$, extending the count periodically across the origin. This is within one of $wn/k$ with strict inequality, as required.

The single-clock construction belongs to the theory of [balanced circular words](https://webspace.maths.qmul.ac.uk/o.m.jenkinson/bal3.pdf#page=1). After subtracting the integer part of $n/k$ at each mark we have a binary word. Our extra requirement is that the words on different clocks come from the same integer times. Merely balancing the counts of **single** residues, a condition related to [simultaneous orderings](https://arxiv.org/pdf/1506.02696#page=5), would be easier. Consecutive times do that for every size and every count.

## 3. Where primes enter

For every $D\ge6$ and $2\le n\le D$ the criterion becomes
$$
 \boxed{\quad D/2<n\le D\quad\text{and }n\text{ is prime}.\quad}\tag{2}
$$
* If $2n\le D$, the clock of size $2n$ violates (1).
* For composite $n\ge6$ let $p$ be its smallest prime factor. The clock $k=n-p$ shares $p$ with $n$ but lies strictly between $n/2$ and $n$, so it cannot divide $n$. For $n=4$ use the six-clock instead.
* For a prime above half the limit its only multiple among these clocks is itself.

In particular, if the number of observations is also the largest clock size, **fairness is possible precisely at primes** from size six onward. This identifies a prime by a property of observation times. It is not an efficient way to list primes. The distinction reflects compatibility of multiplication, taking successive times, and folding by division.

### What RH tells us

Let $W(D)$ be the sum of the natural logarithms of the allowed sample counts in (2). Then
$$
 W(D)=\theta(D)-\theta(D/2)=\tfrac12D+O(\sqrt D\log^2 D).
$$
Here $\theta(x)=\sum_{p\le x}\log p$. The bound is a consequence of the [externally established Riemann hypothesis](https://math.mit.edu/~drew/shortgrh/). The bound on $\psi$ there implies the one on $\theta$ since the powers with exponent at least two add $O(\sqrt x\log x)$, by bounding each base prime's total by $\log x$. Conversely the bound on $W$ for all integer $D$ telescopes over repeated floor division by two. The error is a geometric sum of order $O(\sqrt D\log^2 D)$, and restoring the higher powers gives the equivalent bound on $\psi$. Thus the scale of fluctuations in the log-weight of fair choices is itself an equivalent form of RH. The count characterization (1)–(2) is elementary.

## 4. Fairness can take an extraordinarily long time

Suppose $D\ge6$ and $p$ is an allowed sample count in (2). If $t_0,\ldots,t_{p-1}$ are actual times, let $S=\max t_i-\min t_i$. Define
$$
 L=\operatorname{lcm}(1,\ldots,D),\qquad V=L/p,
 \qquad b=\text{least positive residue of }V^{-1}\pmod{p^2}.
$$
Since $p>D/2$, its only appearance in the lcm is one copy. We obtain
$$
 \boxed{\quad 3p^2 S^2\ \ge\ bV+p^2-1.\quad}\tag{3}
$$

| Largest clock | Observations | Lower bound on span in ticks from (3) and distinctness |
| ---: | ---: | ---: |
| 12 | 7 | 32 |
| 20 | 11 | 2,634 |
| 64 | 37 | 2,553,386,502,541 |
| 100 | 53 | 16,409,674,851,450,455,628 |

The first lower bound is weaker than the exhaustive answer of 146. At two microseconds per tick the third bound means over 59 days. This cost concerns actual time between observations. An offline calculation can apply modular offsets without waiting for that duration.

### Proof of the bound

First we need a rigidity fact for $k$ coprime to $p$. In a balanced schedule the prefix counts $A_j$ on marks $0,\ldots,j-1$ satisfy
$$
 \max_{0\le j<k}(kA_j-pj)-\min_{0\le j<k}(kA_j-pj)<k.
$$
This follows by subtracting two prefixes, and conversely gives all arc inequalities including wrapping intervals by complementation. The $k$ deviations have distinct residues modulo $k$, so are $k$ consecutive integers. Rotate the marks to start at the least deviation. Then all prefix deviations lie in $[0,k)$, giving $A_j=\lceil jp/k\rceil$. Thus the observations on this clock are a rotation of the multiset constructed in §2. In particular, after multiplication by $p$, their positions modulo $k$ are a translation of the negatives of $0,\ldots,p-1$, counting repetitions.

Put $T=\sum_{i<j}(t_i-t_j)^2$. For every such $k$, including the even ones, the preceding fact implies
$$
 12p^2 T\equiv 12\sum_{0\le i<j<p}(i-j)^2=p^2(p^2-1)\pmod k .
$$
Cancel $p^2$ and combine all the congruences to get $12T=p^2-1+aV$ with integer $a$. We have $a>0$, since the $p$ times are distinct by the clock of size $p$ and their squared differences sum to at least that for $p$ consecutive integers. Also
$$
 T=p\sum_i t_i^2-\left(\sum_i t_i\right)^2\equiv0\pmod{p^2}.
$$
Indeed the times cover each residue modulo $p$ once and both the first and second power sums of these residues vanish modulo $p$ for $p\ge5$. Consequently $aV\equiv1\bmod p^2$, so $a\ge b$. Finally $T/p^2$ is the variance under a uniform draw from the times. It is at most $S^2/4$ by bounding the mean squared distance from the midpoint. This proves (3).

Even discarding the improvement from $b$, the shortest span satisfies
$$
 \tfrac12\psi(D)-\tfrac32\log p-\tfrac12\log3\ \le\ \log S_{\min}\ \le\ \psi(D),
 \qquad \psi(D)=\log L .
$$
For the upper bound reduce every time modulo $L$. The prime number theorem already makes the cost exponential. RH gives the more precise estimate $|\psi(D)-D|<\sqrt D\log^2 D/(8\pi)$ for $D\ge74$. It does not determine the sharp exponential rate of the shortest span.

## 5. Limits, alternatives and checks

If clocks can be offset separately, simply place the $j$th point at $\lfloor jk/n\rfloor$ on clock $k$. This always achieves balance with no need for a common set of times. If the aim is fairness **in expectation** across repeated trials, [a different construction](the-shortest-fair-random-delay.md) gives polynomial spans for one common random delay. Neither relaxation forces the prime restriction in (2). We have no evidence that an instrument should incur the exponential waiting cost when it does not need the exact common schedule.

The [Python checker](../../certificates/prime-birth/balanced_clocks.py) tested $1\le D\le14$ and $1\le n\le80$. It produced witnesses for 591 pairs. For each of the other 529 it found two clocks for which exhaustive enumeration of all fair single-clock histograms gave incompatible projections. That calculation checks every arc directly. It also tested the prime formulation on 32,630 pairs through $D=256$.

The [integer search](../../certificates/prime-birth/check_clock_span.cpp) gives the [shortest schedules](../../certificates/prime-birth/balanced_clock_spans.csv). For each clock it enumerates all ways a mark could receive either the floor or ceiling of its fair share, keeping only patterns that pass all arc tests. Translation fixes the least time at zero. Each other residue modulo $n$ must be placed exactly once. The search chooses the unplaced residue with fewest options and rejects a time only when it would exceed all surviving patterns on some clock. It checks infeasibility one tick below the reported optimum. The Python code rechecks the winning schedules, including the congruence in (3). For example, adding just clock 13 raises the shortest span for seven observations from 146 to 967.

~~~sh
clang++ -O3 -std=c++17 certificates/prime-birth/check_clock_span.cpp -o /tmp/span
python3 certificates/prime-birth/balanced_clocks.py --span-exe /tmp/span > /tmp/span.csv
cmp /tmp/span.csv certificates/prime-birth/balanced_clock_spans.csv
~~~

These arguments and finite programs are for review. They make no claim of priority or of a new independent proof of RH.
