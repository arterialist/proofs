# One reading for each new prime, through 1,024

**17 December 2026 · A recovery argument and an interval computation for review.** We asked how much of a curve has to be read before the changes in the division clock are known. The calculation uses the [externally checked RH](https://math.mit.edu/~drew/shortgrh/) and [Suzuki's explicit formula](https://arxiv.org/pdf/2206.03682#page=1). The general rule for choosing measurements needs neither.

## 1. What we saw

Take a list of 100,000 positive zeta frequencies. Round each to seven places. At each request the instrument combines many waves and gives one **number rounded to five places**, the slope of a corrected curve in a chosen gap. We asked for 172 numbers. This recovered all 1,023 changes of the clock from 2 through 1,024, including 172 new directions, 26 repeats and 825 unchanged steps.

The [earlier local test](reading-a-thousand-steps-from-zeros.md) read one window at every integer. Why can we now skip so many? The size of each first jump carries information about **where** it happened. The measurement adds up jump sizes. Division by the number of jumps gives a way to choose the next measurement. This uses the arithmetic structure twice.

### One actual decision

We already knew 2, 3, 5 and 7. The readings after 7 and 29 were 2.92623 and 8.32023. Subtract them and remove the contributions of the known repeats 8, 9, 16, 25 and 27. This leaves about 4.07613. Only **six** new jumps could make that amount. Their average size was about 0.67935.

Here the possible jump size decreases with position. At 18 it is 0.68127, and at 19 it is 0.67550. At least one jump must therefore be on each side of the cut after 18. The next reading there was 5.83233. The subsequent splits recovered 11, 13, 17 on the left and 19, 23, 29 on the right.

All decisions can be replayed from the [decimal log](../../certificates/prime-birth/prime_interval_queries.csv). The number of primes, their locations and the number of repeats were not given to the search. It did know the response law for an event and how a first event generates repeats at its powers. Every other integer in a block was allowed as a possible new event. There was no sieving by the earlier primes.

### The cost being counted

One reading means one evaluation of a filtered sum using 98,117 retained positive frequencies. The spectrum and known background have to be supplied. The arithmetic of all 1,023 possible weights is cheap by comparison. This is an experiment in which information survives projection. Ordinary prime sieving is far faster. Reading fewer slopes does not mean fewer than 172 inputs overall, compression of a prime table in bits, or a lower bound for algorithms with other kinds of access.

## 2. A general measurement rule

On a finite ordered set of positions, suppose event $i$ is either absent or contributes a known positive weight $f_i$. The observed quantity is a running sum, with possible pointwise errors of absolute size at most $\epsilon$. Subtracting two readings gives a block sum with error at most $2\epsilon$. Known extra contributions may be removed before the following procedure.

Split the positions into consecutive blocks. In each block require the following.

1. The weights are strictly monotone, and consecutive values differ by more than $4\epsilon$.
2. For each $r$ from zero to one less than the block length, the sum of the $r+1$ **smallest** weights exceeds the sum of the $r$ **largest** by more than $4\epsilon$.

Both properties pass to subsets. In particular it is harmless to strike out the locations of identified repeats.

**Claim.** If the total number of events is $m$ and $E$ initial blocks are empty, all locations can be found in exactly $m+E$ running-sum readings by the procedure below. Here the leftmost initial total is known, and block endpoints are shared. The procedure does not need to know $m$ or $E$.

For a block, read the total at its right end. The second condition separates the possible ranges of total mass for consecutive counts even after allowing error. Thus the count $r$ is known. If it is zero, stop. If it is one, the first condition leaves just one possible location.

For $r\ge2$ compare the observed mass divided by $r$ with the weights. The true average is at least $(r-1)\delta/2$ away from each extreme occupied weight, where $\delta$ is the smallest spacing. Indeed the successive occupied weights differ by at least $\delta$. The mean error is at most $2\epsilon/r$. Therefore the estimated mean is strictly between the extreme occupied weights. By monotonicity it gives a cut between two nonempty pieces, with either choice at equality to an interior weight. One reading at the cut supplies both new totals. Every subtotal is obtained by differencing its own two endpoints, so errors do not accumulate through the tree.

A binary tree with $r$ singleton leaves has $r-1$ splits. Counting the original endpoint gives $r$ readings in a nonempty block and one in an empty block, as claimed. An empty block known in advance could sometimes be skipped. We charge the reading here.

## 3. Why prime jumps meet the rule

Write $F(t)$ for [the squared rotation distance divided by two](where-the-rotations-change-direction.md) and $B$ for its known background. At $t_n=\log(n+1/2)$, the slope of $B-F$ is
$$
 A(n)=\sum_{j\le n}\frac{\Lambda(j)}{\sqrt j}.
$$
A new direction at $j$ has weight $f(j)=\log(j)/\sqrt j$. A repeat at $p^a$ contributes $\log(p)/\sqrt{p^a}$. In any stage $[l,u]$ with $u<l^2$, all repeated powers have bases found before the stage. Thus we can subtract their known contributions exactly, up to interval arithmetic roundoff.

Use the stages $[2,3],[4,7],[8,63],[64,1024]$. The derivative $f'(x)=(2-\log x)/(2x^{3/2})$ explains the break between 7 and 8. The smallest adjacent spacing within the stages exceeds $0.0000752$. We use $\epsilon=0.000017$. Extend each initial block greedily while condition 2 holds, testing all positions even before known powers are removed. The program checks the separations with intervals.

| Stage | Initial blocks | New directions | Empty blocks | Readings |
| --- | ---: | ---: | ---: | ---: |
| 2–3 | 1 | 2 | 0 | 2 |
| 4–7 | 1 | 2 | 0 | 2 |
| 8–63 | 3 | 14 | 0 | 14 |
| 64–1,024 | 14 | 154 | 0 | 154 |

That zero in the empty column is an observation. Our first run isolated 8 as its own stage, followed by 9–80 and 81–1,024, and used 173 readings. We folded 8 into the decreasing region and repeated the whole verification. The new stage boundaries were chosen after the first run. Nothing in the argument guarantees exactly one reading per prime at every cutoff.

## 4. Larger ranges and a lower bound

Suppose the same running-sum instrument is available through $N$, accurate to $c\log N/N^{3/2}$ for a sufficiently small constant $c>0$. This is a requirement on the instrument, with no claim that a fixed list of 100,000 frequencies meets it as $N$ grows.

Then **$\pi(N)+O(\sqrt N)$ readings suffice**. To see this, use a fixed number of initial positions followed by the dyadic ranges $[X,2X)$, truncating the last. Repeated powers always have smaller bases than the start of a large range. On the range, $|f'|$ is bounded above and below by constant multiples of $\log X/X^{3/2}$, giving condition 1. Use blocks of length at most $\eta\sqrt X$, with all but the last at the integer part of that length. Writing $a$ for the smallest weight and $v$ for the spread in a block of length $s$, the gap in condition 2 is at least
$$
 a-sv\ \ge\ \frac{\log X}{\sqrt{2X}}-C s^2\frac{\log X}{X^{3/2}} .
$$
This works for a fixed sufficiently small $\eta$. The total number of blocks is $O(\sqrt N)$ by geometric summation. By the prime number theorem the excess over one per prime is a vanishing fraction. The proof uses no information about small prime gaps.

### When is one per event necessary?

Consider unknown binary events on a line. The weights are known and the instrument permits only running totals, each with error at most $\epsilon$. The decoder must work on **every** subset of at most $m$ positions. This model deliberately leaves out any prior knowledge that would identify the positions arithmetically.

Put $m$ events at $p_j=p_1+3(j-1)$. Move any adjacent pair inward by one place each. The new positions are distinct. For twice differentiable weights the change in their combined mass is at most $2\sup|f''|$ by comparing two integrals of $f'$ over unit intervals displaced by two. Suppose this is at most $\epsilon$. On the original exact transcript, unless a prefix ends in $[p_j,p_{j+1}-1]$, the altered pair can give exactly the same replies within the allowed errors. This applies also to adaptive decisions, which would then follow the identical path. Those $m-1$ required intervals are disjoint. Deleting the last event forces a further query at or after $p_m$. Thus $m$ queries are necessary.

* In the actual block 841–940, all 100 candidate positions satisfy the two conditions with $\epsilon=0.000017$, and $|f''(x)|=|3\log x-8|/(4x^{5/2})<2\cdot10^{-7}$. The worst-case cost in this unknown-subset model is **exactly $m$** for $1\le m\le34$. The left boundary total may be known exactly.
* On $[N/2,N]$, with the precision above and $1\le m\le\lfloor N/6\rfloor$, the same lower bound holds for large $N$ since $\sup|f''|=O(\log N/N^{5/2})$. Together the two bounds give a ratio tending to one when $m/\sqrt N\to\infty$.

This argument does not rule out fewer evaluations for actual primes, for smaller errors, for access to the individual frequencies in other combinations, or for noiseless exact real numbers.

## 5. How one reading is certified

Use the same [100,000 sign checks, independent zero count and decimal rounding](reading-a-thousand-steps-from-zeros.md#5-checking-the-source-and-reproducing-the-run) through $T=74921$. All positive ordinates are above 14. After rounding to seven places each observed $y$ differs from its true $\gamma$ by at most $\Delta=5.4\cdot10^{-8}$.

Convolve 14 copies of the uniform probability density on $[-h/14,h/14]$ with $h=1/2050$ to get $K$. Its Fourier transform is $w(y)=(\sin(yh/14)/(yh/14))^{14}$. The window about $t_n$ misses all integer logarithms for $2\le n\le1024$. In particular $h<\log(1025/1024.5)$. Thus smoothing the slope of $B-F$ there leaves it unchanged. Interchanging the uniformly convergent rotation series with integration against the derivative of the kernel and then integrating by parts gives
$$
 A(n)=\int K(v)B'(t_n+v)\,dv
      -2\sum_{\gamma>0}w(\gamma)\frac{\sin(\gamma t_n)}{\gamma}.
$$
The smoothed series converges absolutely. This argument avoids differentiating an unsmoothed infinite series term by term at a hinge.

### Background and tail

For $x=n+1/2$, evaluate
$$
 B'(t_n)=2\sqrt{x}+\frac12\!\left(\frac{\Gamma'(1/4)}{\Gamma(1/4)}-\log\pi\right)
   +\sum_{j\ge1}\frac{x^{-2j-1/2}}{2j+1/2}.
