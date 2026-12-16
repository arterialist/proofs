# Reading prime steps with finite precision

**17 December 2026 · Draft derivation and reproducible finite certificate.** This tests whether the [staircase of the best finite counter](prime-steps-in-the-best-counter.md) can be distinguished at a particular state limit. It is an information test. No physical probabilities were measured.

## 1. What the reader gets

Imagine an instrument that reports how well the best tiny counter can tell two different numbers of identical events apart. You choose the maximum discrepancy and it gives you the smallest possible worst probability of a false match. The counter rule is fixed by a shared seed before the pulse counts are known, as in the [finite-state model](what-every-finite-counter-must-forget.md).

Give a reader of this instrument **only** the budgets and the reported probabilities. Can that reader recover the steps where a new kind of divisibility appears?

At a limit of $2^{24}=16{,}777{,}216$ states and absolute probability errors at most $2^{-40}$, the bounds below give the following. Each interval encloses the reader's estimate of the **log** gain, with decimal endpoints rounded outwards.

| Step | Certified interval | Nearest integer after exponentiating |
|---:|---:|---:|
| 2 | [0.6919, 0.6935] | 2 |
| 3 | [1.0971, 1.0993] | 3 |
| 4 | [0.6914, 0.6944] | 2 |
| 5 | [1.6066, 1.6117] | 5 |
| 6 | [−0.0031, 0.0037] | 1 |
| 7 | [1.9393, 1.9522] | 7 |
| 8 | [0.6835, 0.7034] | 2 |
| 9 | [1.0848, 1.1142] | 3 |
| 10 | [−0.0154, 0.0199] | 1 |
| 11 | [2.3647, 2.4253] | 11 |
| 12 | [−0.0323, 0.0445] | 1 |
| 13 | [2.5039, 2.6200] | unresolved |

In particular the instrument would distinguish the **second copy of 3** that arrives at 9 from the lack of a new requirement at 10. The interval at 13 is too wide for this particular certificate. That is a limitation of the bounds. It need not be a failure of the actual reader.

**Where the probabilities came from.** We used a sieve and estimates proved in these notes to enclose the optimal probabilities. The reading algorithm uses only the resulting intervals and budgets. There is also a check of the maximum error independent of which integer from 1 through $k$ is the true gain, which passes through 11. We did not solve a linear program over $2^{24}$ states or run enough trials to estimate probabilities at this precision. Computing the gains directly is far cheaper. The practical counter application uses [a separate small design](which-remainder-to-check.md).

## 2. Eliminate the common unknown

Write $H=\psi(N)$, where $\psi$ is the log least common multiple. Let $Z$ be the log discrepancy limit, $v=V(N,Z)$ the optimal miss probability and $b_k=\psi(k)$. On step $k$ the useful approximate relation is
$$
 Z=v H+(1-v)b_k-\tau,\qquad \tau=v(H-b_k)-(Z-b_k). \tag{1}
$$
The next sections bound $\tau$ without assuming the limiting formula.

Take two calibration points $(A,u)$ and $(B,v)$ on step 2, $A<B$. Extrapolate the line through these two points in the graph of log budget against probability to probability one:
$$
 \widehat H=A+(1-u)\frac{B-A}{v-u}. \tag{2}
$$
For each step $k$ take a further measurement $(Z_k,v_k)$ and return
$$
 \widehat b_k=\frac{Z_k-v_k\widehat H}{1-v_k},
 \qquad
 \widehat g_k=\operatorname{round}\exp(\widehat b_k-\widehat b_{k-1}),
 \qquad \widehat b_1=0. \tag{3}
$$
The reader needs no list of primes, values of $\psi$ or zeta zeros. The quantity to recover is $g_k=\operatorname{lcm}(1,\ldots,k)/\operatorname{lcm}(1,\ldots,k-1)$.

