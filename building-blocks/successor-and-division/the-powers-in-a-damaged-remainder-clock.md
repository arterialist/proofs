# The prime powers in a damaged remainder clock

**17 December 2026 · Research draft for review.** These arguments concern the range of a particular mathematical instrument. They make no assumption about how often a physical sensor fails. We do not claim priority.

## What survives when the damage grows?

Put one dial at each period from 1 through $N$. Imagine that some dials lose their signal, and others can give any reading at all. If the number we can no longer rely on grows in proportion to the whole bank, how long before two different times can look the same?

Write $r=e+2t$ for $e$ known erasures and $t$ arbitrary errors. Put $k=N-r$. The [exact range calculation](periods-that-can-withstand-a-bad-reading.md#2-the-exact-range-with-arbitrary-bad-readings) says that the repeat controlling the answer is
$$
 D(N,k)=\min_{\substack{S\subseteq\{1,\ldots,N\}\\ |S|=k}}\operatorname{lcm}(S)
       =\min\{m\ge1:\tau_N(m)\ge k\},\qquad
 \tau_N(m)=\#\{d\mid m:1\le d\le N\}.
$$
The second description counts how many dials would come back to zero at time $m$. With good readings accurate to $\delta<1/4$ of a common tick, the guaranteed span is any length strictly below $D-2\delta$.

The very same question arises in a check of two exact computations. If their answers differ by $m$, exactly $\tau_N(|m|)$ out of $N$ choices of a divisor give equal remainders. See [Grigoriev and Tenenbaum, §§1–2](https://tenenb.perso.math.cnrs.fr/PPP/multiplication.pdf#page=2) for the probabilistic multiplication test and the leading exponent in this problem. We study the smaller corrections to that exponent.

Here is a way of isolating what one layer of arithmetic contributes. First pay once per prime, no matter how many copies are used. Then charge for the second copy too. Then the third. At the end, pay the full cost. The unit of cost is $\log p$ per copy of $p$, exactly the increment in the [original counting experiment](../../ORIGINAL_IDEA.md). Each time we change the price we let the worst case rearrange itself.

**Result in plain language.** The second copy matters on a square-root scale, the third on a cube-root scale, and so on. Each creates two costs. One is the cost of the copies themselves. The other is what we have to spend on new primes to make up for the dials that no longer return to zero. For the squares, the two costs are asymptotically equal. Ignoring either one loses half the answer.

## 1. A hierarchy of prices

For $j=1,2,\ldots,\infty$ let
$$
 L_j(N,k)=\min_{\tau_N(m)\ge k}\sum_p\min(v_p(m),j)\log p .
$$
Here $v_p(m)$ is the number of copies of $p$ in $m$. Thus $L_\infty=\log D$. Define
$$
 \Psi(x,z)=\#\{1\le d\le x:\text{every prime dividing }d\text{ is at most }z\},
 \qquad y=\min\{z\ge1:\Psi(N,z)\ge k\}.
$$
The integer 1 is always included. The cheapest first layer uses the smallest primes, so $L_1=\theta(y)=\sum_{p\le y}\log p$. We justify this below.

**Proposed theorem.** Let $N\to\infty$ and $k/N\to a$ for any fixed $0<a<1$. For every fixed positive integer $j$,
$$
 \boxed{L_\infty-L_j\sim\left(1+\frac1j\right)((j+1)y)^{1/(j+1)}.} \tag{1}
$$
This also gives the leading term of $L_{j+1}-L_j$ because the next remainder has smaller order. In particular
$$
 \log D=\theta(y)+(2\sqrt2+o(1))\sqrt y
       =\psi(y)+(2\sqrt2-1+o(1))\sqrt y. \tag{2}
$$
Here $\psi(y)$ is the log of the least common multiple through $\lfloor y\rfloor$. The prime number theorem gives $\psi(y)-\theta(y)\sim\sqrt y$. Formula (1) compares **separately optimized** prices. It would be incorrect to stack successive leading terms and claim a series with an error below the last term.

No RH estimate is used in (1). The location $y$ itself uses primes. A [second calculation](the-waves-in-a-damaged-remainder-clock.md) replaces it by a prediction that needs no list of primes. That is where RH becomes useful.

## 2. Preliminaries about divisors

Write $\rho$ for the Dickman function, equal to 1 on $[0,1]$ and satisfying $v\rho'(v)=-\rho(v-1)$ for $v>1$. It is positive and strictly decreasing after 1, with limit 0. Let $u>1$ be defined by $\rho(u)=a$. The classical fixed-parameter smooth-number estimate gives
$$
 \log N/\log y\to u,\qquad A=\rho(u-1)>0 .
$$
Indeed for any fixed $v>1$ we have $\Psi(N,N^{1/v})/N\to\rho(v)$, so one can squeeze $y$ from both sides. We also use $\Psi(x,z)/x\to\rho(v)$ whenever $x,z\to\infty$ and $\log x/\log z\to v$ is finite. See [Hildebrand and Tenenbaum, §1](https://www.numdam.org/item/JTNB_1993__5_2_411_0.pdf#page=5). In particular $N/y$ grows as a fixed positive power of $y$ up to subpower factors.

One can restrict the search to divisors of $\operatorname{lcm}(1,\ldots,N)$, by taking a greatest common divisor with that integer. In a minimizer saturate any exponent that reaches a finite cap $j$, making it $\lfloor\log N/\log p\rfloor$ at no extra cost. The exponents $e_p$ can be taken nonincreasing as the primes increase. To see this, suppose $p<q$ and $e_p<e_q$. Exchange the exponents. A former divisor whose exponent at $q$ exceeds $e_p$ is sent to the smaller divisor obtained by exchanging its two exponents. All other divisors are fixed. This is injective since the moved divisors now have exponent at $p$ above $e_p$. The price strictly decreases unless both exponents were already at least the cap, which saturation rules out for such an inversion. Redundant powers beyond the ceiling can always be discarded. This proves the claim about $L_1$.

Write $P$ for the last prime used, and $T_\ell$ for the last prime with exponent at least $\ell$, using 1 for an empty layer. We have $P\ge y$. For any fixed cap, including infinity,
$$
 L_j\sim y,\qquad P\sim y.
$$
In fact, use every prime up to $(1+\epsilon)y$ once and grant all powers through $N$ at primes up to $y^{3/5}$. The number missed among the smooth integers through $N$ at this new cutoff is $O(N/y^{3/5})$ by summing $N/p^2$. The gain from new primes is $\gg_\epsilon N/\log y$, since the integers with largest prime $p$ are counted by $\Psi(N/p,p)\sim A N/p$ uniformly there. The full price is at most $\theta((1+\epsilon)y)+O(y^{3/5}\log N)$. Now let $\epsilon$ tend to zero and use the prime number theorem and the lower bound $\theta(P)$. In particular $T_2=o(y)$ for caps of at least two.

Every fixed prime has exponent tending to infinity after saturation. Otherwise a fixed missing power $p^h$ would eliminate $\Psi(N/p^h,P)\sim a N/p^h$ integers, whereas $\Psi(N,P)-k=o(N)$. Consequently
$$
 \sum_{p\le P} p^{-e_p-1}=o(1),\qquad
 0\le \Psi(x,P)-\tau_x(m)\le x\sum_{p\le P}p^{-e_p-1}. \tag{3}
$$
The first assertion uses domination by $p^{-2}$. Thus the count of allowed multipliers up to $x$ is $(A+o(1))x$ uniformly whenever $x\asymp N/y$. Excluding multiples of a fixed number of primes tending to infinity costs $o(x)$ as well.

## 3. Where the layers end

For every fixed $\ell\ge2$ up to the cap, we claim
$$
 T_\ell\sim(\ell y)^{1/\ell}. \tag{4}
$$
Here the eligibility of a layer is governed by the number of multiples it adds per unit of log cost. To justify this comparison with integer choices, use finite exchanges of several primes at once.

Suppose along a subsequence that $T_\ell$ exceeds $\gamma y^{1/\ell}$ by a fixed relative margin, where $\gamma^\ell>\ell$. Choose fixed positive integers $m_0,b$ with
$$
 m_0/\gamma^\ell < b < m_0/\ell .
$$
Choose $m_0$ primes $p\sim\gamma y^{1/\ell}$ below $T_\ell$, and reduce their exponents to $\ell-1$. Such primes exist by the prime number theorem. Each loses at most $\Psi(N/p^\ell,P)=(A+o(1))N/(\gamma^\ell y)$ divisors. Add the next $b$ primes above $P$. Each new prime $q$ recovers at least $(A+o(1))N/y$ divisors by multiplying it by divisors of the unchanged part, excluding all changed primes as in (3). The recovered sets are disjoint. We have increased the count, while the saving in price is at least $(m_0/\ell-b+o(1))\log y>0$. This contradicts minimality.

Conversely suppose that $T_\ell$ falls short of $\gamma y^{1/\ell}$ by a fixed relative margin with $\gamma^\ell<\ell$. Use induction starting with $T_1=P\sim y$. We can choose $m_0$ primes $p\sim\gamma y^{1/\ell}$ whose exponents are precisely $\ell-1$. Choose
$$
 m_0/\ell < b < m_0/\gamma^\ell .
$$
Remove the last $b$ primes, all $\sim y$ with exponent 1 since $T_2=o(y)$. Each costs at most $(A+o(1))N/y$ divisors. Add one copy of each selected $p$. Multiplying $p^\ell$ by divisors from the unchanged part avoiding all changed primes gives disjoint new sets of size $(A+o(1))N/(\gamma^\ell y)$ each. Again the count goes up and the price goes down. All powers added are below $N$ for large $N$. This proves (4).

## 4. The direct cost and the replacement cost

Fix $j$ and put $s=((j+1)y)^{1/(j+1)}$. For the **full** minimizer the price of all copies after the first $j$ is
$$
 \sum_{\ell>j}\theta(T_\ell)=s+o(s). \tag{5}
$$
Indeed the first term has this size by (4). The remaining terms together cost at most $(\log N/\log 2)\theta(T_{j+2})=o(s)$.

We need a count for the copies that become free at price $j$. The prime number theorem and partial summation give
$$
 \sum_{p>s}p^{-(j+1)}\sim \frac1{j s^j\log s}.
$$
In either minimizer $T_j/s\to\infty$ by (4) and the result for $P$. Consider allowing the $(j+1)$st copy for primes from a lower cutoff $\sim s$ up to $T_j$, where they previously had exactly $j$ copies. The number of divisors gained from these powers is
$$
 (A+o(1))\frac{N}{j s^j\log s}. \tag{6}
$$
Here and below this counts integers through $N$. For an upper bound use $\Psi(N/p^{j+1},P)$ per prime. For a lower bound use multiples of $p^{j+1}$ by the previously allowed divisors through $N/p^{j+1}$ coprime to $p$. For $p\le Cs$ with fixed $C>1$, these two counts are each $(A+o(1))N/p^{j+1}$ by (3). Pair overlaps are at most $N(\sum_{p\gg s}p^{-j-1})^2$, negligible. The tail $p>Cs$ costs a proportion $O(C^{-j})$ by the same prime sum. Let $C$ grow. This argument also applies to the reverse operation of forbidding the copies when all higher copies had been free, by the same upper bound and the same lower bound with multipliers from the restricted system. Condition (3) persists after this truncation since only growing primes were changed and all fixed primes remain saturated or have exponents tending to infinity.

Start from the full minimizer. Reprice it with cap $j$, saving (5), then grant all free higher powers. This gives at least (6) extra divisors from $T_{j+1}<p\le T_j$. Remove the largest
$$
 b_-=\left\lfloor(1-\epsilon)\frac{y}{j s^j\log s}\right\rfloor
$$
primes in the support, where $0<\epsilon<1$ is fixed. They are all $\sim y$, since their number is $o(y/\log y)$. Removing a prime $q$ loses at most $\Psi(N/q,P)=(A+o(1))N/y$ divisors, even if all of its powers were free. The count remains feasible, and the saving from these primes is at least $(1-\epsilon+o(1))s/j$, since $s^{j+1}=(j+1)y$ and $\log y\sim(j+1)\log s$.

For the reverse comparison start from the minimizer with cap $j$. Keep all powers at $p\le s^\eta$ with $j/(j+1)<\eta<1$. Keep $j+1$ copies for $s^\eta<p\le s$ and truncate to at most $j$ copies above $s$. These modifications cost $s+o(s)$ over $L_j$ when repriced in full. All primes through $s$ already had at least $j$ copies and $(j+1)$st powers there are below $N$. Extra copies at the small primes cost at most $O(s^\eta\log N)$. The loss is bounded by (6) from $p>s$ and at most
$$
 N\sum_{p>s^\eta}p^{-j-2}=o\left(\frac{N}{s^j\log s}\right)
$$
from further powers in the intermediate band. Add the next
$$
 b_+=\left\lceil(1+\epsilon)\frac{y}{j s^j\log s}\right\rceil
$$
primes after $P$, each once. They are all $\sim y$. Use the truncated old system for multipliers, so the new sets are disjoint, each of size $(A+o(1))N/y$. This restores feasibility at price $(1+\epsilon+o(1))s/j$ for the new primes.

The two comparisons, followed by $\epsilon\downarrow0$, prove (1).

## 5. Exact checks and a warning about scale

For 24 dials, 6 arbitrary faults leave $k=12$. The first repeat is 120. The dials that return to zero then are precisely
$$
 1,\ 2,\ 3,\ 4,\ 5,\ 6,\ 8,\ 10,\ 12,\ 15,\ 20,\ 24 .
$$
The successive minimum products $\exp L_j$ are 30, 60 and 120, with no further change. At $N=100,k=50$ they are 2,310, 69,300, 138,600 and 277,200 for caps 1 through 4. The full minimum is 720,720. Its prime support now includes 13, which was absent at the first four prices.

Run [power_prices.py](../../certificates/prime-birth/power_prices.py) with Python 3.10 or later and assertions enabled. The program searches nonincreasing exponent vectors with integer comparisons. A second search closes all subsets under lcm without assuming anything about their exponents. They agree for all 231 pairs $(N,k)$ through $N=21$ at caps 1 through 4 and at full price.

The table gives the actual difference divided by the prediction in (1) at $k=N/2$. A ratio of 1 is exact agreement.

| $N$ | $y$ | Cap 1 | Cap 2 | Cap 3 | Cap 4 |
|---:|---:|---:|---:|---:|---:|
| 24 | 5 | 0.219 | 0.187 | 0 | 0 |
| 100 | 11 | 0.612 | 0.487 | 0.480 | 0.343 |
| 500 | 29 | 0.876 | 0.980 | 0.711 | 0.615 |
| 1,000 | 43 | 0.925 | 1.051 | 0.945 | 0.758 |
| 2,000 | 71 | 0.885 | 1.012 | 1.035 | 0.957 |

At 24 dials the estimate for the first difference is more than four times the actual difference. Even at 2,000 dials this ratio has moved away from 1 since the previous row. Neither monotonicity nor a finite error guarantee follows from (1).

## 6. What this tells us about the original intuition

The problem exposes a difference between asking whether a number can be built and asking how much information an observation carries. The new reading at 9 is assembled from two copies of 3. Even though 3 was already available, the cost of protecting the extra copy must be counted. In a long damaged bank its effect includes the expense of replacing the readings that depend on it.

There is an important qualification. The result describes the worst-case **repeat**, before period calibration, sampling costs and decoding time. It gives no guarantee that a physical apparatus can use an exponentially long span. For a small design the [finite calculation and its calibration limit](periods-that-can-withstand-a-bad-reading.md#6-decoding-a-reading-and-checking-the-boundary) are more helpful.
