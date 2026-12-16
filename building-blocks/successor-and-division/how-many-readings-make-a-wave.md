# How many readings make a wave?

**17 December 2026 · Mathematical model, proposed results and exact checks.** This develops [the original question](../../ORIGINAL_IDEA.md) and the distinction between [a product of independent coordinates and the effect of adding one](counting-projection-and-tensors.md). No claim of independent review or priority.

Imagine six dials, going round in 5, 7, 8, 9, 11 and 13 ticks. You can add up any number of predictions. In each prediction you can look at five of the six dials together. Can you arrange to light a lamp for **one tick in the whole cycle**, with the lamp off at every other tick?

No. Even if each prediction can have its own five dials and its own arbitrary rule, the best possible approximation misses **44.76% of the energy** of that single flash. Allow any periods through 14, still five per prediction, and the error falls to **35.16%**. The total cycle stays at 360,360. The difference comes entirely from ways to combine existing information, such as seeing the remainders on division by 3 and 4 together on the dial for 12.

There is a precise limit as the number of dials increases. If each term may use one fewer dial than there are prime directions, the two missed fractions tend to **one half** and **one third**. The number of directions that can be spared has a limiting probability law. And [the deviations from those two fractions](hearing-the-zeta-zeros-in-interaction-order.md) contain the frequencies of the zeta zeros.

## 1. What we allow

For an integer $N\ge2$ let $L=\operatorname{lcm}(1,\ldots,N)$, take $h=\pi(N)$, and write $Q_p=p^{e_p}$ for the largest power of prime $p$ through $N$, so $L=\prod_{p\le N}Q_p$. Our time variable is $t\in\mathbb Z/L\mathbb Z$. A reading of period $m$ is $t\bmod m$. Fix a set $D\subseteq\{1,\ldots,N\}$ of available periods. Let $V_r(D)$ be the complex linear span of products of at most $r$ single-reading functions. Constants are always available. Conversely, any function of at most $r$ readings is a sum of such products, by expanding in indicators of reading tuples.

We charge for the maximum number of readings that interact in a term. The number of terms, their coefficients, the sizes of lookup tables and the cost of learning them are unrestricted. This is **interaction order**. Tensor rank counts something else, the number of simple products needed. The collection of all $Q_p$ gives independent tensor coordinates by the Chinese remainder theorem. A period like 12 can inspect two of those coordinates at once.

Write $A=\{Q_p:p\le N\}$ and $U=\{1,\ldots,N\}$. For any $D$ and $0\le k<L$ consider the mode $\chi_k(t)=\exp(2\pi i kt/L)$. Its least period is
$$
 d=L/\gcd(k,L)=\prod_{p\le N} r_p,\qquad r_p=p^{v_p(d)} .
$$
Let $c_D(k)$ be the smallest $r$ with $\chi_k\in V_r(D)$, or infinity if none exists.

**Exact rule.** A mode is accessible at order $r$ precisely when $d$ divides the lcm of some at most $r$ members of $D$. Moreover $V_r(D)$ is exactly the span of these accessible modes.