Equations (2)–(3) also prove an asymptotic recovery statement. Choose two distinct fixed budget ratios $A/N,B/N$ strictly between $1/2$ and $2/3$. For each fixed $k\ge2$ choose $1-1/k<Z_k/N<1-1/(k+1)$ with the ratio fixed. By [the staircase theorem](prime-steps-in-the-best-counter.md) the residual in (1) tends to zero at each selected point. Reporting each probability with error $o(1/N)$ preserves this. Formula (2) then has error $o(1)$ and so does each $\widehat b_k$. On any fixed finite list, rounding (3) gives the exact gains for all sufficiently large $N$.

## 3. Finite bounds for a single reading

Put $W_t=\theta(N)-\theta(N/t)$ and choose $(k+1)^3\le N$. Suppose $Z>W_q$ for all prime powers $q\le k$. With $b=b_k$, define
$$
 D=\sum_{q=p^j\le k}\frac{2\log p}{Z-W_q}.
$$
Assume that the two large-prime inclusion probabilities below pass the rounding test of §4, with allowed log error $\epsilon$. We claim
$$
 -\epsilon\le \tau\le D(b+\epsilon),\qquad
 \frac{Z-b-\epsilon}{H-b}\le v\le\frac{Z-b+D(b+\epsilon)}{H-b}. \tag{4}
$$

