# How many prime directions act together?

**16 December 2026 · Research draft.** This is a deduction from the [two-halves variance proof](rare-prime-survival-and-rh.md) and the [zero multiplicity calculation](finite-count-and-zero-multiplicity.md). It uses RH as proved. For background on the classical analogy between factorizations and permutations see [Kevin Ford’s lectures](https://ford126.web.illinois.edu/lectnotes_2025.pdf). The precise probability law here concerns a weighted choice of an interaction in a count. It differs from choosing a uniform random integer. These deductions have not been independently reviewed. No claim of priority is intended.

## 1. The result in everyday terms

Give each prime its own switch. The decision about 3 affects 3, 6, 9, 12 and every other multiple. In particular 6 needs two switches together, while 9 needs just one. Count the surviving integers in the second half of the range and subtract the survivors in the first half. Varying the switches makes this difference fluctuate.

One can divide the **variance** exactly among primes, pairs of primes, triples and so on. For example the part belonging to the pair 2 and 3 is the change that cannot be explained by the two separate effects. The shares are nonnegative and add up to one. Pick a group at random, giving it a chance equal to its share. How many primes did you pick? How much of the logarithm of their product came from each?

The limiting rule is remarkably simple. Take a random number of cards, shuffle them and follow where each card goes until it gets back to its starting place. Each separate loop gives one prime. Even the relative sizes of the primes have a rule in this picture. Cut a unit length randomly into as many pieces as there are cards, give one piece to each card and add the lengths in each loop.

The group of primes contributing to a fluctuation is a property of the experiment. It need not be the set of prime divisors of any particular surviving number. And the shuffle describes the limiting statistics. Arithmetic does not require randomly assigning primes to the cards.

## 2. Exact experiment and theorem

Fix $m\ge2$, put $\kappa=1/m$, $\alpha=1-\kappa$ and $c=\alpha/2$. For each prime independently let $X_p$ be 1 with probability $q_p=p^{-\kappa}$ and 0 otherwise. Delete every multiple of a prime with $X_p=1$. Count 1 and all the remaining integers up to $x$ to obtain $N_m(x)$. Set
$$
D_m(x)=N_m(x)-2N_m(x/2),\quad W_m(x)=\mathbb E D_m(x),\quad
f_\kappa(u)=e^{-cu}W_m(e^u).
$$
For a squarefree $d$ let $B_d=\prod_{p\mid d}(q_p-X_p)$, with $B_1=1$. Equation (5) of the [variance proof](rare-prime-survival-and-rh.md) comes from the orthogonal expansion
$$
D_m(x)=\sum_d D_{m,d}(x),\qquad
D_{m,d}(x)=B_d\sum_{h\mid d^\infty}h^{-\kappa}W_m(x/(dh)).
\tag{1}
$$
Here $h\mid d^\infty$ means that each prime dividing $h$ divides $d$. The terms with $d>1$ have mean zero. Two different terms are orthogonal because at least one centered prime decision occurs only once. Equivalently, expanding in constant and centered functions of each decision is the ordinary two-dimensional tensor product basis at each prime. Only finitely many decisions occur at a finite cutoff.

Set $T=\log X$ and $H=\log 2$, using natural logarithms throughout. For $d>1$ give it weight
$$
b_{m,X}(d)=\frac1{\kappa H}\int_T^{T+H}e^{-\alpha t}
\mathbb E|D_{m,d}(e^t)|^2dt.
$$
The sum of the weights is $\mathcal V_m(X)$ of the variance proof. Normalize by this sum to get a probability distribution. Define
$$
K=\omega(d),\qquad
L^\downarrow=\left(\frac{\log p}{\log d}:p\mid d\right)^\downarrow ,
$$
where $\omega$ counts distinct prime factors and the lengths are sorted in decreasing order and padded with zeros. The divisor $d$ is squarefree, so they sum to one.

**Theorem 1.** Put $\lambda=\kappa T$. The following experiment gives the limiting joint law of $(K,L^\downarrow)$, uniformly as both $m,X\to\infty$ with no restriction on their relative rates.

1. Draw $J=1+\operatorname{Poisson}(\lambda)$.
2. Independently given $J$, take a uniform permutation of $J$ labels and the spacings between $0$, $J-1$ independent uniform points on $[0,1]$ in increasing order, and $1$. Give one spacing to each label in order.
3. Let $K'$ be the number of cycles. Let $L'$ be the decreasing list of total lengths in the cycles, padded with zeros.

For every $B>0$ and $|F|\le1$ with Lipschitz constant at most 1 in the length vector for the $\ell^1$ metric, uniformly in the number of primes,
$$
\left|\mathbb E F(K,L^\downarrow)-\mathbb E F(K',L')\right|
\ll_B \kappa+(1+T)^{-B}.
\tag{2}
$$
There is **no regularity requirement in the first variable**. In particular (2) gives a total variation estimate for the number of prime factors alone. The law for the lengths is genuinely continuous in some dimensions, so total variation on lengths would be inappropriate.

For $n$ cards the cycle count is a sum of independent Bernoulli variables with success probabilities $1,1/2,\ldots,1/n$. Insert the $j$th card into a uniformly chosen one of $j$ positions, either its own cycle or just after one of the previous $j-1$ cards. Exactly $(n-1)!$ permutations have a single cycle. Consequently
$$
\mathbb P(K=1)=\frac{1-e^{-\lambda}}{\lambda}
+O_B(\kappa+(1+T)^{-B}).
\tag{3}
$$
The fraction at $\lambda=0$ is defined by continuity. For $X=2^m$ this becomes $1/(2\log 2)$ in the limit.

When $\lambda\to0$ one prime takes asymptotically all the variance. When $\lambda\to\infty$, $(K-\log\lambda)/\sqrt{\log\lambda}$ converges in law to the standard normal, by the bounded-summand central limit theorem and $J/\lambda\to1$ in probability. The lengths converge to the Poisson–Dirichlet law with parameter 1. Indeed the cycle of label 1 has size uniform on $1,\ldots,J$, and the remaining permutation is uniform. Iterate using the least remaining label. Each cycle takes an asymptotically uniform fraction of the remainder, independently at each fixed step. Conditional on the lengths in labels, a cycle of size $a$ gets a total spacing of mean $a/J$ and variance at most $1/(4(J+1))$. The expected remaining mass after $j$ steps is at most $2^{-j}$. These facts give convergence in $\ell^1$ to the decreasing rearrangement of the pieces obtained by successively breaking off independent uniform fractions.

## 3. A local estimate retaining the prime factors

Set $a(d)=\mu(d)^2\prod_{p\mid d}(1-p^{-\kappa})$. For $z\ge1$ the local estimate we need is
$$
\sum_{\substack{d>1\\z<\log d\le z+H}}\frac{a(d)}d F(d)
=\kappa\int_z^{z+H}\mathcal P_{\kappa t}(F)\,dt
+O_{B,H}\left(\kappa^2+\kappa(1+z)^{-B}\right).
\tag{4}
$$
Here $F(d)$ abbreviates $F(K,L^\downarrow)$, and $\mathcal P_\lambda(F)$ denotes its expectation in the shuffle. The proof works on any subinterval of the window, with the same error. It only requires the quantitative prime number theorem.

Consider the measures on positive real numbers
$$
P=\sum_p\frac{1-p^{-\kappa}}p\,\delta_{\log p},
\qquad Q(dt)=\frac{1-e^{-\kappa t}}t\,dt.
$$
On any interval $I\subset[z,z+H]$, $z\ge0$, including any choice of endpoints,
$$
|(P-Q)(I)|\ll_{B,H}\kappa(1+z)^{-B}.
\tag{5}
$$
For $z\ge1$ integrate $e^{-t}(1-e^{-\kappa t})/t$ against $d(\vartheta(e^t)-e^t)$, where $\vartheta(x)=\sum_{p\le x}\log p$. The test and its derivative are $O(\kappa e^{-t})$ by writing $(1-e^{-\kappa t})/t=\int_0^\kappa e^{-rt}dr$. Partial summation and $\vartheta(x)-x\ll_B x/\log^B x$ prove (5). Bounded $z$ is immediate. In particular both local masses are $O_H(\kappa)$. Their local first moments are $O_H(\min(1,\kappa(z+H)))$ by the same calculation. Summing (5) on unit intervals and integrating $Q$ gives for either measure, or any convex combination $M$,
$$
M((0,t])\le \log(1+\kappa t)+O(1).
$$

Regard these measures as supported on one-entry lists. Multiply lists by concatenating, ignoring order, and write $*$ for convolution on such lists. For $M$ as above set
$$
\Xi_M=\sum_{j\ge0}\frac{M^{*j}}{j!}.
$$
The term at $j=0$ is unit mass at the empty list. Let $s$ denote the sum of the entries of a list. The total mass with $s\le t$ is at most $\exp M((0,t])\ll1+\kappa t$. The nonempty mass with $z<s\le z+H$ is $O_H(\kappa)$ uniformly. For bounded $z$ expand the exponential after removing the constant term. For $z\ge1$ use $s\,\Xi_M=(sM)*\Xi_M$ on that interval. The mass is at most
$$
O_H\left(\frac{\min(1,\kappa(z+H))(1+\kappa(z+H))}z\right)=O_H(\kappa).
$$

Differentiate along $M=\theta P+(1-\theta)Q$ to get
$$
\Xi_P-\Xi_Q=\int_0^1\Xi_M*(P-Q)\,d\theta .
$$
All series converge absolutely on bounded total sizes. For each existing list with sum $s\le z+H$, append $t$ from the positive part of $(z-s,z+H-s]$. Apply $F$ to the number and sorted proportions of the augmented list. The number of entries stays constant as $t$ varies. The total variation of this test in $t$ is at most $2H/z$, since changing $t$ by $\Delta$ changes the normalized list by at most $2|\Delta|/z$ in $\ell^1$ and sorting contracts that distance. Integration by parts in (5) bounds the signed inner integral by
$$
O_{B,H}\big(\kappa(1+\max(0,z-s))^{-B}\big).
$$
The empty list gives $O_{B,H}(\kappa(1+z)^{-B})$. Summing the other lists over unit intervals costs $O_H(\kappa^2)$, using a power greater than 1. The signed discrepancy estimate is essential here. The discrete and continuous measures cannot be close in total variation.

From $\Xi_P$ remove lists in which some prime occurs at least twice. The discarded mass is bounded above on the window by the convolution of $\Xi_P$ with
$$
\frac12\sum_p\left(\frac{1-p^{-\kappa}}p\right)^2\delta_{2\log p}
$$
in the total-size variable, by counting pairs of identical entries. This costs $O_H(\kappa^2)$ since $\sum_p(\log p)^2/p^2<\infty$ and each translated window in $\Xi_P$ has mass $O_H(1)$. On the lists left over the factorial cancels the number of orderings and gives exactly the squarefree weights in (4).

## 4. Where the shuffle comes from

For $k\ge1$ entries of $\Xi_Q$ with sum $t$, put $\lambda=\kappa t$ and write their proportions as $x_1,\ldots,x_k$. Before sorting, the density with respect to $\kappa\,dt\,dx_1\cdots dx_{k-1}$ on the simplex $\sum x_i=1$ is
$$
\frac1{k!\lambda}\prod_{i=1}^k\frac{1-e^{-\lambda x_i}}{x_i}.
\tag{6}
$$
This follows by the Jacobian $t^{k-1}$. For $k=1$ use point mass at 1.

Now order the cycles of a uniform permutation of $n$ labels uniformly at random. The probability of $k$ cycles in this order with specified sizes $n_1,\ldots,n_k$ summing to $n$ is $1/(k!\prod_i n_i)$, by writing the labels in a row and accounting for the possible rotations of each cycle. The $n$ spacings are uniform on their simplex. Grouped by these cycles, they have Dirichlet density
$$
(n-1)!\prod_{i=1}^k\frac{x_i^{n_i-1}}{(n_i-1)!},
$$
as follows by taking the simplex volumes inside each group. Multiply by the probability of the ordered cycle sizes and $e^{-\lambda}\lambda^{n-1}/(n-1)!$ for $J=n$. Sum over each $n_i\ge1$. The resulting density is
$$
\frac{e^{-\lambda}}{k!\lambda}\prod_{i=1}^k\frac{e^{\lambda x_i}-1}{x_i},
$$
exactly (6). This also proves the normalization in (4).

To pass from (4) to the variance, expand (1) in both factors of its square. In the integrated sum all terms with $(h,j)\ne(1,1)$ cost $O_B(\kappa+(1+T)^{-B})$ in absolute value even after insertion of the test. This is the absolute estimate from (8)–(11) and §6 of the [variance proof](rare-prime-survival-and-rh.md), since $|F|\le1$. The remaining term is
$$
\frac1{\kappa H}\int_0^\infty f_\kappa(u)^2
\sum_{\substack{d>1\\T-u<\log d\le T+H-u}}\frac{a(d)}d F(d)\,du .
$$
For $u>T/2$ use the local mass bound and the tail $\int_L^\infty f_\kappa^2\ll\kappa+e^{-L}$ proved there using RH. Otherwise apply (4). Coupling Poisson counts of different means by adding independent points changes the expectation by at most $2\min(1,\kappa(u+H))$ when replacing $\kappa t$ by $\kappa T$. Its integrated cost is $O_H(\kappa)$, since
$$
\int_0^\infty\min(1,\kappa u)f_\kappa(u)^2du
=\kappa\int_0^{1/\kappa}\int_v^\infty f_\kappa(u)^2du\,dv
\ll\kappa.
$$
Finally $\int f_\kappa^2=1+O(\kappa)$ and the normalizing mass has the same estimate as in (2) with $F=1$. This proves Theorem 1.

## 5. A separate count and a test for repeated zeros

The switch experiment lets us ask whether two or more primes have to act together to explain a fluctuation. At $X=e^{mV}$, $V>0$ fixed, the limiting fraction of variance they explain is
$$
\Phi(V)=1-\frac{1-e^{-V}}V.
$$
Consider a different experiment. Average the count over all the switches **before** squaring. Subtract the count with only 1 surviving, each with its own normalization. Set
$$
f_0(u)=e^{-u/2}(\mathbf1_{u\ge0}-2\mathbf1_{u\ge\log2}),\quad
C=\log(27/(4\pi))-\gamma_{\rm E},
$$
where $\gamma_{\rm E}$ denotes Euler’s constant. Let
$$
A(V)=\lim_{\kappa\downarrow0}\frac1\kappa\int_0^{V/\kappa}
(1-\kappa u/V)|f_\kappa(u)-f_0(u)|^2du .
$$
The normalized triangular weight means one averages the accumulated energy over all ending points between $0$ and $V$ on the rescaled logarithmic clock. The total limiting energy without cutoff or weight is $C$.

**Theorem 2.** For every $V>0$,
$$
\boxed{\quad\frac{A(V)}C\ge\Phi(V).
\quad\text{Equality for any one }V>0\ \Longleftrightarrow\
\text{all nontrivial zeta zeros are simple.}\quad}
\tag{7}
$$
In the simple case equality holds at every $V$. At $V=\log 2$ this is precisely the [finite sum criterion](finite-count-and-zero-multiplicity.md), with predicted limiting value $C\Phi(\log2)=0.052274356426\ldots$ for the unnormalized sum in that note. Here the two sides refer to distinct experiments. The comparison concerns limits only.

**Proof.** For the distinct signed ordinates $\gamma$ of nontrivial zeros set
$$
a_\gamma=\frac{1-2^{1/2-i\gamma}}{1/2+i\gamma},
\qquad d_\gamma=\text{multiplicity at }1/2+i\gamma .
$$
By (7) of the [multiplicity calculation](finite-count-and-zero-multiplicity.md), rescaled energy converges against each fixed bounded measurable test to the measure
$$
\sum_\gamma |a_\gamma|^2 e^{-v}
  [L_{d_\gamma-1}^{(1)}(v)]^2\,dv,\qquad v\ge0,
\quad \sum_\gamma d_\gamma|a_\gamma|^2=C.
$$
Here $L_j^{(b)}$ are generalized Laguerre polynomials. Apply the translation formula in §5 of that note, now leaving $V$ variable, to $(1-v/V)_+=1-v/V+(v-V)_+/V$. The integral with $e^{-v}$ alone is $\Phi(V)$. The difference is exactly
$$
A(V)-C\Phi(V)=
\frac{e^{-V}}V\sum_\gamma |a_\gamma|^2
\sum_{j=1}^{d_\gamma-1}(d_\gamma-j)[L_j^{(-1)}(V)]^2.
\tag{8}
$$
Every inner summand is nonnegative. For a repeated zero the $j=1$ term is positive because $L_1^{(-1)}(V)=-V$ and $a_\gamma\ne0$. This proves (7).

There is a stronger interpretation. Divide the limiting energy measure by $C$ and let $R$ be a draw from it. It has mean one. Equation (8) says that $R$ dominates a mean-one exponential random variable in convex order, since all its expected positive parts $\mathbb E(R-V)_+$ are at least as large and the means agree. Piecewise linear convex functions are linear functions plus positive combinations of such tests, and approximation gives the general assertion whenever the expectations exist. A repeated zero spreads this law out at every positive threshold. In particular
$$
\operatorname{Var}R-1=\frac2C\sum_\gamma d_\gamma(d_\gamma-1)|a_\gamma|^2.
\tag{9}
$$
Indeed in $vL_{d-1}^{(1)}$ the coefficient of $L_{d-1}^{(1)}$ is $2d$ by the [three-term recurrence](https://dlmf.nist.gov/18.9). Orthogonality with weight $ve^{-v}$ gives raw second moment $2d^2$ for this component before normalizing. Convergence follows from the logarithmic unit-interval zero count. Formula (9) describes the limiting law. Passing an unbounded test through a limit would require an additional estimate.

The common function in (7) has two elementary descriptions. It is both the chance of at least two cycles and the chance that a mean-one exponential waiting time ends before a uniform time in $[0,V]$. The arithmetic content is that the first law comes from prime interactions and the second is the sharp lower envelope of the zero profiles. Proving an upper bound matching (7) independently would resolve simplicity. The identification alone does not do so.

## 6. A check with every integer event included

The [calculation](../../certificates/prime-birth/prime_interaction_orders.py) expands the indicator for each integer directly in products of centered prime decisions. It updates the variance by number of distinct primes in the support and integrates between events. Small cases are checked against a literal sum over all switch settings. No Monte Carlo sampling is used. The results use floating-point arithmetic.

| $m$ at $X=2^m$ | One prime | Two primes | Three or more |
|---:|---:|---:|---:|
| 4 | 91.971% | 8.006% | 0.023% |
| 8 | 85.168% | 14.444% | 0.387% |
| 12 | 78.698% | 20.301% | 1.001% |
| 16 | 76.324% | 22.048% | 1.628% |
| 21 | 75.275% | 22.677% | 2.048% |
| Limit | 72.135% | 24.835% | 3.030% |

Run `python3 certificates/prime-birth/prime_interaction_orders.py --bits 21` to reproduce the comparison. Percentages are rounded individually. The test checks the finite variance decomposition. It cannot answer the question about all zeros.

[Prime coordinates and the counting clock](counting-projection-and-tensors.md) · [Two halves and RH](two-halves-and-the-riemann-hypothesis.md) · [The initial idea](../../ORIGINAL_IDEA.md)
