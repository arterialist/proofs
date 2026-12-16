# Which remainder should a counter check?

**17 December 2026 · Exact finite tests and a proposed asymptotic result.** This is a measurement-design example. The finite guarantees involve integer arithmetic and probability. They do not require RH.

## 1. Two counters, one short reading each

Suppose two devices count pulses. They were meant to see the same number. They agree on one setting before they start and keep only a small changing state. At the end they compare that state. A difference in states proves that the counts disagree. Equal states may hide a discrepancy.

Give each counter at most **1,000 states**. Assume that any actual discrepancy is smaller than $2^{64}$, and that the numbers of pulses are independent of the shared random setting. Every pulse is identical. Each changes the counter by the same rule. The devices have no external tick index or extra changing memory.

Here is a design. There are 168 primes through 1,000. For each, keep its highest power through 1,000. For instance 2 gives 512, 3 gives 729, and 31 gives 961. Choose one of these 168 periods with probability approximately proportional to its number of bits. Store a counter that increments by one, rolling over at the chosen period. The setting is read-only and shared. A 16-bit random index, fixed for the run, chooses the setting.

| Rule for choosing a period | Worst chance that a discrepancy goes unnoticed |
|---|---:|
| Uniform on 1 through 1,000 | $447/1000=44.70\%$ |
| Uniform on the best subset of primes, 113 through 997 | $8/139=5.7554\%$ |
| **Weighted maximal powers, exact 16-bit selection** | **$2921/65536=4.4571\%$** |
| Lower bound for any shared-seed counter in this model | $1/26=3.8462\%$ |

For example, the 16-bit design misses a difference of 18,405,028,076,209,187,317 for exactly 2,921 of the 65,536 settings. No smaller or larger allowed nonzero difference does worse. The large improvement over uniform sampling shrinks considerably against a well-chosen prime baseline. Even the best possible counter under these rules could reduce the worst miss probability by at most another **0.611 percentage points**.

The state count excludes the read-only setting and the cost of distributing it. A period through 1,000 fits in 10 bits and the state fits in another 10. The setting can be shared among many pairs. If many comparisons use the same setting, their failures can be correlated. Long counts are a mathematical stress test. No one had to send $2^{64}$ pulses through a device.

## 2. Why division is forced by adding one