For the lower bound on $v$ use the [two choices of base integer](prime-steps-in-the-best-counter.md#4-how-to-attain-a-step). Write $W=W_{k+1}$. The required common marginals for the primes in $(N/(k+1),N]$ on the two choices are
$$
 r_0=\frac{Z-b-\epsilon}{W},\qquad
 r_1=\frac{Z-H+W-\epsilon}{W}.
$$
Use the larger base with probability $(Z-b-\epsilon)/(H-b)$. All these probabilities belong to $[0,1]$ for the tested inputs. Rounding in each case with total error at most $\epsilon$ makes every discrepancy eligible and covers each period with probability at least this mixture probability. Thus $\tau\ge-\epsilon$. Put $C=Z-Hv$. We have $0\le C\le b+\epsilon$.

For the other side of (4), the optimal discrepancy distribution satisfies
$$
 (Z-W_q)\Pr(q\nmid M)\le 2C. \tag{5}
$$
Here is the finite refinement to the [accounting bound](prime-steps-in-the-best-counter.md#2-the-test-distribution). For a base prime $p\le N/q$ let $j_0$ count its powers through $N/q$. At most $j_0$ further powers lie through $N$. For $p\ge q$ there is at most one further power. For $p<q$ use $N/q\ge q^2$ and $\lfloor2x\rfloor\ge\lceil x\rceil$ for $x\ge1$ at $x=\log q/\log p$. On $q\nmid M$ their total log contribution is at most that from the first $j_0$ since the presence of any higher copy requires all lower copies. Each lower copy's expected contribution on this event is at most its excess over the required marginal $v$, times $\log p$, since its lcm with $q$ is an eligible period. The log contribution of primes above $N/q$ is bounded by $W_q$. Include the unused log budget and use the nonnegative accounting identity (4) in the staircase note to obtain (5).

Keeping only the powers through $k$ in that same identity gives $C\ge(1-v)b-DC$, proving the upper bound on $\tau$ and hence (4).

## 4. A finite rounding test

Take one band of $n$ primes with weights $w_i=\log p_i$ of total range at most $R$. The target inclusion probability $r$ for each lies between $m$ and $1-m$ for some $m>0$. Divide the primes into bins of log width at most $\epsilon$. Replace each weight temporarily by the mean of its bin. Call these temporary weights $u_i$, their global mean $\bar u$ and $S=\sum_i(u_i-\bar u)^2>0$. Define
$$
 d=\frac1n+\frac{\bar u R}S .
$$
In each bin $j$ of size $n_j$, pair largest with smallest, second largest with second smallest and so on. Write $P_j$ for the sum of the differences in original log weights of the pairs. A sufficient test is
$$
 \boxed{m>d,\qquad G=\sum_j(m-d-1/n_j)_+ P_j \ge R>0.} \tag{6}
$$

**Proof.** Use the [two lists of fractional inclusions](what-every-finite-counter-must-forget.md#3-choosing-primes-without-wasting-a-whole-primes-price) with target $r$ and weights $u_i$. Their entries differ from $r$ by at most $d$. The entries within each bin are identical. Each list has an integral total and the requested exact expected weight $r\sum_i w_i$. Mix the lists as in the lemma. Work with bin totals, rounding them to adjacent integers while preserving the sum and temporary weight until only two totals are fractional. Round that last pair preserving the sum. These steps are the same endpoint argument as the lemma, on the intervals between the floor and ceiling of each original bin total. They preserve expectations and leave signed temporary weight error $D'$ with $|D'|\le R$ and $\mathbb E D'=0$.

For a rounded count $K_j$, give each item of bin $j$ provisional fraction $K_j/n_j$. The original weight error is still $D'$ by the definition of the bin means. Put $s_j=(m-d-1/n_j)_+$. Each fraction has room to change by $s_j$ in either direction. In every pair decrease the larger item's fraction by $D's_j/G$ and increase the smaller one's by the same amount. The total weight change is $-D'$, all bin counts stay fixed, and each item's unconditional expected inclusion remains $r$ since the signed adjustment has mean zero.

Finally preserve all bin counts and the exact total weight while rounding the fractions. If there are $b'$ bins with fractional entries there are at least $2b'$ such entries. Unless there are just two entries in a single bin, their number exceeds the $b'+1$ equations. A nonzero preserving direction exists. Move to one of its two endpoints preserving expectation, as in the lemma, and continue. Round a last pair in a single bin preserving its sum. This costs at most $\epsilon$ on every outcome. This proves the test.

## 5. How the certificate is checked

Run [read_counter_steps.py](../../certificates/prime-birth/read_counter_steps.py) with Python 3.10 or later and assertions enabled. No external package or input file is needed. The calibration settings are 0.52 and 0.64 times $N$. The target settings have the form $Z_k/N=1-1/k+h/(100k(k+1))$. The integers $h$ and the reciprocals of the allowed bin widths are given in the program. They were chosen by a search for certificates with small errors. The first unresolved step is specific to those choices.

The code encloses each log at scale $10^{18}$. It rounds the first 20 terms of the positive series for $2\operatorname{atanh} z$ downwards at grid points with $0\le z\le1/3$ and bounds the geometric tail. It handles the small residual by four terms of the alternating log series. Prefix sums over a sieve give bounds on the band weights, total information, bin means, $S$ and $P_j$. Integer comparisons or rational intervals check (6) and (4). Printed decimals are for inspection only.

The reader expands the probability intervals by $2^{-40}$ on each side. In (2) the estimate increases with $u$ and decreases with $v$. In a log gain from (3) it decreases with $\widehat H$ and the current probability, and increases with the preceding probability. These signs follow by differentiation when $Z_k<\widehat H$ and $v_k>v_{k-1}$, checked on the full intervals. We can therefore bound a log gain at the endpoint combinations. The program compares with log half-integers to certify rounding, and compares the answer with the exact lcm ratio after decoding.

There is a second error check. If the measured probabilities are substituted throughout, enlarge either side of the $\tau$ interval by at most $H\,2^{-40}$. The common calibration error obeys
$$
 \widehat H-H=
 \frac{(1-v)\tau_A-(1-u)\tau_B}{v-u}.
$$
Consequently the error of the log gain at $k$ is
$$
 -\frac{\tau_k}{1-v_k}+\frac{\tau_{k-1}}{1-v_{k-1}}
 -\left(\frac{v_k}{1-v_k}-\frac{v_{k-1}}{1-v_{k-1}}\right)(\widehat H-H).
$$
Take $v_1=\tau_1=0$. Accounting for the same calibration error in both terms is important. Through 11 the resulting bound fits even the narrower relative rounding tolerance at the largest possible gain $k$. At 12 this stronger check is inconclusive, but the actual gain interval in §1 resolves it. At 13 neither check suffices.

A 24-bit state limit need not imply modest experimental requirements. Here $Z$ is already in the millions. The counts covered by the worst-case guarantee extend through $\exp Z$, and accurate estimates of an optimal worst probability are much harder to obtain than individual counter readings. This is a mathematical identification result. The small-state implementation and the room measurements address different questions.
