# A finite problem for the counter correction

**17 December 2026 · Research draft for review.** This continues [the finite-state model](what-every-finite-counter-must-forget.md) and [its staircase at larger differences](prime-steps-in-the-best-counter.md). We give a proposed limit for every remaining fixed parameter, show how to compute it without letting the state count grow and derive its behavior as the parameter tends to zero.

## 1. What changes below one half

Let $0<\alpha<1/2$ be fixed. Two devices count using a common random rule with $N$ states each. The rule is fixed before they run. Their counts can differ by up to $\exp(\alpha N)$. Let $V(N,\alpha N)$ be the best worst-case miss probability under the conditions in the first note. Put
$$
 C_N=\alpha N-\psi(N)V(N,\alpha N).
$$
When the allowed difference is large enough, some small divisors have to appear almost all the time in an optimal test distribution. Below one half the large primes alone have enough log weight to fill an entire difference. The competing demands of smaller factors then matter. The limit is given by a finite linear program.

**Proposed theorem.** $C_N\to C(\alpha)$, with $C(\alpha)$ given in §2. In particular
$$
 C(\alpha)=
 \begin{cases}
 3\alpha(1-2\alpha)\log2,&1/3\le\alpha<1/2,\\
 3\alpha(4\alpha-1)\log2+4\alpha(1-3\alpha)\log6,
       &1/4\le\alpha\le1/3.
 \end{cases} \tag{1}
$$
At the other end,
$$
 \boxed{C(\alpha)=\alpha\log\big((\lceil1/\alpha\rceil-1)!\big)+o(1)
       =\log(1/\alpha)-1+o(1)\quad(\alpha\downarrow0).} \tag{2}
$$
These are successive limits, first $N\to\infty$ for fixed $\alpha$, then $\alpha\downarrow0$. No joint uniformity is assumed.

## 2. The finite program

Choose an integer $K$ with $1/K<\alpha$ and
$$
 1/K\le 1/j-\alpha\quad
 \text{for every integer }j\ge2\text{ with }1/j>\alpha. \tag{3}
$$
The list of tests is finite. Smaller choices of $K$ are also useful if lower and upper certificates agree. Think of a row $i<K$ as permitting all cofactors from 1 through $i$ at price $\psi(i)=\log\operatorname{lcm}(1,\ldots,i)$. Row $K$ holds an entire remaining group of factors. Its probability is fixed at $\alpha$ and its price has already been counted in the main term.

Choose $y_1,\ldots,y_{K-1}\ge0$ with sum $1-\alpha$. Minimize
$$
 \sum_{i=1}^{K-1}\psi(i)y_i \tag{4}
$$
subject to
$$
 \sum_{i=1}^{K-1} y_i
  \min\left(\alpha,\left(\frac1j-\frac1{i+1}\right)_+\right)
       \ge\alpha(1/j-\alpha)
 \qquad(2\le j<1/\alpha). \tag{5}
$$
The minimum is $C(\alpha)$. Here $(r)_+=\max(0,r)$. Rows 1 and $K$ are different. Row 1 costs zero and has no weight on the left of (5). The program depends only on $\alpha$, however large the machines are.

## 3. Why these inequalities suffice for allocating weights

Partition the unit interval into columns of lengths $a_j=1/j-1/(j+1)$ for $1\le j<K$ with remaining length $a_K=1/K$ at the left. Column $j<K$ represents primes between $N/(j+1)$ and $N/j$. The last column represents everything supported at primes through $N/K$. In the limit, these are their fractions of total log weight by the prime number theorem. Put $s_i=1/(i+1)$ for $i<K$, $s_K=0$.

For now let $y_i\ge0$ for all $i\le K$ and $\sum_i y_i=1$. Seek a nonnegative array with
$$
 f_{ij}\le y_i a_j\quad(j\le i),\qquad f_{ij}=0\quad(j>i),
 \qquad\sum_j f_{ij}=\alpha y_i,\quad\sum_i f_{ij}=\alpha a_j. \tag{6}
