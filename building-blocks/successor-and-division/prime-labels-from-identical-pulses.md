# Seeing prime labels with identical pulses

**17 December 2026 · Exact argument and finite experiment.** The [probability reconstruction](reading-prime-steps-with-finite-precision.md) uses arithmetic to certify intervals for an unknown optimum. Here is a different experiment. Its input consists only of repeated ticks and the number of available states. The result through 22 states was also obtained by directly stepping the machines, with no sieve.

## 1. The rule

Give every counter one more pulse. When a counter reaches its limit, set it back to zero. Keep just one bit about each counter after each pulse. Has it left its starting state?

Run counters with limits 1 through $N$. For each possible positive number of pulses, form the set of counters that notice a difference from zero. Keep records after 1, 2, 4, 8, 16, … pulses. Stop at the first such checkpoint where an empty set has occurred. Look back at the previous checkpoint.

Among the sets observed by then, keep those that contain no strictly smaller observed set. Read the **smallest counter label** in each of these minimal sets. Compare these first members with those obtained when the ceiling was one smaller.

* If a new member appears and none disappears, name a new direction with its label.
* If one member replaces another, the newcomer inherits the disappearing member's name.
* If the list stays the same, record a gain of 1.

These are all the cases. The inherited name gives the multiplier at that step. For example, 8 replaces 4 and inherits the name 2, then 9 replaces 3 and inherits the name 3. A composite step like 10 changes neither the list nor the inherited names.

## 2. What we saw

| $N$ | Last checkpoint before a common return is observed | First members | Best worst miss probability | Gain |
|---:|---:|---|---:|---:|
| 5 | 32 | 3, 4, 5 | 2/3 | 5 |
| 6 | 32 | 3, 4, 5 | 2/3 | 1 |
| 7 | 256 | 3, 4, 5, 7 | 3/4 | 7 |
| 8 | 512 | 3, 5, 7, 8 | 3/4 | 2 |
| 9 | 2,048 | 5, 7, 8, 9 | 3/4 | 3 |
| 10 | 2,048 | 5, 7, 8, 9 | 3/4 | 1 |
| 13 | 262,144 | 5, 7, 8, 9, 11, 13 | 5/6 | 13 |
| 16 | 524,288 | 5, 7, 9, 11, 13, 16 | 5/6 | 2 |
| 22 | 134,217,728 | 5, 7, 9, 11, 13, 16, 17, 19 | 7/8 | 1 |

The probability in this table comes from the best way to draw a counter setting at random before the run. Its worst case is over discrepancies from 1 to the indicated checkpoint. Even with unrestricted deterministic update rules for each shared seed, a device with $N$ states cannot do better if there is no bound on the common count. This is the same [cycle model](what-every-finite-counter-must-forget.md#1-exact-model-and-the-optimal-error) as before.

The scalar probability by itself gives the number of directions. It is unchanged at 8 and 9. To see the replacement steps this experiment also uses the identities of the smallest detecting counters. That is additional information.

## 3. Why it works at every size

Let $L=\operatorname{lcm}(1,\ldots,N)$ with $N\ge2$. A common return happens for the first time at $L$. The previous dyadic checkpoint $X$ satisfies $L/2\le X<L$. In fact everything below works for **any** integer $X$ in that interval.

For a prime $p\le N$, let $Q_p$ be its highest power through $N$, and write
$$
 A_p=\{d\le N:Q_p\mid d\}.
$$
At difference $L/p$, the counters that notice are exactly $A_p$. This difference is allowed since $L/p\le X$. Conversely every allowed difference $m$ fails to be divisible by at least one $Q_p$, or else $L\mid m$. Thus its detecting set contains at least one $A_p$. These sets are nonempty and pairwise disjoint. Indeed $Q_p>\sqrt N$ since $Q_p^2\ge pQ_p>N$, and two powers of different primes are coprime.

Consequently the minimal sets are precisely the $A_p$, and their first members are the $Q_p$. A prime enlarges the list. A higher prime power replaces the preceding power of that prime. All other steps leave it unchanged. This proves the pulse rule and identifies the gain at $N$ with $\exp\Lambda(N)$.

Let $h$ be the number of minimal sets. Giving equal probability to one representative from each makes the detection probability at least $1/h$ on every allowed difference. Conversely under any distribution on the counters some $A_p$ has probability at most $1/h$. At $L/p$ that is the entire detection probability. Hence the best worst probability of missing is exactly
$$
 V(N,\log X)=1-\frac1h=1-\frac1{\pi(N)}.
$$
Thus the last nonsaturated value at doubling checkpoints determines the prime count without requiring the reader to know the exact common return. Beyond $L$ all counters can be fooled at once.

## 4. Reproduction

From the repository root compile [pulse_only.cpp](../../certificates/prime-birth/pulse_only.cpp) with assertions enabled. The argument 22 runs 268,435,456 ticks in one sweep. The default 18 runs a shorter version.

~~~sh
work=$(mktemp -d)
c++ -std=c++17 -O3 certificates/prime-birth/pulse_only.cpp -o "$work/pulses"
"$work/pulses" 22
~~~

The simulation uses increments, equality tests, resets and bit sets. Repeated patterns are stored only once with their first witness. For each smaller ceiling it projects the recorded patterns onto the first counters. The code checks disjointness of the minimal sets, a witness difference for each and the fact that a plan using their first members detects every allowed difference at least once. It also verifies a common return by the next checkpoint.

**Interpretation.** The reset rule implements periodic counting. It already has divisibility built into its behavior, even though the code contains no operation for division or remainders. The experiment shows how arithmetic structure can be inferred from observable coincidences. It is extremely slow as a method of finding primes, since the number of pulses grows like $\exp((1+o(1))N)$ by the prime number theorem.
