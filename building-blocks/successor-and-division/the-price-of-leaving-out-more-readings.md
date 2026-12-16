# The price of leaving out more readings

**17 December 2026 · Research draft with constructions, lower bounds and exact small cases.** We continue the [single-saving calculation](fewest-periods-for-the-same-waves.md) for the [space of signals built from remainder readings](how-many-readings-make-a-wave.md). The claims below concern interaction order with all readings healthy. They have not been independently reviewed.

## 1. The question

A prediction is a sum of arbitrary functions, each looking at some of the available dials. There are $h=\pi(N)$ independent prime directions when periods through $N$ are available. Require every term to use at most $h-k$ readings. We want the **fewest installed periods** that still give the same signal space as every period from 1 through $N$ at that order.

| Ceiling | $k$ | Readings per term | Minimum if all original prime-power dials stay | Minimum allowing replacements |
| ---: | ---: | ---: | ---: | ---: |
| 1,000 | 1 | 167 | 180 | 172 |
| 1,000 | 2 | 166 | 196 | 181 |
| 1,000 | 3 | 165 | 205 | 185 |
| 1,000 | 4 | 164 | 218 | 195 |
| 10,000 | 2 | 1,227 | 1,279 | 1,237 |
| 10,000 | 4 | 1,225 | 1,327 | 1,263 |
| 10,000 | 9 | 1,220 | 1,453 | 1,358 |
| 1,000,000 | 4 | 78,494 | 79,164 | 78,684 |
| 1,000,000 | 9 | 78,489 | 80,004 | 79,229 |

The construction behind the last column is optimal for every sufficiently large $N$ at fixed $k$. At smaller sizes it can miss even with $k=2$. We report minima there only if a lower bound meets the cost, or an independent exhaustive check settles the case.

## 2. Forced pairs

Write $Q_p$ for the largest power of $p$ through $N$, $A=\{Q_p\}$ and $L=\prod_p Q_p$. A period divisible by $Q_p$ represents that primary coordinate. Put $x=\sqrt N$. Throughout this note assume
$$
 1\le k<h,\qquad q_1<\cdots<q_k\text{ are the first }k\text{ primes above }x,
 \qquad q_k\le N^{2/3},\quad t=\lfloor N/q_k\rfloor .
 \tag{1}
$$
Then $t<x$ and $(t+1)^3>N$. Every composite $Q_p$ exceeds $N^{2/3}$ since $pQ_p>N$. In particular the only $Q_p$ below $q_k$ are the primes $q_1,\ldots,q_{k-1}$.

For $p\le t$ let $u_p$ be the largest power of $p$ through $t$. Call a period divisible by $u_p Q_s$ a link from $p$ to $s$. The bases must be different since $u_p Q_p>N$. Form $G$ from the divisibility-maximal products $vw\le N$ of powers of distinct primes with $v,w>t$. Both factors are automatically below $q_k$. We call them gap powers.

**Necessary conditions.**

1. Every $Q_p$ has a representative.
2. Every $p\le t$ has links to at least $k$ distinct bases $s$.
3. Every $g\in G$ divides a single installed period.

For (1) ask for the frequency of order $Q_p$. For (2), if all the partners of $p$ could be covered by $k-1$ bases other than $p$, delete those bases from $L$, filling the deletion list to $k-1$. Lower the local order at $p$ to $u_p$. There are $h-k+1$ active bases and at least one $q_j$ survives. The full bank can pair that prime with $u_p$, so the installed bank must also save a reading. The only possible pair uses $u_p$ since two maximal powers cannot fit. Its partner was deleted by construction, a contradiction.

For (3) change just the two orders in $L$ at the bases of $v,w$ to those powers, and delete $k-1$ other bases. Include among the deletions every other $Q_s<q_k$, possible by (1). A gap power cannot share with any remaining maximal power. The full bank can save the necessary reading using $vw$, so the installed bank must do the same. This argument also applies if one of $v,w$ is already maximal.

**Sufficient condition.** The three conditions suffice if the $k$ links in (2) for each small base can all be taken to primes above $x$. This additional restriction is only for the construction.