$$
Stopping at 31 costs less than $10^{-24}$ by the geometric tail from $x\ge2.5$. On the windows, $e^{-2t}<1/5$ and $e^t<1025$, so $|B'''(t)|\le\sqrt{1025}/2+\sum_{j\ge1}(2j+1/2)5^{-j}<40$. By evenness and the variance of $K$, replacing the average by its center costs at most $40h^2/(6\cdot14)$.

By the [signed mass identity](reading-a-thousand-steps-from-zeros.md#2-the-test-function) the remaining sum over both signs of $1/(1/4+\gamma^2)$ is bounded above by
$$
 R=2+\gamma_{\rm E}-\log(4\pi)-2\sum_{\rm measured}\frac{1}{1/4+(y+\Delta)^2}
   <0.00004413 .
$$
For $v\ge Th/14>2.61$ the absolute sine quotient is below $1/4$. From 2.61 to $\pi$ use its decrease, from $\pi$ to 4 use $(v-\pi)/v$, and beyond 4 use $1/v$. Bound thirteen factors by $1/4$ and the last by $14/(\gamma h)$. The unobserved slope contribution is at most
$$
 R\left(1+\frac{1}{4T^2}\right)\frac{14}{h}\,4^{-13}<1.89\cdot10^{-8}.
$$

### Measured frequencies and rounded replies

The transform $w$ is $h$-Lipschitz by its integral representation. Vary the weight first, then the sine and the reciprocal separately. The total error from the measured frequencies is at most
$$
 \Delta\left(h\sum_y\frac{2}{y-\Delta}
 +\left(\log(1025)+1/14\right)\sum_y\frac{2w(y)}{y}\right).
$$
The script bounds this by $3.588\cdot10^{-6}$. It discards terms with $2w(y)/y<10^{-14}$ and adds their summed bound of less than $1.1\cdot10^{-11}$. Together with the previous allowances, the error before rounding is below $0.0000038$. Arb radii of the computed finite values are below $10^{-15}$. Rounding to five places adds at most $0.000005$. The total of less than $0.0000088$ fits comfortably inside the search allowance of $0.000017$.

### Enough frequencies for the larger-range argument

The instrument required by §4 can itself be specified asymptotically. Use $h=1/(2(N+1))$, take $m$ the least even integer at least $4\log_2 N$, and measure the positive ordinates through $T=2m/h$. The windows still avoid all corners. The bound on the background error becomes $O(\sqrt N h^2/m)$, which is $o(\log N/N^{3/2})$. For the tail, use $|\sin u/u|\le1/2$ for $u\ge2$ on $m-1$ factors and $1/u$ on the last, together with the bounded signed mass. This gives $O((m/h)2^{-m})$.

For completeness the needed frequency count follows from the same identity. At $t=1/Y<\log 2$ there are no hinges, so $F(t)=B(t)=O(t\log(1/t))$ as $t$ tends to zero. For the series in $B$, split at $j=1/t$ and bound $1-e^{-v}$ by $\min(1,v)$. In $F$ each positive ordinate up to $Y$ contributes at least a constant times $Y^{-2}$, since $1-\cos v\ge v^2/4$ for $0\le v\le1$. Thus their number is $O(Y\log Y)$. Summing over dyadic ranges gives $\sum_{\gamma\le T,\ \gamma>0}1/\gamma=O(\log^2 T)$.

Consequently an ordinate error $o(N^{-3/2}/\log^2 N)$ suffices by the preceding perturbation estimate. The remaining rounding and numerical errors must fit the chosen allowance for a reading. This uses $O(N\log^2 N)$ input frequencies to support $\pi(N)+O(\sqrt N)$ slope evaluations. The two counts play different roles.

## 6. Reproduction and comparisons

The [program](../../certificates/prime-birth/read_prime_intervals.py) uses Python 3.10 or newer with python-flint 0.9.0. Download the [Odlyzko table](https://www-users.cse.umn.edu/~odlyzko/zeta_tables/zeros1.gz) as `zeros1.gz`. The digest is checked before parsing. Run from the repository root.

~~~sh
python3 certificates/prime-birth/read_prime_intervals.py zeros1.gz /tmp/prefix.csv --verify-zeros
cmp /tmp/prefix.csv certificates/prime-birth/prime_interval_queries.csv
~~~

The full run checked all 100,000 sign intervals, the total count and the spectral estimates. After reconstruction, direct least-common-multiple updates checked every gain. The largest observed discrepancy of a rounded total was below $0.00000499$. The file then supplied the entire second search without reevaluating the waves. Omitting `--verify-zeros` skips the expensive sign and count checks.

Recovering sparse events from aggregate information has substantial precedent. [Vetterli, Marziliano and Blu](https://bigwww.epfl.ch/publications/vetterli0201.html) recover signals with a finite rate of innovation, including streams of impulses. [Nested exact count tests](https://arxiv.org/pdf/1407.2283#page=4) and the [noisy monotone model](division-and-the-cost-of-a-reading.md) give related measurement costs. Here a single weighted prefix can distinguish both a count and a location. The sharp cost comparison above is restricted to the specified instrument, noise and signal class. We make no priority claim.
