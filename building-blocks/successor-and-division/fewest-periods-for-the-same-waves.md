# Fewest periods for the same waves

**17 December 2026 · Proposed finite theorem and exhaustive small checks.** This uses the [interaction order model](how-many-readings-make-a-wave.md), with a separate optional test of [distance measurement after bad readings](periods-that-can-withstand-a-bad-reading.md). The proof is a draft. No independent review or priority claimed.

With every dial from 1 to 1,000 available, ask what signals we can reproduce exactly as a sum of terms, each using at most 167 dials. There are 168 independent prime directions. Replacing the thousand dials with the 168 highest prime powers loses some of these signals. **172 dials suffice, and no smaller set works.** The same 172 also keep the best possible repeat distance when one reading may be wrong. These are two separate guarantees. We only require reproduction of the signals with healthy dials.

## 1. Setup and two easy ends

Write $U=\{1,\ldots,N\}$, $h=\pi(N)$, $L=\operatorname{lcm}(U)$ and $Q_p$ for the largest power of prime $p$ through $N$. Let $A$ consist of these $h$ powers. A bank $D\subseteq U$ retains order $r$ when $V_r(D)=V_r(U)$. By the [Fourier description](how-many-readings-make-a-wave.md#1-what-we-allow) this means that every divisor of the lcm of at most $r$ periods from $U$ divides the lcm of at most $r$ periods from $D$. In particular each $Q_p$ must divide some period of $D$ when $r\ge1$. We call such a period a representative of $Q_p$. Distinct powers in $A$ cannot share a representative, since all exceed $\sqrt N$.

Retention at $r$ implies retention at every larger order. With products of spaces meaning the span of pointwise products, put $W=V_1(D)$ and $V=V_1(U)$. Both contain constants. If $W^r=V^r$ and $r\ge1$, then
$$
 W^{r+1}=V^r W=V(V^{r-1}W)\supseteq V W^r=V^{r+1}.
$$
The reverse inclusion is automatic.

For $r\ge h$ the minimum is $h$ by taking $A$. For $1\le r\le 1+\pi(N)-\pi(N/2)$ the minimum is $\lceil N/2\rceil$. All periods above $N/2$ suffice since every smaller one divides some such period. Each prime above $N/2$ is compulsory. For any other $m>N/2$, ask for the frequency of order $m$ times $r-1$ distinct such primes. Each prime demands its own period. Only one slot remains for a multiple of $m$, which can only be $m$ itself.

## 2. The last order before the full space

Take $N\ge3$ and $r=h-1$. Put
$$
 q=\min_p Q_p,\qquad t=\lfloor N/q\rfloor,\qquad
 u_p=\max\{p^j:p^j\le t\}\quad (p\le t).
$$
Here $q$ is the first prime above $\sqrt N$. For $N\ge64$ this follows from Bertrand's postulate and the bound $Q_p>N^{2/3}$ when $Q_p$ is composite, since $Q_p p>N$. In this range $(t+1)^3>N$ because $q<2\sqrt N$. Direct integer checks for $3\le N<64$ give the same two facts, with $N=9$ the sole exception to the cube inequality.

Call prime powers strictly between $t$ and $q$ the powers in the gap. Form all products of two of them of different base primes that are at most $N$. Retain just the divisibility-maximal products, a set $G$. For instance at $N=1{,}000$ we have $q=37$, $t=27$, gap powers $29,31,32$ and $G=\{899,928,992\}$.

**Criterion.** A bank retains order $h-1$ exactly when it satisfies all three conditions.

1. Every $Q_p$ divides some period.
2. For every $p\le t$ there is some other prime $s$ with $u_pQ_s$ dividing a single period.
3. Every $g\in G$ divides a single period.

**Necessity.** The first condition is immediate from the requirement at each $Q_p$. For the second, test the order $(L/Q_p)u_p$. There are still $h$ active directions. Two must share a period, and no two unmodified $Q_s$ can share. The full bank can meet this demand since $u_p q\le N$ and $q$ has a different base. Hence (2) is forced. For (3) replace two maximal powers in $L$ by the gap powers giving $g$. Neither gap power can fit alongside any remaining maximal power, since $(t+1)q>N$. Thus the only way to save a period is to use the specified pair.

**Sufficiency.** An order with an absent direction is already covered. For a full set of $h$ active directions, if one local order is at most $t$, it divides the corresponding $u_p$ and can share with the partner given by (2). Otherwise, to be attainable with $h-1$ periods some two must fit in one period. Neither can reach $q$ since both exceed $t$. Their product divides a member of $G$, so (3) suffices.

## 3. The exact price

Match as many $u_p$ as possible with distinct $Q_s$ subject to $u_pQ_s\le N$. Call the maximum number $\nu$. The same-base case never fits since $p Q_p>N$. Process the $u_p$ from largest to smallest, giving each the smallest unused $Q_s$ if it fits. This is optimal because every later demand can use every representative now eligible. Interchanging a match or transferring a later one loses nothing.

**The minimum number of periods** is
$$
 \boxed{\begin{aligned}
 |D|_{\rm fixed}&=h+\pi(t)+|G| &&\text{if }A\subseteq D,\\
 |D|_{\rm free}&=h+\pi(t)+|G|-\nu &&\text{if representatives may be multiples}.
 \end{aligned}} \tag{1}
$$

To see the lower bounds, different demands in (2) of the criterion need different periods. They could share only the same $Q_s$, but $u_pu_b>t$ for distinct bases through $t$, since each exceeds $\sqrt t$. A gap product cannot share a period with any $Q_s$. For a base already in the product one would still have to fit a gap power of the other base, and for a new base the bound is stronger. Two distinct maximal gap products cannot share either. With at least three bases that would need $(t+1)^3\le N$, and at $N=9$ there is just the single maximal product 6. With only two bases, the lcm would be a larger eligible product, contradicting maximality.

When keeping $A$, none of its periods supplies (2) or (3). Otherwise select one representative per $Q_s$. The demands of (2) met on those chosen periods give a matching, proving the second lower bound. For attainment use the matched products in place of the corresponding $Q_s$, add $u_p q$ for every unmatched demand, and add $G$. Use no replacements in the fixed case.

At $N=14$ replace 5 by 10 and add 12. This gives **7, 8, 9, 10, 11, 12, 13**. At $N=1{,}000$ start with $A$, remove
$$
 37,\ 41,\ 43,\ 47,\ 53,\ 59,\ 61,\ 67
$$
and insert
$$
 469,\ 671,\ 767,\ 799,\ 817,\ 848,\ 899,\ 925,\ 928,\ 943,\ 992,\ 999 .
$$
Of the nine demands through 27, the powers 25 and 27 can each pair only with 37. A matching of size eight follows from the displayed construction. The three gap products are compulsory. Hence 172 is sharp. Keeping $A$ literally takes 180.

## 4. Also keeping the best distance after bad readings

Allow $f\ge1$ arbitrary errors and let $b$ be the $2f$th largest prime through $N$. Suppose $2f<h$ and $b\ge N/\sqrt2$. Under these hypotheses [the fault criterion in Theorem 2](periods-that-can-withstand-a-bad-reading.md#when-a-prime-square-forces-a-whole-extra-reading) requires all maximal powers to be represented. For each $p$ with $Q_p>p$ and $Q_p>b$, a second period divisible by $p$ is also necessary and sufficient in addition to representation. The full bank's repeat after $2f$ deletions is $L$ divided by the product of the $2f$ largest primes. This is the quantity governing the range, since two possible truths can disagree about which $f$ channels have failed.

For such a $p$ through $t$, the second period is already supplied by (2) of the criterion. Otherwise $t<p\le\sqrt N<q$. The prime $p$ is in the gap and gets a second period from (3) whenever it has a gap partner of another base with product through $N$. If it has none, a separate period is mandatory. It cannot be supplied on any other maximal power since $p>t$. It cannot be supplied on a required gap product, which would immediately give a partner. At most one such unpaired prime can occur because two would fit together. Thus to **either** formula in (1) add exactly one if such an unpaired exceptional prime exists, and zero otherwise. The extra period can be $p$ itself.

| Ceiling $N$ | Prime directions | Minimum retaining $A$ | Minimum free | Minimum free plus full range with one bad reading |
| ---: | ---: | ---: | ---: | ---: |
| 14 | 6 | 8 | 7 | 7 |
| 24 | 9 | 11 | 9 | 9 |
| 25 | 9 | 12 | 10 | 10 |
| 30 | 10 | 12 | 11 | 12 |
| 49 | 15 | 20 | 18 | 18 |
| 100 | 25 | 29 | 26 | 26 |
| 121 | 30 | 34 | 31 | 32 |
| 1,000 | 168 | 180 | 172 | 172 |
| 10,000 | 1,229 | 1,254 | 1,229 | 1,229 |
| 100,000 | 9,592 | 9,657 | 9,594 | 9,594 |

At 30 the extra reading is 5. The largest powers 25 and 27 exceed the second-largest prime 23. Only 3 already gets its extra witness through the demands up to $t=4$. At 1,000 the repeat in the last column is $L/(991\cdot997)$. That astronomical range assumes perfectly calibrated integer periods and [bounded error in ticks](periods-that-can-withstand-a-bad-reading.md#6-decoding-a-reading-and-checking-the-boundary). There is no suggestion that a real 172-channel instrument would attain it.

## 5. Checks and scope

Run [the integer construction and exhaustive checks](../../certificates/prime-birth/fewest_frequency_periods.py) with Python 3.10 or later and assertions enabled.

~~~sh
python3 certificates/prime-birth/fewest_frequency_periods.py
~~~

For $3\le N\le16$ the program compares every subset of periods 2 through $N$ at every positive order up to $h$, using only unions of sets of divisors of lcms. Period 1 can be omitted. It checks the minimum in each version of (1), the two easy ends, monotonicity and, when applicable, the extra requirement for a single bad reading. For the tabulated examples through 1,000 it also checks the repeat by dropping every possible pair. Checks on finite examples do not establish the theorem at larger ceilings.

[What happens when more than one reading has to be saved?](the-price-of-leaving-out-more-readings.md) The same demand now needs several possible partners. A choice that saves a reading on its own may compete for a partner when several savings are required simultaneously.