To see this, consider a target order with $z$ absent coordinates and $a$ active local orders at most $t$. It needs $s=k-z$ savings. Nothing needs to be done if $s\le0$. Otherwise take a full-bank representation and assign each active prime power to a period containing it. Remove the $a$ small orders. At most two remaining powers fit in one period, so at least $g=\max(0,s-a)$ disjoint pairs remain. Retain exactly $g$ of them. Each is provided by (3), and consumes at most one prime coordinate above $x$. There remain $s-g$ small orders to be paired, choosing any such orders. Each has at least $k-z-g=s-g$ unused active partners above $x$ available from its links. Choose distinct ones successively. Single leftover orders use (1). The resulting lcm covers the target in the required number of periods.

## 3. The cost of the compulsory products

Each $g\in G$ needs its own period. With three distinct bases two such products would have lcm at least $(t+1)^3>N$, and with the same two bases the lcm would be a larger eligible product. A representative $Q_s$ on a period containing $g$ must be one of the two factors of $g$ and be a prime $q_j$ with $j<k$. A third base will not fit, and a larger power on the same base would contradict maximality. Let $R$ be the set of those primes represented on at least one gap product.

For each $p\le t$, let $I_p$ be the set of partners $q_j$ already supplied by the products $G$, and put $a_p=|I_p|$, $d_p=k-a_p$. Explicitly
$$
 q_j\in I_p\quad\Longleftrightarrow\quad p u_p q_j\le N,\quad 1\le j<k.
$$
Indeed $p u_p$ is the first power above $t$. If it fits, extend it to the largest power compatible with $q_j$. The prime $q_j$ is already maximal. Conversely a gap product carrying $q_j$ and a power of $p$ must reach that first power. No additional link can be supplied on a multiple of a compulsory product. Such a link would need a third factor of size at least $\sqrt{t+1}$, besides a factor at least $t+1$ and a prime above $x$, whose product would exceed $N$. Here $u_p^2>t$ for every $p\le t$.

### Keeping every primary period

For $1\le j<k$ form the list of $u_p$ with $q_j\notin I_p$. Let $\mu_j$ be the maximum number of disjoint pairs on this list with product at most $N/q_j$. Pair the largest with the smallest if possible, otherwise leave the largest alone, and continue. If the two extremes fit, an optimal pairing can be made to pair them. If both previously had other partners, these two partners fit together by the former bound on the larger one. Other cases require at most one exchange.

**Exact minimum with $A$ retained.**
$$
 M_k^{\rm fixed}=h+|G|+\sum_{p\le t} d_p-\sum_{j<k}\mu_j. \tag{2}
$$

The $d_p$ remaining distinct links for each $p$ require new periods. Two links can share only the same maximal power and then only at a $q_j<q_k$, since $u_pu_b>t$ for different small bases. Three cannot share because $\sqrt N(t+1)^{3/2}>N$. Assign witnesses only for the required links outside $I_p$. The possible savings at $q_j$ are at most $\mu_j$. For equality use the partners $q_1,\ldots,q_k$ for every small base. Keep the compulsory products, pair the remaining demands optimally at each prime, and supply the singles there. The sufficient condition proves retention.

### Allowing replacements