The lower bound allows each setting to choose **any** deterministic update of at most 1,000 states. After 999 identical pulses, the state must be on a cycle. Every further multiple of its period returns to that state. A readout that merges some states can only conceal more differences. This elementary observation also occurs in [Demaine and coauthors on separating words, §1](https://arxiv.org/pdf/1103.4513#page=2).

The [program](../../certificates/prime-birth/which_remainder.py) supplies 26 positive differences, all smaller than $2^{64}-999$. Every period from 1 through 1,000 divides at least one of them. Thus for **every setting** at least one pair of counts, 999 and 999 plus one of these differences, has identical state. Average over the settings. The 26 probabilities of missing a difference sum to at least 1, so one of them is at least $1/26$. Both totals in each pair even fit within unsigned 64-bit range.

This is a limit on a whole class of machines. It requires that equal counts are always accepted as equal. Even if a second machine or a final comparison procedure is more capable, it cannot distinguish two identical states from the first machine when the other input stays fixed. See [the general counting theorem](what-every-finite-counter-must-forget.md) for the link to RH.

## 3. Why the sampling rule works

Let the maximum period be $N$, and let $q_p$ be the largest power of $p$ through $N$. Put
$$
 L=\operatorname{lcm}(1,\ldots,N)=\prod_{p\le N}q_p,
 \qquad\psi(N)=\log L.
$$
In ideal sampling give period $q_p$ probability $\log q_p/\psi(N)$. If the discrepancy is $m\ne0$, its missed periods have product dividing $|m|$ because the powers are pairwise coprime. Thus
$$
 \Pr(\text{miss}\mid m)
 =\frac{\sum_{q_p\mid m}\log q_p}{\psi(N)}
 \le\frac{\log |m|}{\psi(N)}.
$$
The numerator measures exactly how much of the original information about division is consistent with this discrepancy. When $|m|<2^{64}$ and $N=1000$, the ideal bound is below 4.451%. The implementable table above rounds the probabilities and is checked separately.

There is a related interpretation for two **fixed possible delays** with a known separation and a single fresh phase reading. If good readings have circular error at most $\delta<1/4$ tick and the separation exceeds $2\delta$, both delays can fit one reading only if their separation is within $2\delta$ of a positive integer multiple of the chosen period. At most one integer lies that close. If it exists, apply the same bound to that integer. This is a test of a pair of hypotheses. Recovering a distance from many possibilities needs the [full range argument](periods-that-can-withstand-a-bad-reading.md).

## 4. Exact implementation and controls

The programs require Python 3.10 or later, with assertions enabled, and use the standard library.

~~~sh
python3 certificates/prime-birth/which_remainder.py
python3 certificates/prime-birth/tiny_counters.py
~~~

The first creates the 16-bit table using integer bit lengths and largest remainders. Count tickets at each period. To find the largest possible missed ticket count, store the least product needed to buy each total. Each period can be used once. A total is feasible exactly when its least product is below the discrepancy limit. This works because the periods are pairwise coprime. The calculation is checked against all discrepancies and tickets in 102 small cases. The program also checks the witness at every setting for each row below.

For the uniform prime baseline, at fixed cardinality the largest primes maximize the product of each initial segment in increasing order. Thus no other subset of the same size has a smaller worst miss count. Search the cardinalities. For uniform sampling over every period, invert the [minimum repeat table](the-powers-in-a-damaged-remainder-clock.md#5-exact-checks-and-a-warning-about-scale). Uniform random prime and uniform integer checks have a long history. See [the Oxford fingerprinting notes](https://www.cs.ox.ac.uk/people/varun.kanade/teaching/CS174-Fall2012/fingerprint.pdf) and [Grigoriev and Tenenbaum](https://tenenb.perso.math.cnrs.fr/PPP/multiplication.pdf).

| State limit | Discrepancy below | All periods | Best uniform prime subset | Weighted powers |
|---:|---:|---:|---:|---:|
| 64 | $2^{16}$ | 34/64 | 3/13 | 11658/65536 |
| 256 | $2^{32}$ | 120/256 | 5/44 | 5781/65536 |
| 1,000 | $2^{64}$ | 447/1000 | 8/139 | 2921/65536 |
| 1,024 | $2^{64}$ | 453/1024 | 8/143 | 2840/65536 |
| 2,000 | $2^{128}$ | 1031/2000 | 15/256 | 2922/65536 |

The [second program](../../certificates/prime-birth/tiny_counters.py) checks every transition function and every starting state through five states, 16,739 combinations. It checks the 168 rollover counters and the following alternative.

### When the original totals are available

If both devices already have the full 64-bit totals, they can perform a substantially better check with the same 16-bit shared index and a 10-bit response. Write each total in base 997. Use the digits as coefficients of a polynomial of degree at most 6, with the units digit constant. Evaluate modulo 997 at $z=\lfloor997i/65536\rfloor$ for the shared index $i$. Distinct totals differ by a nonzero polynomial modulo this prime. It has at most six roots. Each argument gets at most 66 settings, giving at most $396/65536=0.60425\%$ misses. The program constructs two totals attaining it by taking a polynomial with six of the heaviest arguments as roots. The witness is 1,946,657,481,698,311,059 against 0.

This comparison changes the engineering recommendation. Use the small rollover counter when the device must update on identical events with very little changing memory, or when it can only make periodic measurements. If the complete digital inputs are available, the polynomial check is preferable on this metric. Access to the digits changes what the device is allowed to do. Neither comparison measures elapsed device time, energy use or actual hardware failures.

## 5. Why the weighted rule approaches the best possible choice

Allow arbitrary real sampling probabilities. Let $V(N,Z)$ be the smallest achievable worst miss probability over all settings of the counter when $1\le |m|\le e^Z$ and the common offset of the counts can be any nonnegative integer. By the cycle argument this is exactly the smallest worst miss probability over distributions on periods $1,\ldots,N$.

**Proposed asymptotic guarantee.** If both $Z$ and $N/Z$ grow at least as fixed positive powers of $N$, then
$$
 V(N,Z)\sim \frac Z{\psi(N)} .
$$
This covers the regimes in [the calculation of the zeta waves](the-waves-in-a-damaged-remainder-clock.md#4-changing-the-question-from-time-to-reliability). The result concerns ideal sampling. A fixed number of random bits would eventually be insufficient as $N$ grows.

**Proof.** The upper bound is §3. For the lower bound it suffices to cover all periods by the divisor sets of at most $(1+o(1))\psi(N)/Z$ positive integers with log at most $Z$. The argument of §2 then applies. Let $T=\lfloor\min(Z^{1/2},N^{1/3})\rfloor$.

First handle all periods having a prime factor $p>N/T$. Include $\operatorname{lcm}(1,\ldots,T)$ in each covering integer. This costs $\psi(T)=o(Z)$. Pack the primes above $N/T$ into successive groups by multiplying until one more would exceed the log budget $Z$. Every finished group except possibly the last uses at least $Z-\psi(T)-\log N$ in log primes. The number of groups is at most
$$
 1+\frac{\psi(N)}{Z-\psi(T)-\log N}.
$$
The remaining factor of a period containing one of these primes is at most $T$. This covers every such period, and the base covers all periods through $T$.

Any remaining period above $T$ can be written $ab$ with $T\le a\le N/T$. If a prime factor is at least $T$, take it. Otherwise accumulate prime factors until reaching $T$, when their product is below $T^2\le N/T$. For a dyadic group $D\le a<2D$ starting at $T$, we have $1\le b\le N/D$. Divide each of these two lists into blocks of $h=\lfloor Z/(2\log N)\rfloor$ entries. For every pair of blocks use the product of all entries of both, counting an entry twice if present in both. This integer has log at most $Z$ and covers every product from the pair. The total number over the dyadic groups is
$$
 \ll\sum_D(D/h+1)(N/(Dh)+1)
 \ll N\log N/h^2+N/(Th)+\log N=o(N/Z).
$$
The last estimate uses the polynomial growth assumptions. The prime number theorem gives $\psi(N)\sim N$. This proves the assertion.

The [sharper result for larger discrepancies](what-every-finite-counter-must-forget.md) gives a bounded error in log size when $Z$ is a fixed fraction of $N$. It is that precision which allows the optimized counter itself to reveal the prime fluctuations.
