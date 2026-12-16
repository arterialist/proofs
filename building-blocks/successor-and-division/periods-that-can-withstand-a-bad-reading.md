# Periods that can withstand a bad reading

**17 December 2026 · Measurement model, proposed design theorem and exact checks.** This is a direct use of [the original idea about counting and division](../../ORIGINAL_IDEA.md). The test on [measured room responses](hearing-delay-through-repeating-measurements.md) has important failures. The mathematical guarantee depends on assumptions about the readings.

## 1. Six dials

Imagine watching six rotating dials. Each can tell you how far it is into its current turn. None tells you how many turns it has completed. A tick is the same duration on all of them. One dial may be completely wrong, and every other dial may be off by up to a fifth of a tick in either direction.

Suppose we may use each whole-number period from 1 to 14 at most once. How long can we reliably measure from a known start?

| Periods used | Readings | Guaranteed error at most 0.2 ticks on any closed interval shorter than |
|---|---:|---:|
| The six longest, 9, 10, 11, 12, 13, 14 | 6 | 1,259.6 ticks |
| **5, 7, 8, 9, 11, 13** | **6** | **2,519.6 ticks** |
| Every period from 1 through 14 | 14 | 2,519.6 ticks |
| Best possible choice of five | 5 | 629.6 ticks |

The second list contains the highest available power of each prime. The new information that arrived at 8 and 9 matters. Six is the minimum number of readings for this guarantee. Four different six-element sets attain it.