Indeed a joint reading distinguishes two ticks exactly when their difference is not a multiple of the lcm. It can supply any function of the tick modulo that lcm. The Fourier basis on this smaller cycle consists precisely of modes with order dividing that lcm. Taking the sum of those spaces keeps just the union of the basis elements, by orthogonality. Grouping frequencies by exact period is standard in signal processing, see [Vaidyanathan on Ramanujan subspaces](https://authors.library.caltech.edu/records/3c8eh-xc275) and the [Caltech overview](https://systems.caltech.edu/dsp/students/srikanth/Ramanujan/index.html).

It follows that $c_A=\#\{p:r_p>1\}$. To find $c_U$, partition the nontrivial $r_p$ into as few groups as possible, with product in each group at most $N$. Indeed each required prime power must divide at least one selected period. Assigning it to such a period gives the partition. Conversely the group products work as periods. Both costs have maximum $h$ since $Q_p>\sqrt N$ for every $p$ by $Q_p^2\ge pQ_p>N$.

For a signal $f$ the least squared error over $V_r$ is the energy of the inaccessible Fourier coefficients by Parseval, using the full cycle. A single pulse has constant Fourier magnitude. Its least squared error divided by its original squared norm is exactly the **fraction of modes missing**. The same formula holds for a real pulse with real functions by conjugation symmetry. The error for a smooth signal or a record shorter than a full cycle may be very different.

## 2. Exact counts

Take $k$ uniformly in $[0,L)$ among integers. The $r_p$ are independent by the Chinese remainder theorem, and for $1\le v\le Q_p$,
$$
 \Pr(r_p\le v)=p^{\lfloor\log_p v\rfloor}/Q_p,\qquad
 \Pr(r_p=p^j)=\varphi(p^j)/Q_p\quad (0\le j\le e_p).
$$
For the first identity $k$ must be divisible by $p^{e_p-\lfloor\log_p v\rfloor}$. Let $H_p(v)=\Pr(r_p>v)$, with $H_p(v)=0$ for $v\ge Q_p$.

Put $F_D(N)=\Pr(c_D=h)$ for $D=A,U$. Write $q$ for the first prime above $\sqrt N$, which is at most $N$ by Bertrand's postulate and the small cases. Then
$$
\begin{aligned}
 F_A(N)&=\prod_{p\le N}(1-1/Q_p),\\
 F_U(N)&=\prod_{p\le N} H_p(\sqrt N)
 +\sum_{\substack{p,\ j\ge1\\ N/q<p^j\le\sqrt N}}
 \frac{\varphi(p^j)}{Q_p}\prod_{s\ne p}H_s(N/p^j).
\end{aligned} \tag{1}
$$
Here and below products over bases run over primes through $N$ unless the range is specified. The top cost in $U$ requires every coordinate to be present and no pair to fit. At most one order can lie at or below $\sqrt N$. Such an order must be greater than $N/q$ because the distinct coordinate at $q$ has order $q$ when present. The other coordinates must all exceed $N/p^j$, which suffices. Thus (1) is exact even when the interval at the edge contains powers.

For $N=14$ the following are the numbers of modes **first** accessible at each order.

| Interaction order | Six primary periods | All fourteen periods |
| ---: | ---: | ---: |
| 0 | 1 | 1 |
| 1 | 47 | 63 |
| 2 | 900 | 1,380 |
| 3 | 8,980 | 13,860 |
| 4 | 49,184 | 67,424 |
| 5 | 139,968 | 150,912 |
| 6 | 161,280 | 126,720 |

[Seven well-chosen periods](fewest-periods-for-the-same-waves.md) have exactly the same accessible space at order five as all fourteen. This statement compares the actual basis elements, a stronger requirement than equality of the dimensions alone.

## 3. The number of readings saved

Define $S_D=h-c_D$ for banks containing or giving access to $A$. A uniformly selected frequency has
$$
 (S_A,\ S_U-S_A)\ \xrightarrow{\ \rm law\ }\
 \big(\operatorname{Pois}(\log 2),\ \operatorname{Pois}(\log(3/2))\big)
 \quad\text{with independent limits}. \tag{2}
$$
Thus $S_U$ tends to a Poisson law of mean $\log 3$. For example with all periods available and two fewer readings per term, the limiting missed energy of one flash is $(1+\log 3)/3$, about 70%. These statements concern a uniformly selected frequency or a pulse. They make no assumptions about how frequently any given signal occurs in nature.

There is also a sharp approximation with a budget. In addition to $A$, allow any $B\ge0$ more periods. List the primes $N^{1/3}<p\le\sqrt N$ in increasing order as $P$, and let $P_B$ be its first $B$ members, stopping at the end. With the same uniform $k$ as above put
$$
 X=\sum_{\sqrt N<q\le N}{\bf 1}_{q\mid k},\qquad
 Y_B=\sum_{p\in P_B}{\bf 1}_{p\mid k},\qquad Y=Y_{|P|}.
$$
For every integer $j$,
$$
 \max_{D\supseteq A,\ |D|\le h+B}\Pr(S_D\ge j)
 =\Pr(X+Y_B\ge j)+O\left(N^{-1/5}/\log N\right). \tag{3}
$$
The constant is uniform in $B,j$. A single construction for each $B$ attains this accuracy at **all** the cutoffs. In (3) a larger probability is better. The choice of $D$ is made before drawing $k$.

### A high probability event

For $e=e_p\ge3$ the probability $r_p\le\sqrt N$ is $p^{-\lceil e/2\rceil}$, since $\lfloor\log_p\sqrt N\rfloor=\lfloor e/2\rfloor$. The sum for $e=3,4$ is $O(N^{-1/5}/\log N)$ by the prime number theorem above $N^{1/5}$. For $e\ge5$ use
$$
 \sum_{n>x}n^{-a}\le x^{-a}+x^{1-a}/(a-1),\quad
 x=N^{1/(e+1)},\quad a=\lceil e/2\rceil.
$$
Here $(a-1)/(e+1)\ge2/7$. There are $O(\log N)$ exponents, so the total is $O(N^{-2/7}\log N)$. Finally the probability some $p\in P$ has $r_p=1$ is at most $\sum_{p>N^{1/3}}p^{-2}\ll N^{-1/3}/\log N$.

Outside this exceptional event all coordinates with $e\ge3$ are large, those at $p\in P$ have order $p^2$ or $p$, and those at $q>\sqrt N$ have order $q$ or 1. Thus $S_A=X$. Every active order exceeds $N^{1/3}$, so the only possible savings beyond $X$ come from disjoint pairs, and each such pair needs some $p\in P$ with $p\mid k$. In particular $S_U\le X+Y$.

For any extra period $m$, designate one of its prime factors in $P$ if any. A pair in $m$ must use a prime from $P$. If $m$ has two such factors it can contain no third prime factor exceeding $N^{1/3}$ and no square of either one. Both factors must then participate in that pair. If it has just one, this factor must participate. In either case the designated prime divides $k$ whenever $m$ is used to save a reading. Disjoint pairs have distinct designated primes. There are at most $B$ distinct designations, and their divisibility indicators are independent with probabilities $1/p$. Their sum is stochastically dominated by $Y_B$ by coupling the ordered probabilities with independent uniforms. They are independent of $X$. This proves the upper bound in (3) without conditioning the divisibility indicators on the high probability event.

### A matching attaining the bound

Take the longest prefix of $P_B$ that can be matched to distinct primes $q>\sqrt N$ with $pq\le N$. Use the smallest available $q$ for the largest selected $p$ and continue in reverse order. This rule works whenever a matching exists since the eligible sets are nested. Add the periods $pq$. One can even replace the periods $q$ with $pq$ if the literal list $A$ need not be retained. Projection modulo $q$ supplies the old reading.

For clarity we bound the number of discarded primes. In the full list $P$ a suffix starting at $z$ has at most
$$
 \pi(\sqrt N)-\pi(z)+1-\big(\pi(N/z)-\pi(\sqrt N)\big) \tag{4}
$$
more elements than eligible partners, with equality for $z\in P$. The maximum positive deficit bounds the number that need to be dropped from the **largest** end. Indeed after dropping that many every remaining suffix fits, and the reverse greedy rule applies. This also bounds the number omitted from any prefix. To avoid a leading-term tie at $2\sqrt N$, for $z\le\sqrt N/3$ use $3\sqrt N$, and for $\sqrt N/3<z\le\sqrt N/2$ use $2\sqrt N$ against a suffix of relative length at most $2/3$. Both comparisons follow from the prime number theorem.

For $\sqrt N/2<z\le\sqrt N$ use $\pi(v)=\operatorname{li}(v)+O(\sqrt v\log v)$ from [RH](https://math.mit.edu/~drew/erh/). The integral for the partners is at least the integral for the suffix. In fact the substitution $v=N/w$ gives
$$
 \int_{\sqrt N}^{N/z}\frac{dv}{\log v}
 =\int_z^{\sqrt N}\frac{N\,dw}{w^2\log(N/w)}
 \ge\int_z^{\sqrt N}\frac{dw}{\log w}
$$
since $u=N/w^2\ge1$ and $(u-1)\log w\ge\log u$ for large $N$. The deficit is $O(N^{1/4}\log N)$. These last primes are all $\gg\sqrt N$ by the prime number theorem. The probability any omitted $p$ in our prefix divides $k$ is $O(N^{-1/4}\log N)$.

Finally, the chance that a matched $p$ and its assigned $q$ both divide $k$ is bounded in total by $\sum 1/(pq)\ll N^{-1/2}$ by Mertens' prime reciprocal estimate on $P$. Off these exceptions and the previous ones, every eligible $p$ dividing $k$ can pair with its assigned active $q$. This proves (3) and, using the full matching in $U$, gives the simultaneous equalities $S_A=X$, $S_U=X+Y$ with probability $1-O(N^{-1/5}/\log N)$.

The sums $X,Y$ are independent. Replacing each Bernoulli with probability $1/p$ by a Poisson variable with the same mean costs $O(1/p^2)$ in total variation by direct comparison of the probabilities at 0, 1 and the remaining tail. The sum of these costs tends to zero. Mertens' estimate gives the means $\log 2+o(1)$ and $\log(3/2)+o(1)$, proving (2).

### The price of the extra periods

If $B=N^{\beta+o(1)}$, $\beta\ge0$, the least missed fraction at order $h-1$ among the banks in (3) tends to
$$
 \begin{cases}
 1/2 & 0\le\beta\le1/3,\\
 1/(6\beta) & 1/3\le\beta\le1/2,\\
 1/3 & \beta\ge1/2 .
 \end{cases} \tag{5}
$$
Indeed the last prime of a nonempty prefix is $N^{\min(1/2,\max(1/3,\beta))+o(1)}$ by the prime number theorem. The sum of the probabilities in that prefix, $\sum_{p\in P_B}1/p$, tends to the log of three times the exponent. Use (3) with $j=1$. The case of zero extra periods is immediate from (2).

## 4. Reproducing and interpreting the numbers

The construction for (3) is deliberately simple. It need not win at a given finite $N$. For each unmatched $Q_p$ the polynomial counting frequencies by **savings** is $Q_p-1+z$. For a pair $p,q$ use
$$
 a+(p^2q-a-1)z+z^2,\qquad a=(p^2-p)(q-1).
$$
Indeed both readings are needed exactly when the local orders are $p^2,q$. Independence across pairs means the whole polynomial is the product of these factors. In particular the top fraction is exactly $F_A\prod_{\text{matched }p}p/(p+1)$.

| $N$ | Primary periods | Added periods in this matching | Primary miss | Matched miss | All periods miss |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 14 | 6 | 0 | .44755245 | .44755245 | .35164835 |
| 100 | 25 | 2 | .48126916 | .35092543 | .28074034 |
| 1,000 | 168 | 5 | .51278618 | .37530096 | .33082323 |
| 10,000 | 1,229 | 17 | .50046406 | .35508801 | .33213523 |
| 100,000 | 9,592 | 49 | .50287245 | .34602194 | .33084474 |

The [exact design for order $h-1$](fewest-periods-for-the-same-waves.md) attains the all-periods column with very few replacements. The budget in (3) instead retains the original $A$ and controls an entire distribution.

Run from the repository root with Python 3.10 or later, assertions enabled.

~~~sh
python3 certificates/prime-birth/frequency_layers.py
python3 certificates/prime-birth/sparse_frequency_banks.py
~~~

[The first calculation](../../certificates/prime-birth/frequency_layers.py) compares (1) with the full census from lcm closure and totient weights for every $2\le N\le50$, and independently adds Fourier indices through $N=12$. [The second](../../certificates/prime-birth/sparse_frequency_banks.py) checks every prefix size in the matching through $N=50$ and the individual Fourier sums through 12. The large rows use integer products. Neither calculation needs to simulate one extremely long cycle. These are finite checks on the formulas, without an experiment on hardware.
