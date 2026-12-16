# The first different integer count

**17 December 2026 · Exact finite example with two checks.** Imagine a counter that reports how many products can be made up to the current whole number. The counter is perfectly accurate and never misses a step. Could it still be concealing which building blocks were used?

Yes. Here are two lists with the **same first 42,380,427,149,454 readings**. The next reading differs by one. One step later, the totals agree again. The underlying products differ long before the counter can tell. Everything in this finite example can be checked with integers.

## The two recipes

Start with all the ordinary primes. Remove 101. Replace 10,477 and 19,225,981 by their square roots. Make one more replacement, different in the two recipes.

| System | Last prime replaced by its square root |
|---|---:|
| A | 371608932331963783 |
| B | 371608932331963789 |

Call these last primes $R<S$. Count distinct products of nonnegative whole powers of the building blocks, including the empty product 1. Squaring proves all the products within either list are distinct. The systems are examples of [Pavlenkov's construction](https://arxiv.org/abs/2611.37453) with finite lists of replacements and the single deletion as in his §5.

| Cutoff | Total A | Total B |
|---:|---:|---:|
| 42,380,427,149,454 | 42,380,427,149,453 | 42,380,427,149,453 |
| **42,380,427,149,455** | **42,380,427,149,455** | **42,380,427,149,454** |
| 42,380,427,149,456 | 42,380,427,149,456 | 42,380,427,149,456 |

The products that first cross a whole-number boundary differently are $69522\sqrt R$ and $69522\sqrt S$. The first lies about $0.000001795$ below the middle cutoff, the second about $0.000340342$ above it. At this magnitude two neighboring double-precision floating point numbers are $0.0078125$ apart. Rounding both products to the nearest such number would hide the split.

## Four pairs of fractions certify the entire prefix

Put $U=\{1,10477,19225981,201430602937\}$, consisting of the products of subsets of the two common primes being replaced. The list for A is the disjoint union of

* $n\sqrt u$ for $u\in U$ and positive integers $n$ not divisible by 101,
* $n\sqrt{u R}$ for the same $u,n$.

Indeed the even powers of any square root reproduce all powers of the original prime. The odd powers contribute one extra square root. B has the same description with $S$ in place of $R$.

Every term that can differ arrives earlier in A. Its contribution to the difference is never negative. At an integer cutoff $j$, the two totals differ exactly when some allowed $u,n$ satisfy
$$
 \sqrt{uR}<j/n<\sqrt{uS}.
$$
Thus we seek the **least numerator** in one of four narrow intervals. Here are four outer brackets $a/b<c/d$.

| $u$ | $a$ | $b$ | $c$ | $d$ | Least numerator |
|---:|---:|---:|---:|---:|---:|
| 1 | 41217924997992 | 67615 | 1162502151463 | 1907 | 42380427149455 |
| 10477 | 5303718555382 | 85 | 62833465709055 | 1007 | 68137184264437 |
| 19225981 | 539931538346141 | 202 | 408958046371087 | 153 | 948889584717228 |
| 201430602937 | 4103902720787923 | 15 | 6292650838541482 | 23 | 10396553559329405 |

In each row the following checks require only multiplication and comparison of integers,
$$
 bc-ad=1,\quad a^2<uR b^2,\quad uS d^2<c^2,\quad
 uR(b+d)^2<(a+c)^2<uS(b+d)^2,\quad 101\nmid b+d.
$$
Every fraction $j/n$ strictly between the outer brackets has positive integers $c n-dj$ and $bj-an$. Hence
$$
 j=a(cn-dj)+c(bj-an)\ge a+c.
$$
The checks show the mediant $(a+c)/(b+d)$ attains this bound **inside** the desired interval. The first row wins. Its denominator is 69,522. Equality requires both positive coefficients to be one, giving a unique contribution.

## What else agrees?

1. Each zeta function has the ordinary zeros and pole in $\Re s>0$. Its ratio to ordinary zeta is $(1-101^{-s})\prod_{r}(1+r^{-s/2})$, the product over the three replacements. This is holomorphic and nonzero there. The ratios and the pole residues in the two finite examples do differ.
2. For **every real cutoff through $10^{19}$** each count separately is within eight of the ordinary count. For each triple the checker bounds the remaining density correction as in [§9 of the branching construction](many-arithmetics-with-one-count.md#9-finite-examples-with-exact-bounds). The next target exceeds $10^{38}$. Thus the missing slope times the cutoff is less than one. There are eight floor differences with individual error at most $100/101$, giving the claimed integer bound.
3. If exact density one and equal pole residues are desired, complete each list using [§8 of the same construction](many-arithmetics-with-one-count.md#8-other-targets-and-the-role-of-branching), with target the reciprocal of the current density and all further primes greater than $10^{38}$. No new square root reaches the range just checked. Even [Pavlenkov's original Proposition 4.3](https://arxiv.org/pdf/2611.37453#page=8) suffices for such completions, without the proposed improvement in exponent.
4. Every fixed rational magnification gives the same limiting correlation for both systems by the [tensor law](the-tensor-in-the-counting-errors.md). A magnification of $\sqrt R$ gives $(1+1/R)/2$ in A and zero in B. A comparison of exactly scaled fluctuations is a different experiment from checking at whole-number cutoffs.

The equality concerns the **cumulative counts at integer cutoffs**, not the complete lists. Looking at the precise arrival times of the individual products would reveal the difference as soon as the cutoff reached $\sqrt R$.

## How likely is a random check to notice?

A counter can keep looking ordinary for a long time **after** the first difference. The [second checker](../../certificates/prime-birth/count_different_readings.py) gives rigorous bounds on the number of integer cutoffs at which A and B differ. These bounds apply also to the density-one completions above.

| Last cutoff $T$ | At least | At most |
|---:|---:|---:|
| $10^{14}$ | 64 | 65 |
| $10^{15}$ | 6,550 | 6,615 |
| $10^{16}$ | 655,596 | 662,151 |
| $10^{17}$ | 65,560,256 | 66,215,882 |
| $10^{18}$ | 6,556,026,016 | 6,621,586,280 |
| $10^{19}$ | 655,602,601,883 | 662,158,626,893 |

For independent uniform checks with replacement from 1 through $10^{19}$, a **million** checks have probability between 6.34% and 6.41% of ever noticing a difference. Reaching a 95% chance requires between 45.2 million and 45.7 million checks. If the two candidate systems are already known, **one** reading at 42,380,427,149,455 distinguishes them. The comparison assumes exact counts without noise.

Here is the computation. For each $u\in U$ and each cutoff $n\le T$, the difference of the two corresponding counts is 0 or 1. Indeed the two arguments $n/\sqrt{uR}$ and $n/\sqrt{uS}$ differ by less than one, since $T(S-R)<2\lfloor\sqrt R\rfloor^3$. Thus each individual sum of count differences over $n$ counts a set of distinguishing cutoffs. These four sets may overlap. Their largest cardinality is a lower bound on the union, and their sum an upper bound. If the true proportion is $z$, the chance of at least one hit in $s$ independent checks is $1-(1-z)^s$.

To calculate the sums use $F_x(t)=\sum_{n=1}^t\lfloor n x\rfloor$. Each of the two individual cumulative totals to subtract has the form $F_x(T)-F_{x/101}(T)$ with $x=1/\sqrt{uR}$ or $1/\sqrt{uS}$. For irrational $x>0$, write $a=\lfloor x\rfloor$, $y=x-a$, $m=\lfloor t y\rfloor$. Counting lattice points under the line by columns and then rows gives
$$
 F_x(t)=a t(t+1)/2+tm-F_{1/y}(m).
$$
The smaller argument $m<t$ makes this a finite recurrence. Starting with $x=1/\sqrt v$, represent each new slope as $(\sqrt v+b)/c$ using integer $b,c$ and rationalize the reciprocal. Integer square roots suffice for every floor. Run `python3 certificates/prime-birth/count_different_readings.py` to reproduce the table. The script checks 250 direct floor sums and compares four short ranges against the separate count formula.

## Reproduce

Run `python3 certificates/prime-birth/first_integer_split.py` from the repository root. The [checker](../../certificates/prime-birth/first_integer_split.py) certifies primality by trial division or multiplicative order, checks the four brackets, and independently checks each of the 69,522 potentially distinguishing products through the first split by integer square roots. It also computes each nearby total directly using the subset formula. No numerical evaluation of zeta, assumed distribution of primes, or RH is needed for the finite claim.

This particular pair was selected after a search for late differences. It is an existence example, with no frequency or typicality claim.