**Why it matters in practice.** The phase of a repeating signal measures part of a cycle. Combining several cycles is a standard way to measure larger displacements or delays. For examples see [Falaggis, Towers and Towers on multiwavelength interferometry](https://wrap.warwick.ac.uk/id/eprint/97977/7/WRAP-algebraic-solution-multi-wavelength-interferometry-Towers-2014.pdf) and [this review of optical length measurement](https://pmc.ncbi.nlm.nih.gov/articles/PMC11767278/). The arithmetic here can help choose periods and decide when to return an answer in a calibrated system. Actual hardware may constrain the possible frequencies or have noise in units of phase, temperature drift or several simultaneous interfering paths. The distances in these formulas are in common ticks. No conversion to metres can be assumed without a measurement model.

There is a large literature on robust Chinese remaindering. See [Li Xiao on simultaneous small and unrestricted errors](https://udspace.udel.edu/items/85fca4d9-4131-4634-a4d7-6569ec88eb93), [Xiao and coauthors on the geometry](https://arxiv.org/abs/1708.04089) and [Guo and Xia on unequal tolerances](https://arxiv.org/abs/2609.22615). The separation argument below uses elementary residue-code distance and small-error rounding. Our focus is the additional optimization for a bank of **distinct selectable integer periods through a ceiling**. No priority or independent review is claimed.

## 2. The exact range with arbitrary bad readings

Use $M$ positive integer periods $m_i$. The underlying value $x$ is real, restricted to a known closed interval of length $R$. Reading $y_i$ is good if
$$
 \min_{j\in\mathbb Z}|x-y_i-jm_i|\le\delta,\qquad 0\le\delta<1/4 .
$$
Allow up to $t$ arbitrary readings at unknown positions, $2t<M$. Put
$$
 D=\min_{|S|=M-2t}\operatorname{lcm}(m_i:i\in S). \tag{1}
$$

**Range criterion.** An estimator with error at most $\delta$ for every allowed input exists exactly when
$$
 R<D-2\delta . \tag{2}
$$

Indeed two feasible truths have at least $M-2t$ readings good in common. Their difference is within $2\delta$ of an integer multiple of each of these periods. These integers must all coincide, since $4\delta<1$. A nonzero common multiple has magnitude at least $D$. Thus under (2) any two feasible truths differ by at most $2\delta$, and the midpoint of the smallest and largest is within $\delta$ of every possibility.

For sharpness take truths 0 and $D-2\delta$, translating if necessary. On a minimizing set $S$ report $-\delta$ modulo each period, which fits both. Divide the remaining readings into two groups of $t$, giving exact values for the first truth on one group and for the second on the other. Both truths are feasible and their separation exceeds $2\delta$. No answer works for both.

For instance with the six highlighted periods, the readings in increasing period order
$$
 (4.8,\ 6.8,\ 7.8,\ 8.8,\ 0.6,\ 0)
$$
fit both 0 and 2,519.6. Each truth needs just one arbitrary reading. This is the reason for the strict inequality.

If $e$ additional channels can be erased with their locations known, use $r=2t+e$ in place of $2t$ in (1) for the worst-case guarantee. In the lower construction erase $e$ of the complement, and in the upper argument compare the two truths on surviving readings. We use $r=2t$ in the program.

## 3. Selecting periods under a ceiling

Let $N\ge4$ and allow a subset of $1,\ldots,N$, with no repeats. Write
$$
 L=\operatorname{lcm}(1,\ldots,N),\qquad
 Q_p=\max\{p^j:p^j\le N\},\qquad L=\prod_{p\le N}Q_p .
$$
For $r\ge1$ suppose at least $r$ primes are greater than $N/2$ and at most $N$. Let $U$ consist of the $r$ largest primes through $N$, and let $h=\min U$. Let
$$
 B=\{p:Q_p>h,\quad Q_p>p\}.
$$

**Theorem 1.** The largest achievable value of (1) is
$$
 D_*=\frac{L}{\prod_{p\in U}p}. \tag{3}
$$
Every design attaining it uses at least $\pi(N)$ readings. A design using $\pi(N)+|B|$ readings always suffices. Use all $Q_p$ and one additional period $p$ for each $p\in B$. If $r=0$, just the maximal powers attain the full repeat $L$ with the minimum $\pi(N)$ readings.

**Proof.** Adding a period cannot decrease (1), since a surviving set contains enough old periods to meet the old guarantee. In the full bank drop $U$. Each of these primes occurs only in its own period. Conversely if a prime power no longer divides the lcm of the survivors, the period equal to that power must itself have been removed. Each lost layer $p^j$ costs a factor $p$. There are at most $r$ lost layers, and the $r$ largest such factors in the full bank are exactly the members of $U$. This proves (3).

Every maximal power must be represented. Otherwise, if the missing power is outside $U$, drop all available members of $U$ and complete to $r$ drops. The remaining lcm divides $D_*$ but misses a required power. If some member of $U$ is absent, one of the $r$ drops can also remove the unique period representing the largest power of two, which exceeds $N/2$ and is composite for $N\ge4$. Again the guarantee fails. Two distinct maximal powers cannot be represented by the same period. For $p<q$, the product $Q_p Q_q$ exceeds $N$ since $Q_p p>N$ and $Q_q>p$. This proves the lower bound, including the simple case $r=0$.

For the stated design the loss from a removed maximal power outside $U$ is at most $h$ unless it is in a pair $Q_p,p$ with $p\in B$. If just $Q_p$ is dropped, the loss is at most $N/p\le N/2<h$. If both are dropped, the loss is $Q_p\le N\le h^2$. A drop of a member of $U$ costs exactly that prime. The product of all losses is at most $\prod_{p\in U}p$ since each unused member of $U$ is at least $h$. This proves the upper bound on the number needed.

At $N=12$ with one bad reading the maximal powers alone give only $280$ for (1), versus $360$ for the full bank. Adding period 6 to $5,7,8,9,11$ suffices, using one period to back up both 2 and 3. At $N=14$ no backup is needed. At $N=24$ the nine periods $5,7,9,11,13,16,17,19,23$ already give $D=12{,}252{,}240$.

### When a prime square forces a whole extra reading

**Theorem 2.** If $h\ge N/\sqrt2$, a design attains $D_*$ exactly when

1. every $Q_p$ divides some period, and
2. for each $p\in B$, some period other than $Q_p$ is divisible by $p$.

In particular, for $N=p^2$ with $p$ prime and $r>0$ under the hypothesis, at least $\pi(N)+1$ readings are necessary.

**Proof.** Necessity of the second condition follows by dropping $Q_p$ together with the largest $r-1$ primes. There is only one possible period carrying $Q_p$, since $Q_p>h>N/2$. Losing the whole factor $Q_p>h$ defeats (3).

For sufficiency choose a representative period for each maximal power and a backup for each required $p$. No backup can be a member of $U$ or another maximal power in the exceptional list, as those can occur only as the periods themselves. Bound the loss using these representatives, ignoring any additional protection. A lost exceptional representative whose backup survives costs at most $h$. Group remaining lost exceptional representatives by their chosen lost backup. If that backup supports $s\ge1$ of them, it may also carry its own maximal power $Q_q$, which has $q$ distinct from their base primes. This own power is at most $N/2^s$ by divisibility, counting it as 1 if none. The loss of the group of $s+1$ dropped periods is at most
$$
 N^{s+1}/2^s\le h^{s+1}.
$$
Other drops outside $U$ cost at most $h$ each. As before the total loss is at most the product of $U$.

At $N=p^2$, the distinct backup for $p$ cannot carry any other maximal power. Every $Q_q>\sqrt N$, since $Q_q^2\ge q Q_q>N$. This proves the final assertion.

## 4. Counting the extra periods

Under the hypothesis of Theorem 2, assign one slot to each $Q_p$. A required backup for $b\in B$ can be carried in that slot by multiplying its period by $b$, if the result is at most $N$. Several distinct backup factors may share a slot if their product fits. An additional slot starts at 1. The smallest number of additional slots making this possible is exactly the excess over $\pi(N)$. Indeed any successful design can be reduced to these assignments by retaining one representative for each $Q_p$ and assigning one witness to each backup. Conversely there is no accidental repetition of periods in this construction. Two representative slots cannot coincide. A slot carrying only backup factors is squarefree with all its prime factors in $B$, so represents no maximal power, and distinct nonempty additional slots have disjoint factors.

**Corollary.** Fix $r\ge1$ and take $N$ sufficiently large. Use the prime squares $p^2\in(h,N]$. Assign as many of their bases $p$ as possible to distinct primes $q>\sqrt N$ with $pq\le N$. If $d$ are left without a partner, the exact minimum is
$$
 \boxed{\pi(N)+\lceil d/2\rceil.} \tag{4}
$$
To find $d$, take the $p$ in decreasing order, giving each the smallest unused $q$ that fits. If none fits, leave this $p$ unmatched. Indeed a smaller $p$ can use every slot available to a larger one, so the greedy choice follows by an exchange.

Here $h/N\to1$ by the prime number theorem. Each such $p$ is $(1+o(1))\sqrt N$. Its backup can fit alongside another maximal power only if that power is a prime $q>\sqrt N$, since a maximal power of exponent at least two exceeds $N^{2/3}$. This last bound follows from $q^{k+1}>N$ and $k/(k+1)\ge2/3$. At most one square backup fits in any representative slot, and at most two in any additional slot. This proves the lower bound. Pair up the unmatched bases arbitrarily, since any two have product at most $N$. Any other required backup is a prime at most $N^{1/3}$. It can be paired with any unused prime in $(\sqrt N,2\sqrt N]$ for large $N$. There are enough by the prime number theorem. Only $o(\sqrt N/\log N)$ slots were used by the squares by $h/N\to1$, and the number of smaller backup bases is at most $N^{1/3}$. This proves (4).

**Interpretation.** At $N=p^2$ a transition can require a whole extra channel, even though no new prime has appeared at that step. The prime $p$ was already known and $p^2$ can be built from it. The new need is for a reading independent enough to back up what is lost if the period $p^2$ fails. With one bad reading the minimum jumps from 9 at a ceiling of 24 to 10 at 25. It can also **go down** as the ceiling rises. For three bad readings, at 142 the minimum is 35. At 143 it is 34, because $11\times13=143$ can now carry the extra factor 11. Both ceilings have 34 primes and the same repeat. These small examples use Theorem 2 and the exact packing calculation, independently of the asymptotic proviso in (4).

## 5. What RH adds to this design calculation

All the finite decisions above use elementary arithmetic. For fixed $r$, (3) and the [prime-power count](counting-projection-and-tensors.md) give
$$
 \log D_*=\psi(N)-\sum_{p\in U}\log p
 =\psi(N)-r\log N+o(1),\qquad
 \psi(N)=N+O(\sqrt N\log^2 N).
$$
The final estimate is the RH bound, see [Sutherland's checks](https://math.mit.edu/~drew/shortgrh/). This links the original clock to the logarithm of the available range. At a small ceiling the exact integers are more informative.

There is also a statement about how frequently (4) needs an extra reading. **Among integers $N\le X$ there are at most $O_r(X^{3/4}\log X)$ exceptions to the minimum $\pi(N)$** for fixed $r$. Here is one derivation using the [short-interval mean-square estimate under RH](many-arithmetics-with-one-count.md#3-the-prime-input).

Work first with $Y<N\le2Y$. If an extra reading is needed, there is a prime square $s=p^2$ in $(h,N]$, by (4). In particular $s\in[Y/2,2Y]$ for large $Y$, and $(s,N]$ contains fewer than $r$ primes. Let $G_s$ be the distance to the $r$th prime after $s$. We have $G_s\ll_r\sqrt Y\log^2 Y$ by the displayed RH estimate, since higher powers in this range contribute $O(\log^4 Y)$ on an interval of this length. For example squares alone have spacing comparable to $\sqrt Y$, and for the other exponents use the same lower spacing and $O(\log Y)$ possible exponents. Thus $N-s<G_s$.

Take $H=Y^{1/4}\log^2 Y$. The squares with $G_s\le H$ cover at most $O(H\sqrt Y/\log Y)$ possible ceilings by the prime number theorem. For $D\ge H$ in a dyadic sequence up to the maximum, consider squares with $D<G_s\le2D$. In each interval $[s,s+D]$ fewer than $r$ primes occur. For starting points in $[s,s+D/2]$, windows of length $D/2$ have deviations in $\psi$ of order at least $D/4$, allowing for the higher powers above. Such starting intervals overlap at most $O(1+D/\sqrt Y)$ times by the spacing of squares. The mean-square bound therefore gives
$$
 \#\{s:D<G_s\le2D\}\ll_r (1+D/\sqrt Y)Y\log^3 Y/D^2.
$$
Multiplying by $2D$ and summing costs $O_r(Y\log^3 Y/H+\sqrt Y\log^4 Y)$. With the small gaps and summation over dyadic $Y$ this proves the assertion. It is an upper bound on the number of exceptional ceilings. Every sufficiently large prime square is exceptional by Theorem 2. This calculation keeps the number of faults fixed. It does not cover a fixed fraction of faulty readings.

## 6. Decoding a reading and checking the boundary

The [exact implementation](../../certificates/prime-birth/phase_periods.py) takes rational readings and bounds. Try a candidate set of $M-t$ good readings and anchor one, say $y_0$. If they fit, write $x=y_0+n+e$ with $n$ an integer multiple of $m_0$ and $|e|\le\delta$. For every other good reading the unique possible integer offset is $k_i=\operatorname{round}(y_i-y_0)$ because $2\delta<1/2$. Require
$$
 n\equiv k_i\pmod{m_i},\qquad
 |e-(y_i-y_0-k_i)|\le\delta .
$$
Intersect the real intervals and solve the integer congruences, allowing common factors. This gives all feasible values for the chosen subset as translates of an interval by one integer progression. First and last possible translates give its extremes in the search window, without scanning the whole range. Take the extrema over all subsets. No feasible truth means the assumed model is incompatible with the readings. The subset enumeration is intended for few faults.

Run both files from the repository root, with Python 3.10 or later and assertions enabled.

~~~sh
python3 certificates/prime-birth/phase_periods.py
python3 certificates/prime-birth/fewest_periods.py
~~~

The first compares 10,368 decisions with exhaustive grids containing all endpoints. It checks 89 full banks against the construction and produces pairs of indistinguishable truths at equality. It enumerates all subsets of 1 through 14 with at least three elements, and tests 768 endpoint perturbations with a half-turn fault. The [second program](../../certificates/prime-birth/fewest_periods.py) checks the design characterization on every eligible subset for the ceilings up to 17 where Theorem 2 applies with one fault. It solves the packing problem for larger examples, including 25, 49 and 128. These are checks on finite cases.

**Scale calibration.** The numbers in §1 are usable only in the stated noise model. Suppose a nominal period $m$ is actually $m(1+\eta)$, $|\eta|\le d<1$, and a reported fraction of a cycle is converted back to ticks using $m$. On $0\le x\le R$ the resulting circular error is at most $Rd/(1-d)$ before any other noise. With additional noise at most $\delta_0$ it is enough that $\delta_0+Rd/(1-d)\le\delta$. For example at 50 parts per million and $\delta_0=0.05$ this stays below $0.2$ through 2,519 ticks. The same calibration would not justify multiplying the range by thousands. A common unknown scale error cannot be removed by agreement of the dials alone, since scaling all actual periods and the true delay by the same factor preserves all phases.