$$
These are exactly the conditions for a flow from columns to rows with the stated capacities. By the max-flow min-cut theorem, every set of columns of total length $x$ must be able to send $\alpha x$ to the rows. Its capacity into a row $i$ is $y_i$ times the smaller of $\alpha$ and its accessible length. The least accessible set of length $x$ for every row at once is the leftmost segment $[0,x]$. It has accessible length $(x-s_i)_+$. Consequently the exact conditions are
$$
 \sum_i y_i\min(\alpha,(x-s_i)_+)\ge\alpha x
       \quad (x=1,1/2,\ldots,1/K). \tag{7}
$$
Necessity uses the actual sets of final columns. For sufficiency these inequalities also hold at every intermediate $x$, since the left side is concave between successive column endpoints and both sides vanish at zero. Thus they imply the cut bound for arbitrary sets of columns. This argument works also when some $y_i=0$.

If $y_K=\alpha$, conditions with $x\le\alpha$ are automatic from row $K$ alone. The one at $x=1$ holds with equality since $\alpha<1/2$. The others are (5).

## 4. Lower bound from the finite machines

As in [the staircase argument, §2](prime-steps-in-the-best-counter.md#2-the-test-distribution), take an optimal random discrepancy $M$ dividing the full lcm. Write $v=V(N,\alpha N)\to\alpha$ and $H=\psi(N)\sim N$. We have
$$
 C_N=\mathbb E(\alpha N-\log M)
    +\sum_{p^h\le N}\log p\;(\Pr(p^h\mid M)-v)=O_\alpha(1) . \tag{8}
$$
All terms are nonnegative. Let $I$ be the largest $i\le K$ for which $\operatorname{lcm}(1,\ldots,i)$ divides $M$. Put the log weights of the prime powers in $M$ into the columns defined above, using the base prime to decide the column. Divide by $H$. Along any subsequence take a further one on which the row probabilities and all expected column weights restricted to each row converge. Denote the limits by $y_i$ and $f_{ij}$.

The total on row $i$ tends in expectation, including its probability factor, to $\alpha y_i$, by the bounded slack in (8). The column sums tend to $\alpha a_j$ by the bounded excess in (8) and the prime number theorem. The upper bounds $y_i a_j$ are immediate. To see why $f_{ij}=0$ for $j>i$, on $I=i$ the integer $i+1$ fails to divide $M$. The expected log weight at primes through $N/(i+1)$ on this event is $O_K(1)$ by the argument of (5) of the staircase note, without any need to assume a sign for $Z-W_{i+1}$. This proves (6).

For every prime power $d\le K$, $\Pr(d\mid M)\ge\Pr(I\ge d)$. Keeping the terms through $K$ in (8) therefore gives the lower bound along this subsequence
$$
 \liminf C_N \ge\sum_{i<K} y_i\psi(i)+(y_K-\alpha)\psi(K).
$$
The terminal column in (6) forces $y_K\ge\alpha$. Transfer the excess $y_K-\alpha$ to row $K-1$. By (3) both rows contribute exactly $\alpha$ per unit probability to (7) at $1/j>\alpha$, including $j=1$. The remaining inequalities hold automatically from the new terminal mass. The cost cannot increase. Thus (4)–(5) give the asserted lower bound.

## 5. Constructing actual differences from a feasible array

Take a solution with $y_K=\alpha$ and $a_K<\alpha$. We will use the following construction for **any** such solution of (6), even if $K$ was chosen by a sharper certificate instead of (3).

First we can perturb it by an arbitrarily small amount to have $y_i>0$ and
$$
 0<f_{ij}< y_i a_j\qquad (j\le i,\ j<K).
$$
Here are details to ensure strict inequalities are available. Start with probabilities $1-\alpha,\alpha$ on rows $K-1,K$. Row $K$ takes the entire last column conditionally and takes each earlier column in the fraction $(\alpha-a_K)/(1-a_K)$. Row $K-1$ takes each earlier column in the fraction $\alpha/(1-a_K)$. Both fractions are strictly between zero and one. To give each $i<K-1$ a small positive probability, move that probability from row $K-1$ and assign the new row conditional fraction $\alpha/(1-s_i)$ of each permitted column. Subtract these flows from row $K-1$. For sufficiently small moves strict slack there persists. This supplies a strictly feasible array to mix into the given one.

Fix this perturbed array, let $b_i=\psi(i)$ for $i<K$, and set $B_0=\sum_{i<K}y_i b_i/(1-\alpha)$. Pick any small fixed $\epsilon>0$ and choose
$$
 r=\frac{\alpha N-B_0-\epsilon}{H-B_0}.
$$
Change the last row probability to $r$, and each earlier probability to $y'_i=y_i(1-r)/(1-\alpha)$. Denote $y'_K=r$. For large $N$ start the difference in each row at the following integer.

* In row $i<K$ take $\operatorname{lcm}(1,\ldots,i)$, with log cost $b_i$.
* In row $K$ take the full product of maximal powers at primes through $N/K$, with log cost $b_K(N)$.

For $j<K$ let $W_j$ be the sum of $\log p$ over $N/(j+1)<p\le N/j$. We need these large prime bands to have unconditional inclusion probability $r$ per prime. In each row the target conditional log total is $\alpha N-\epsilon$. For clarity, the required **unconditional** flow to row $i$ from the first $K-1$ columns in log units divided by $H$ is
$$
 y'_i(\alpha N-\epsilon-b_i)/H
$$
with $b_K=b_K(N)$ in that expression. The required column flows are $rW_j/H$. Totals agree since $rH+(1-r)B_0=\alpha N-\epsilon$. Row targets, column targets and capacities converge to those of (6) with column $K$ already removed. On the remaining allowed edges $j\le i,\ j<K$, make an $o(1)$ adjustment to the strictly interior array to realize the new totals. Indeed the bipartite graph is connected, since column 1 meets all rows and row $K$ meets all columns. Fix a spanning tree and eliminate its leaves one at a time, routing each small imbalance on the incident edge. The last imbalance vanishes by equality of totals. All used fractions remain separated from 0 and 1.

Conditionally on a row, use the adjusted flow divided by $y'_i W_j/H$ as the common inclusion probability in each permitted band. Apply [the narrow rounding lemma](prime-steps-in-the-best-counter.md#3-rounding-with-arbitrarily-small-fixed-loss) with tolerance $\epsilon/K$ per band. The resulting integer always costs at most $\alpha N$ in log units.

Any period supported on primes through $N/K$ divides the starting integer on row $K$. Any other period has exactly one larger prime $p$ in some column $j<K$, with cofactor at most $j$. Every row allowed to include $p$ has already included its cofactor. Thus every period is covered with probability at least $r$. By (3) of the staircase note $v\ge r$, giving
$$
 C_N\le(1-r)B_0+\epsilon.
$$
Taking the upper limit, then letting the perturbation and tolerance go to zero, proves (4)–(5) and convergence.

## 6. Short certificates for the two formulas

It is useful to prove the lower bound with a smaller truncation than (3) by pricing the cut inequalities directly. Take $y_K\ge\alpha$ in (7), subtract $\alpha$ from row $K$ and call the residual masses $z_i$, so $z_K=y_K-\alpha$ and $z_i=y_i$ otherwise. For $j\ge2$ with $1/j\ge\alpha$ we have
$$
 \sum_{i=1}^K z_i h_{ij}\ge\alpha(1/j-\alpha),\qquad
 h_{ij}=\min(\alpha,(1/j-s_i)_+).
$$
The cost in §4 is $\sum z_i\psi(i)$. Any nonnegative combination of these inequalities whose coefficient on each row is at most $\psi(i)$ gives a lower bound.

**Between one third and one half.** Use $K=4$ and multiply the $j=2$ inequality by $6\log2$. The coefficients on rows 1 through 4 are bounded by $0,\log2,(3/2)\log2,3\log2$, all at most their prices. This gives the first expression in (1). For the upper bound take $y_4=\alpha$, $y_2=3\alpha(1-2\alpha)$, $y_3=0$ and the balance in $y_1$. Condition (5) at 2 is an equality and the other cuts are automatic. Section 5 applies.

**Between one quarter and one third.** Use $K=7$ and multipliers
$$
 A=6\log2,\qquad B=12(\log6-\tfrac32\log2)
$$
at 2 and 3 respectively. On rows 2 and 3 the combined costs are $\log2$ and $\log6$. For later rows the following upper bounds use only $\alpha\le1/3$.

| Row | Coefficient at most | Available cost |
|---|---|---|
| 4 | $3A/10+2B/15$ | $\log12$ |
| 5 | $A/3+B/6$ | $\log60$ |
| 6 | $A/3+4B/21$ | $\log60$ |
| 7 | $(A+B)/3$ | $\log420$ |

All comparisons follow by clearing denominators and comparing integer products. This proves the second lower bound in (1). For equality take $y_7=\alpha$, $y_3=4\alpha(1-3\alpha)$, $y_2=3\alpha(4\alpha-1)$ and $y_1=1-2\alpha$. These are nonnegative, sum to one and saturate both cuts. Others follow from row 7. Use §5 again.

**Independent arithmetic checks on the program.** Run [counter_cut_certificates.py](../../certificates/prime-birth/counter_cut_certificates.py) with Python 3.10 or later and assertions enabled. The candidate row and cut sets were found with a numerical solver. The check reconstructs both sides with rational arithmetic, compares equalities by prime exponents, and bounds the remaining logarithms with a rational series tail. Twenty examples pass, including the following lower endpoints with errors below $10^{-10}$.

| $\alpha$ | $K$ used for the certificates | $C(\alpha)$ rounded down |
|---:|---:|---:|
| $2/5$ | 4 | 0.1663553233 |
| $1/3$ | 4 | 0.2310490601 |
| $1/4$ | 7 | 0.4479398673 |
| $1/5$ | 7 | 0.5801589916 |
| $1/10$ | 13 | 1.1637669654 |
| $1/50$ | 79 | 2.7501346544 |
| $1/100$ | 181 | 3.4314071065 |

The checks establish optimality in the finite programs, conditional on the reduction in §§3–5 for their interpretation as limits. They do not use measured state-machine errors. For example $\log100-1$ is about 3.605, still noticeably different from the true program value at $1/100$.

## 7. Why a factorial appears when $\alpha$ becomes small

Write $Y=1/\alpha$ and $n=\lceil Y\rceil-1$. First assume $\alpha<1/4$. The following feasible plan costs exactly $\alpha\log(n!)$. Partition $[0,1]$ from the left into consecutive strips of width $\alpha$, leaving a final strip of width in $[\alpha,2\alpha)$. Choose a strip with probability its length. A width-$\alpha$ strip supplies its whole length to its row. From the last strip use the fraction $\alpha$ divided by its length. Here "use" means the conditional amounts in (6), computed by intersecting each strip with each column. Each row uses length $\alpha$ conditionally, and each column supplies fraction $\alpha$ on average.

Assign the first strip to row $K$, with $1/K<\alpha$. Assign a strip beginning at $h\alpha>0$ to row $\lceil Y/h\rceil-1$. It is permitted to use that whole strip since its accessible interval begins no later than $h\alpha$. The last strip begins beyond $1/2$, so costs zero. The average price outside row $K$ is
$$
 \alpha\sum_{h\ge1}\sum_{d\ge2:\ hd<Y}\Lambda(d)
  =\alpha\sum_{m\le n}\sum_{d\mid m}\Lambda(d)
  =\alpha\log(n!),
$$
where $\Lambda(p^j)=\log p$ and $\Lambda(d)=0$ otherwise. The term $hd=Y$ is excluded even for integral $Y$. This proves the desired upper bound.

For the lower bound take an optimal plan, with $K$ chosen as in (3). Define
$$
 F(t)=\sum_{s_i<t}y_i,\qquad
 f(x)=Y F(x/Y),\qquad
 D(x)=f(x)-\lceil x\rceil\quad(0<x\le Y)
$$
and set $f,D$ to zero for nonpositive arguments. Row $K$ ensures $f(x)\ge1$ on $x>0$ in this range. The continuous form of (7) gives
$$
 \int_{x-1}^{x} f(w)\,dw\ge x\qquad(0<x\le Y).
$$
The ceiling function with zero extension gives equality. Summing the inequalities at $x,x-1,\ldots$ shows
$$
 \int_0^x D(w)\,dw\ge0. \tag{9}
$$
Monotonicity of $f$ gives $f(x)\ge x$ as well, so $D(x)\ge-1$, with $D\ge0$ on $(0,1]$.

At an integer $d\ge2$, $F(1/d)$ is precisely the probability in rows $i\ge d$ for $d\le K$, and is $\alpha$ if $d>K$. Thus the difference between the optimal cost and the strip cost is exactly
$$
 C(\alpha)-\alpha\log(n!)
    =\frac1Y\sum_{d\ge2}\Lambda(d)D(Y/d). \tag{10}
$$
The sum terminates since $f(x)=1$ for sufficiently small positive $x$. We show that the right side has lower limit at least zero.

Because it is nonpositive by optimality, its positive part before cancellation is at most the absolute negative mass, bounded by $\psi(Y)/Y=O(1)$. For each fixed $A>1$, $f(A)$ stays bounded as $Y\to\infty$. Indeed the terms with $A\le Y/d\le2A$ have total mass before multiplication by $D$ tending to $1/(2A)$ by the prime number theorem, and there $D(Y/d)\ge f(A)-\lceil2A\rceil$. In particular on every fixed $[\eta,A]$, $0<\eta<1<A$, the functions $D$ have uniformly bounded variation, being differences of bounded increasing functions. The prime number theorem and partial summation therefore give
$$
 \frac1Y\sum_{\eta\le Y/d\le A}\Lambda(d)D(Y/d)
    =\int_\eta^A D(x)\frac{dx}{x^2}+o_{\eta,A}(1). \tag{11}
$$
For precision, the distribution function error for the measure with masses $\Lambda(d)/Y$ at $Y/d$ on this compact interval is uniformly $o(1)$ by $\psi(t)\sim t$. Integration against bounded-variation functions follows by the step-function bound, with either endpoint convention.

For $1\le x\le A$, (9) gives $\int_1^x D\ge-\int_0^1D$. Integrating against the decreasing weight $x^{-2}$ on $[1,A]$ therefore costs at worst $-\int_0^1D$. The positive part on $[\eta,1]$ contributes at least $\int_\eta^1D$. The integral in (11) is consequently bounded below by $-\int_0^\eta D\ge-C\eta$ for an absolute constant $C$, using the bound on $f(1)$ from $f(2)$. The omitted portion of (10) at $x<\eta$ is nonnegative. The omitted portion at $x>A$ costs at worst $-\psi(Y/A)/Y$. First let $Y$ tend to infinity, then $\eta\downarrow0$ and $A\to\infty$. This proves the first equality in (2). Stirling's formula gives the second.

The factorial is a consequence of the identity adding $\log p$ over all prime powers dividing a number. The same identity measured the original cost of a single counting step. Here it appears in the total cost of protecting the ability to distinguish different counts.