Call a demand large if $u_p\ge N^{1/3}$. Assign its $d_p$ links to fresh primes $q>x$ outside $R$ with $u_pq\le N$, using each fresh prime once overall. Start with the largest demand and use the smallest unused eligible primes. Write $B$ for the number of large links left unmatched. With $[v]_+=\max(v,0)$ this gives
$$
 B=\max_{N^{1/3}\le z\le t}
 \left[\sum_{u_p\ge z}d_p
   -\#\{q\text{ prime}:x<q\le N/z,\ q\notin R\}\right]_+ . \tag{3}
$$
An empty maximum means zero. This is the maximum shortage on a suffix. At each step the eligible sets grow, so the number left unmatched so far increases only when a new cumulative demand exceeds the supply by more than the previous maximum. This proves the formula and greedy optimality.

**Lower bound and attainment test.**
$$
 M_k^{\rm free}\ge h+|G|-|R|+B. \tag{4}
$$
Equality holds whenever the assignment extended to the smaller demands leaves no *additional* link unmatched. In particular it holds for fixed $k$ and all sufficiently large $N$.

Indeed $h-|R|$ representatives are necessary outside the compulsory products. A large link can only use a prime above $x$, since every composite maximal power exceeds $N^{2/3}$. It cannot share with any other distinct small-base link since
$$
 N^{1/3}\sqrt{t+1}\sqrt N>N.
$$
Choosing one representative outside $G$ for each still unrepresented coordinate, the large links on the chosen periods give a matching counted in (3). Each unmatched link costs a further period. This proves (4).

For the construction, start with $G$ and all unrepresented primary powers. Replace every matched prime $q$ by its corresponding product $u_pq$. Complete the missing links, choosing distinct partners per demand from $q_1,\ldots,q_k$ that it has not already used. All fit. This gives exactly the asserted cost when only large links remain unmatched. In general it gives an upper bound by adding the number of unmatched smaller links. The sufficient condition applies.

For fixed $k$ all smaller demands fit for large $N$. Indeed every such demand can use every prime between $x$ and $N^{2/3}$. The number of these primes far exceeds $k\pi(t)+|R|$ by the prime number theorem. This proves eventual equality. It also explains why this argument need not be tight on small instances. A smaller demand might use a composite maximal power as partner.

### A check on the main term

For fixed $k$ as $N\to\infty$,
$$
 M_k^{\rm free}=h+|G|+\big((\sqrt k-1)^2+o(1)\big)\pi(x),
 \qquad M_k^{\rm fixed}-M_k^{\rm free}\sim(2\sqrt k-1)\pi(x). \tag{5}
$$
In fact $t\sim x$ and $q_k\sim x$ by the prime number theorem. There are only $o(\pi(x))$ possible automatic links because they use prime powers strictly between $t$ and $x$ with exponent at least two, and $k$ is fixed. For the paired links any participating $u_p$ is at most $N/(q_1\sqrt t)=O(\sqrt x)$, giving another $o(\pi(x))$ correction. For $z=cx$, $c$ bounded away from zero and at most $t/x$, the expression in brackets in (3) before taking the positive part, divided by $\pi(x)$, is uniformly
$$
 k(1-c)-(1/c-1)+o(1).
$$
Powers of exponent at least two contribute $O_k(\sqrt x)$ terms. For smaller $c$ the supply already exceeds every possible demand, for instance when $c\le1/(k+3)$ and $N$ is large. The maximum of the displayed expression is $(\sqrt k-1)^2$ at $c=1/\sqrt k$, with the endpoint understood for $k=1$. This proves (5). Keeping $|G|$ in the first expression avoids a uniform assertion about gaps between consecutive primes. That term cancels exactly in the price difference.

[The next calculation](four-design-costs-and-the-prime-count.md) studies this difference more closely. Its smaller fluctuations allow a reconstruction of the prime-counting error in a mean-square limit. There is substantial finite bias.

## 4. Reproducible checks

Run [the finite constructions](../../certificates/prime-birth/several_omitted_readings.py) with Python 3.10 or later, assertions enabled.

~~~sh
python3 certificates/prime-birth/several_omitted_readings.py
~~~

The independent calculation finds both minima in all 65 cases satisfying (1) for $3\le N\le50$. Here are the reductions it uses.

* Any freely chosen period may be replaced by a multiple above $N/2$ without losing a signal. A literal primary period stays when required. Duplicates are unnecessary.
* All primes above $N/2$ take exclusive slots. Remove them and reduce the target degree by their number. Requiring them all simultaneously is the hardest case by [monotonicity of retention](fewest-periods-for-the-same-waves.md#1-setup-and-two-easy-ends) on the remaining periods. For a nonpositive remaining degree use the elementary low-order result there.
* Find divisibility-maximal lcms at the reduced degree. For the free problem union the sets of maximal targets reached by each possible subcollection. With the primary powers retained, the extra primary readings needed after a particular subcollection has lcm $m$ are exactly the number of distinct prime factors of $v/\gcd(v,m)$ for target $v$. This test uses none of the gap products or matching rules.

For $N\le24$ the program also checks the minima by direct enumeration without the exclusive-slot reduction. Through $N=40$ it compares the full maximal-lcm lists of the two constructions and the whole bank. The primary-only partner construction misses the movable minimum twice in the 65 cases. For $k=2$ and $N=19,21$ it costs ten periods where nine suffice. At 19 one optimal list is $11,12,13,14,15,16,17,18,19$. The period 18 combines 2 with 9. At 21 one may use $11,13,15,16,17,18,19,20,21$.

For $N=1{,}000$ and $k=9$ the bounds on the free minimum are 225 through 234. The method does not determine the exact answer in that case. A reported lower bound is a limit on what is possible. A working design supplies an upper bound.
