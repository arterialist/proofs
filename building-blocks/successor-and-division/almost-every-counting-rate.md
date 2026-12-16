# Almost every counting rate at the threshold

**17 December 2026 · Proposed metric theorem, for review.** This is the existence part at the transition in [the dimension of possible counting rates](the-dimension-of-counting-rates.md). It uses the same short-interval estimate under the verified classical RH as [the prescribed-rate construction](many-arithmetics-with-one-count.md#3-the-prime-input). No independent review, formal verification or priority is claimed.

## 1. What changes if we can choose the rate?

One can look at just the rates where alternative multiplication rules are known to exist. One can also turn the question around. Imagine choosing a desired rate from an ordinary interval, uniformly at random. What is the smallest error power at which we can find rules to match it?

With the hypotheses of [Theorem 1 of the dimension note](the-dimension-of-counting-rates.md#1-what-the-dimension-measures), the proposed answer for a fixed multiple of a logarithmic power is
$$
 b_0=\frac{\log2}{\log3}=0.630929\ldots
$$
with probability one. Below this power there is almost surely no system at that rate, even allowing infinitely many changes of different kinds. At that power one can almost surely choose among a continuum of systems, all with the ordinary zeros in the open right half-plane. The exceptional set can depend on the assumptions, but we can insist on agreement with usual counting up to **any prescribed finite cutoff**.

This is a statement about Lebesgue measure. It gives no conclusion about a particular rate such as $1$. [Pavlenkov's revised conjecture](https://arxiv.org/pdf/2611.37453) concerns exactly that rate and a further requirement that the error divided by $(\log x)^{b_0}$ tend to zero.

We prove the following more general existence result. Fix a type in [the table of changes](the-dimension-of-counting-rates.md#2-a-formula-for-different-operations). Either delete a prime, with $(k,w)=(2,1)$, or replace it by its $w$th root, with $k=w\ge2$.

**Theorem.** For almost every $a>0$, for each $B>1$, there are continuum many discrete systems $Q$ with all of the following properties.

1. Their generators and products agree with the ordinary ones through $B$. All products are simple. There are finitely many preliminary deletions and square-root replacements, then infinitely many changes of just the chosen type.
2. With $N_Q$ counting products and $b=\log k/\log(1+w)$,
$$
 N_Q(x)=ax+O((1+\log x)^b).
$$
3. The ratio $Z_Q(s)/\zeta(s)$ is holomorphic and nonzero on $\Re s>0$, with value $a$ at one. Prime counts differ by $O(1)$ for roots and by $O(1+\log\log x)$ for deletions.

The full-measure set may be taken common to all types and all $B$, by countable intersection, using integer $B$ first. For square roots, the converse below $b_0$ follows from the dimension upper bound by taking a countable sequence of exponents increasing to $b_0$. A [further argument about typical rates](what-a-typical-optimal-system-must-do.md) derives the eventual growth of every such system at the threshold when the count of primes has bounded deficit. The same reasoning works for the corresponding type-restricted upper bounds.

## 2. A step that works for most remainders

Work in the logarithm of the rate. Each tail change adds $\sigma f_w(p)$ with
$$
 f_1(p)=-\log(1-1/p),\quad \sigma=-1,\qquad
 f_w(p)=\log\sum_{j=0}^{w-1}p^{-j/w},\quad \sigma=+1\quad(w\ge2).
$$
We want an exact infinite sum of the positive magnitudes, with a small specified total $t$. Write $I=[z,2z]$, $z=e^{-u}$ for $u$ sufficiently large. Put
$$
 z'=z^{w+1}u^{12},\qquad
 u'=(w+1)u-12\log u,\qquad
 I'=[z',2z'],\qquad Y=z^{-w}.
$$
Our goal at one step is $t-f_w(p)\in I'$ for $t\in I$.

Partition $I$ into $M=\lceil4z/z'\rceil$ equal cells of length $d=z/M$. Ignore the finitely many shared endpoints or assign each to a specified side. For a cell with endpoints $l,l+d$, every prime satisfying
$$
 l+d-2z'\le f_w(p)\le l-z' \tag{1}
$$
works for all its points. Since $f_w(v)\sim v^{-1/w}$ and $-f'_w(v)\sim v^{-1-1/w}/w$, the corresponding real intervals for $p$ lie in some $[cY,CY]$, $0<c<C$ depending only on $w$, and have lengths comparable to $Y^{1+1/w}z'=u^{12}$. They have bounded overlap since $z'/5\le d\le z'/4$.

Call a cell bad if there are fewer than two primes in its interval. We claim that their total length is
$$
 O_w(z u^{-9}). \tag{2}
$$
Indeed use [the Selberg estimate derived under RH](many-arithmetics-with-one-count.md#3-the-prime-input), by a bounded number of dyadic intervals,
$$
 \int_{cY}^{CY}|\psi(v+h)-\psi(v)-h|^2\,dv\ll_w Yh(\log Y)^3 ,
$$
where $h$ is a sufficiently small constant times $u^{12}$ and $\psi$ counts prime powers with the logarithm of the prime as weight. Each bad interval contains $(v,v+h]$ for a set of starting points of length at least $h$. The contribution of primes on it is $O_w(\log Y)$, and of higher prime powers is $O_w((\log Y)^2)$ since there is at most one power for each exponent $\ge2$ in the interval for large $Y$. The integrand is therefore at least $h^2/4$. Bounded overlap shows there are at most $O_w(Y u^3/h^2)$ bad cells. As $M\asymp Y/u^{12}$ this proves (2).

## 3. Keeping infinitely many choices

In each good cell fix two distinct primes satisfying (1). This gives two maps from the cell into $I'$, each a **translation**. No control of the density of their images at individual points is needed. For any measurable $S\subset I'$ the fraction of $I$ covered by preimages under either choice, over all good cells, is at most
$$
 \frac{2M|S|}{z}\le10\,\frac{|S|}{z'}. \tag{3}
$$

Repeat on $I_n=[z_n,2z_n]$, starting at $n=0$ with $u_0=u$, $z_0=z$. The recursion for $u'$ gives
$$
 u_{n+1}\ge1.8u_n,\qquad u_n\asymp (w+1)^n u_0. \tag{4}
$$
For the second estimate, the upper bound is immediate. Divide the recursion by $(w+1)^{n+1}$ and sum the subtractions. Their sum is $O_w(1+\log u_0)$ since $\log u_n\le\log u_0+n\log(w+1)$.

By (2) and (3) the initial fraction that can reach **any** bad cell after $n$ successful choices is $O_w(10^n u_n^{-9})$. The sum is $O_w(u_0^{-9})$ since $1.8^9>10$. Thus outside a set of length $O_w(z u^{-9})$ in $I$, **every** sequence of the binary choices lasts forever, giving
$$
 t=\sum_{n\ge0} f_w(p_n),\qquad p_n\in[c z_n^{-w},C z_n^{-w}]. \tag{5}
$$
The identity follows since the remainder tends to zero. The prime bands are disjoint. Two paths first differing at a given level choose different primes in that band forever, even if they choose the same primes in some other bands. There are continuum many distinct sets.

## 4. Moving this almost-full interval to any part of the line

Here the finite prefix must reach the desired location without using any prime needed later. We supply details because an approximation by unrestricted finite products alone would not ensure this.

Fix $B>1$ and a compact interval of log rates $[-A,A]$. For small $z$ cover it by $O_A(1/z)$ intervals of length $z/2$ with centers $r$. For each center we will make a finite prefix with log rate $L$ satisfying
$$
 |L-(r-\sigma\,3z/2)|\le z/8 . \tag{6}
$$
Then for every log rate $v$ in that interval, $t=\sigma(v-L)$ lies in $[z,2z]$.

First make a fixed finite collection of square-root changes at primes above $B^2$ to bring the log rate above $A+2$. This is possible since $\sum_p f_2(p)$ diverges. We may now only need to subtract a bounded positive amount in (6). Take ordinary primes larger than all those used and larger than $B$, in increasing order, deleting one if its $f_1(p)$ fits in the remaining amount, otherwise skipping it. Reserve all primes in the band $[cY,CY]$ of (5), and stop at $T=Y^{3/2}$, before the next band by construction.

To check the accuracy, the first skipped prime for reasons of size occurs before a fixed bound independent of $r,z$ by divergence of $\sum_p f_1(p)$. The remaining amount then stays smaller than the last tested term, up to the reserved band. Indeed successive terms eventually have ratio less than two in the larger-to-smaller direction by the prime number theorem, and we can begin that far out. Subtracting the smaller term when it fits keeps the remainder below it. Just before the band the remainder is thus $O_w(1/Y)$. Between $CY$ and $2CY$ the available terms have sum $\gg_w 1/\log Y$, so some prime must again be skipped for reasons of size. The same argument then gives remainder $O(1/T)=o(z)$ by the stopping point, proving (6). An exact zero remainder causes no problem. The initial choices and the first reserved band can be sorted as a finite prefix, leaving only the prescribed type thereafter.

By §3 at most $O_w(z u^{-9})$ of the length of each covering interval fails to have our expansions. Over the compact interval this costs $O_{A,w}(u^{-9})$. Taking $u$ to infinity gives outer measure zero for the set without the desired expansions. A countable union over compact intervals gives the assertion on the whole log line, hence also on the positive rate line.

## 5. The error and the meaning of the endpoint

By (4) and (5) the visible scales $q_n=p_n^{1/w}$ have $\log q_n=u_n+O_w(1)$. The usual separation of complete powers and inclusion-exclusion gives, for $q_n\le x<q_{n+1}$ beyond the prefix, a rounding cost $O(k^{n+1})$ and a remaining linear tail $O(x\sum_{i>n}q_i^{-1})=O(1)$ as in [the dimension argument](the-dimension-of-counting-rates.md#6-a-family-attaining-the-dimension). By (4) and $(w+1)^b=k$, these are $O((1+\log x)^b)$. The same expansion gives the asserted rate by (5) and the prefix. Uniqueness of all products follows by raising to a common multiple of the root indices, then using ordinary unique factorization. Also $q_{n+1}>p_n$ eventually by the recursion. The prime count and Euler quotient assertions follow exactly as in the dimension argument.

The proof changes the **target** in the exceptional-set estimate. For a specified rate we must keep finding enough good primes close to the remainders of that particular target. Here we can discard the small part of the line that ever meets trouble. The map at each step is a translation in the log rate, so we know how much the discarded length can grow when pulled back. This is the reason the power at the endpoint is attainable for almost every rate even though the same bound for the prescribed rate one remains a separate problem.


## 6. A finite example

For square-root replacements try the actual rule (1) twice. Here the endpoints are convenient rationals, with the chosen next remainder $z'$ shown explicitly in place of the asymptotic formula in §2. The [checker](../../certificates/prime-birth/dimension_of_rates.py) counts the available primes for every cell, using rational upper and lower bounds for the exponential in $f_2^{-1}(v)=(e^v-1)^{-2}$. Run it with Python 3.10 or later and assertions enabled.

~~~sh
python3 certificates/prime-birth/dimension_of_rates.py
~~~

| Current $z$ | Next $z'$ | Cells | Cells with fewer than two primes | Smallest prime count in a cell |
|---:|---:|---:|---:|---:|
| $1/40$ | $1/800$ | 80 | 0 | 2 |
| $1/800$ | $1/1{,}000{,}000$ | 5,000 | 0 | 2 |
| $1/800$ | $1/1{,}280{,}000$ | 6,400 | 1 | 1 |
| $1/800$ | $1/1{,}600{,}000$ | 8,000 | 10 | 0 |

The first two rows give a concrete guarantee for every log increment in $[1/40,1/20]$. There are at least four different pairs of prime replacements leaving a positive remainder between one and two millionths. Indeed the first row gives at least two possible first choices for the entire cell. Each remaining amount lies in the interval covered by the second row, with at least two further choices. The prime ranges are disjoint by (1). The last two rows show that asking for a smaller remainder can cost this uniform guarantee. A bad cell means the rule cannot supply two primes that work everywhere on that cell. Individual targets may still have other solutions. This illustration neither proves the infinite result nor predicts an exceptional rate.
