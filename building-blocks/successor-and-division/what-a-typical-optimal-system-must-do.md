# What a typical optimal system must do

**17 December 2026 · Proposed threshold rigidity theorem for review.** This note goes beyond [the dimension of the set of rates](the-dimension-of-counting-rates.md) and [existence at the threshold](almost-every-counting-rate.md). It uses RH through the earlier results. No independent review, formalization or priority claim is intended.

## 1. A rule that can be read from the error

Suppose we ask for the best accuracy generally available, and allow alternative real building blocks. We also require that the alternative list never fall more than a fixed number of entries behind the ordinary primes. At this accuracy there are still uncountably many choices for almost every desired counting rate. Can we say anything about the distant future of **every** such list?

The proposed answer is quite specific. Eventually all the changes have to be square roots. Moreover the logarithm of the next changed prime is close to three times that of the preceding one, with **summable relative errors**. This says something about what the rules have to be, even when we cannot choose between individual explanations of the count.

Write $P$ for the ordinary primes and $Q$ for a discrete Beurling system as in [the structural theorem](why-prime-roots-survive.md#2-statement). Let $\pi,\pi_Q$ count the generators and $N_Q$ count all products with multiplicities, including 1. Put $b=\log2/\log3$. We work with labels of bounded algebraic degree. Assume the zeros of $Z_Q$ and $\zeta$ agree with multiplicities on $\Re s>0$, or use either sufficient hypothesis of that structural theorem. Thus for example the simple condition $|\pi_Q-\pi|=O(1)$ suffices.

**Theorem.** Outside a single set of positive rates $a$ of Lebesgue measure zero, the following holds simultaneously for every such system. Suppose
$$
 N_Q(x)=ax+O((1+\log x)^b),\qquad
 \pi_Q(x)\ge\pi(x)-O(1). \tag{1}
$$
Then, after finitely many changes consisting of deletions or replacements by prime roots, the only remaining changes are replacements $p_n\mapsto\sqrt{p_n}$, infinitely many, at increasing ordinary primes. They obey
$$
 \sum_{n\ \rm large}\left|\frac{\log p_{n+1}}{3\log p_n}-1\right|<\infty,
 \qquad
 \frac{\log p_n}{3^n}\longrightarrow C\in(0,\infty). \tag{2}
$$
Furthermore $|\pi_Q-\pi|=O(1)$ and
$$
 \sup_{1\le x\le X}|N_Q(x)-ax|\asymp (\log X)^b
 \qquad\text{for all sufficiently large }X. \tag{3}
$$
The constants and the finite exceptions may depend on $Q$. In particular the bound in (1) cannot be strengthened to little-oh at such a rate. In the proof the lower bound on $\pi_Q$ can be replaced by finiteness of the set of outright deletions.

Conversely, any system of the described form with (2) satisfies (1) at its own rate. The construction in [Almost every counting rate](almost-every-counting-rate.md) supplies a continuum of examples for almost every rate, with any prescribed finite initial agreement.

**Scope.** This gives a sharp measure distinction at the transition, in particular with the extra observation $|\pi_Q-\pi|=O(1)$. The big-oh rates have full measure. The little-oh rates in this class have measure zero, yet have Hausdorff dimension one in every positive interval by [§6 of the dimension proof](the-dimension-of-counting-rates.md#6-a-family-attaining-the-dimension), which already gives the bounded prime-count difference. Without a lower bound on the prime count the argument below still forces arbitrarily long consecutive runs of near-tripling. A new obstruction is described in §8. This theorem gives no restriction at any **named** rate. The particular case $a=1$ in [Pavlenkov's revised question](https://arxiv.org/pdf/2611.37453) remains open here.

## 2. Bookkeeping and a typical upper bound on a jump

By [the structural reduction](why-prime-roots-survive.md#2-statement), use the notation from [the dimension proof](the-dimension-of-counting-rates.md#2-a-formula-for-different-operations). Discard the countable set of rates attainable by finite changes. Order the changes by the increasing scales $q_i$ at which they first become visible, with $\ell_i=\log q_i$. For a deletion $(q,k,w)=(p,2,1)$, and for a replacement $(q,k,w)=(p^{1/j},j,j)$, $j\ge2$. Write
$$
 W_n=\sum_{i\le n}w_i\ell_i,\qquad Z_n=W_n+\Delta,\qquad
 X_n=\Delta+\sum_{i\le n}(k_i-1)\ell_i,\qquad \Delta=\log8.
$$
These primes are indexed by **visible order**, which becomes ordinary order when the remaining changes are square roots. Let $\mathcal S_n$ consist of all products of the first $n$ scales with exponents from 0 to $k_i-1$. Let $A_n$ be the union of $[\log s,\log s+\Delta]$ for $s\in\mathcal S_n$. We have $A_n\subseteq [0,X_n]$ and $X_n\le Z_n$. The total number of changes visible by $x$ is $O(1+\log\log x)$, so
$$
 \log Z_n\gg n .
$$
Also [the separated-scale bound (5)](the-dimension-of-counting-rates.md#3-every-sufficiently-separated-set-of-scales-makes-a-signal) and greedy covering give
$$
 |A_n|\ll Z_n^b\log(2+Z_n). \tag{4}
$$

Let $L_n$ be the log rate using only the first $n$ changes. Since a log-rate change has magnitude $O(1/q_i)$, summation on intervals $[t+j,t+j+1]$ of log scales gives
$$
 |\log a-L_n|\ll e^{-\ell_{n+1}}\log(2+\ell_{n+1}). \tag{5}
$$

For almost every rate and every system with that rate,
$$
 \ell_{n+1}\le W_n+C\log(2+W_n)\qquad(n\text{ sufficiently large}). \tag{6}
$$
To see this fix a bound on indices, allowing at most $D$ types. Among all prefixes of weight $W\le T$, the sum of $e^{-W}$ is at most
$$
 \prod_{p\le e^T}(1+D/p)
 \le \prod_p(1+eD p^{-1-1/T})\le\zeta(1+1/T)^{eD}\ll_D (1+T)^{eD}
$$
for $T\ge1$. The visible ordering is fixed by the decorated prime set. Taking $C>eD+5$, the sum over all prefixes of $e^{-W}(2+W)^{2-C}$ converges. By (5) the failure of (6) infinitely often puts the log rate in infinitely many intervals of these radii about the corresponding prefix values, a set of measure zero by the tail sum. The constants implicit in (5) cause no problem for sufficiently large $W$. Take the countable union over index bounds and pass between log rates and rates on compact intervals.

In particular, with $r_i=\ell_i/Z_{i-1}$,
$$
 \sum_i(r_i-1)_+<\infty,\qquad \log Z_n\asymp n. \tag{7}
$$
These use the exponential lower bound already obtained and the bounded step ratios following from (6).

## 3. Paying for a departure from tripling

We refine the length argument that led to the dimension bound. Define
$$
 \eta_i=\begin{cases}
 (1-r_i)_+,&\text{square root},\\
 1,&\text{any other type},
 \end{cases}
 \qquad
 T_n=\sum_{i\le n}\eta_i\log(Z_i/Z_{i-1}).
$$
We claim that for some fixed $\epsilon>0$,
$$
 |A_n|\gg Z_n^b \exp(\epsilon T_n). \tag{8}
$$

Choose $\epsilon$ sufficiently small, $B=b+\epsilon<1$. For every type other than a square root we can require $(1+w)^B<k$ by the strict inequality at $b$. There are only finitely many allowed indices. We can also require
$$
 1+r^B\ge (1+2r)^{b+\epsilon(1-r)}\qquad(0\le r\le1). \tag{9}
$$
Indeed for $\epsilon=0$ the difference is positive on $(0,1)$ since $((1+2r)^b-1)/r^b$ increases to one. The derivative of the difference at 1 is $-b/3$. This gives the inequality uniformly near 1 by continuity of the derivative. Near zero, $r^B$ dominates a constant times $r$ uniformly for $B$ bounded away from 1. Compactness of the remaining interval suffices.

Let $F$ be continuous, with $F(\Delta)=\Delta^b$ and constant logarithmic slope $b+\epsilon\eta_i$ on each $[Z_{i-1},Z_i]$. Use $F(t)=t^b$ below $\Delta$. It is increasing and $F(t)/t$ is nonincreasing, so $F$ is subadditive. In particular
$$
 F(Z_n)=Z_n^b\exp(\epsilon T_n),\qquad F(rZ)\ge r^B F(Z)\quad(0<r\le1).
$$
We maintain the two bounds
$$
 |A_n|\ge c_n F(Z_n),\qquad
 |A_n\cap[0,y]|\ge c_n F(y)\quad (\Delta\le y\le X_n)
$$
with $c_n$ bounded below. Begin late enough for all subsequent shifts to be above $\Delta$. Choose the first constant small, and at step $i$ only reduce it by the multiplier $\max(1,r_i)^{-B}$. The product is positive by (7). As in [the original prefix argument](the-dimension-of-counting-rates.md#4-the-sizes-of-the-jumps-that-must-occur), the exact length below $\Delta$ is $y$. For extending a prefix bound into a new copy at $a\ge\Delta$ use subadditivity, and for additional distances below $\Delta$ use the bounded derivative of $F$ on $[\Delta,\infty)$ wherever defined, taking the initial constant small.

Write $Z=Z_{i-1}$, $r=r_i$, $\ell=rZ$ and omit the index of the new type. In the disjoint case $\ell\ge X_{i-1}$ the $j$ copies before $j\ell$ suffice for the prefix bound since $F(j\ell)\le j\max(1,r)^B F(Z)$ for $j\ge1$. In the overlapping case retain only the prefixes through $\ell$ of the first $k-1$ copies and then the whole last copy. They suffice before each new start by $F(j\ell)\le jF(\ell)$.

For $r\le1$, in either case the new total length in units of $c_{i-1} F(Z)$ is at least $1+(k-1)r^B$. For a square root use (9). For the other types use $1+(k-1)r^B\ge(1+wr)^B$, again by increasing $((1+wr)^B-1)/r^B$. These bounds are at least $F(Z_i)/F(Z)$. For $r>1$ the copies are disjoint and $F(Z_i)/F(Z)=(1+w r)^{b+\epsilon\eta_i}\le k r^B$, absorbed by the permitted change of constant. This proves (8).

## 4. Finding long consecutive runs

Call a step good if it is a square root with $9/10\le r_i\le 11/10$. Other steps are called bad, for this proof only. By (7) the upper cutoff is automatic eventually. Equations (4), (7) and (8) give
$$
 T_n=O(\log(2+n)),\qquad
 \sum_{i\le n,\ \rm bad}\log(Z_i/Z_{i-1})=O(\log(2+n)). \tag{10}
$$
Thus at least a fixed positive fraction of the first $n$ steps are good for all large $n$, since $\log Z_n\gg n$ and a good step contributes a bounded amount. Each first bad step after a good step contributes a fixed positive amount to the sum in (10). Indeed $\ell_{i+1}\ge \ell_i$ and $Z_i\le 3.2Z_{i-1}$ at a good step. There are at most $O(\log(2+n))$ separate runs of good steps through $n$.

There are arbitrarily large $n$ with a run of good steps
$$
 t+1,\ldots,n,n+1,\qquad
 n-t\ge \rho n,\qquad t\ge n/2 \tag{11}
$$
for a fixed $\rho>0$. Otherwise the length of each successive completed run would be little-oh of its final index. To see the contradiction, let $a_j$ be the total number of good steps through the end of run $j$. This is comparable to the final index, so $a_j-a_{j-1}=o(a_j)$ and $\log a_j=o(j)$. But the bound for the number of runs gives $j=O(\log a_j)$. An infinite final run gives (11) directly. Shorten any sufficiently long run as needed to arrange $t\ge n/2$.

**Why the observation about primes matters.** At the indices (11), all original primes in the first $n$ changes are below $q_{n+1}$. For $i<n$, $\log p_i\le W_{n-1}\le Z_n/2.8$. For $i=n$, $\log p_n/Z_n\le 2.2/3.2$. Meanwhile $\log q_{n+1}\ge0.9 Z_n$. Evaluate the prime count difference strictly between the largest of those original primes and $q_{n+1}$. It equals minus the number of outright deletions in the first $n$ changes. The lower bound in (1) now proves that there are only finitely many deletions in the entire system.

The next two sections remove the logarithmic loss in (4) along (11). It is essential that all systems with a given typical rate are handled at once. No random model of their primes is assumed.

## 5. A second null set excludes spurious coincidences

We will test separated scales with a product of sine factors. Each term of low degree gives a signed sum of a few reciprocal scales. Here is the extra fact about typical rates which lets us recognize an exact match even when the scales together generate a field of very large degree.

Apart from a further null set of rates, for each system and all sufficiently large $j$ with $j,j+1$ good, the following is impossible. Take any $l\le j$ distinct scales $s_1,\ldots,s_l$ in $\mathcal S_j$ with successive ratios at least 8, signs $\epsilon_i=\pm1$, a scale $s\in\mathcal S_j$, and an integer $1\le h\le\exp(10 j^3)$. Require that the $j$th digits in $s_1,\ldots,s_l,s$ **are not all equal** and
$$
 \left|\sum_{i=1}^l\frac{\epsilon_i}{s_i}-\frac h s\right|\le e^{-10 W_j}. \tag{12}
$$

**Proof.** Fix the first $j-1$ changes, with $U=W_{j-1}$, and the digit choices, signs and $h$. As $p=p_j$ varies, the expression inside the absolute value takes the form $A+B/\sqrt p$ with fixed $A,B$. One of $A,B$ consists solely of a nonempty signed sum from the sine frequencies, namely the group whose digit differs from the digit of $s$. Its absolute value is at least $e^{-U}/2$ since the common digit is stripped, leaving scales at most $e^U$ still separated by a factor eight within the group. If (12) holds, $|B|\ge e^{-U}/3$ for large $U$, also in the case where it was $A$ that had the initial bound.

Goodness gives $p\le e^{2.3U}$ for large $U$. Two distinct positive integer choices of $p$ give values of $B/\sqrt p$ differing by at least $e^{-5U}$ for large $U$, by the derivative. Thus at most one $p$ can satisfy (12). This use of a near equality saves an entire choice of a large prime.

Fix a bound on the indices and on the constant in $j\le C\log(2+U)$. The latter restriction is valid eventually by sparsity. There are $\exp(O((\log(2+U))^3))$ choices of the remaining data in (12), since a scale has $O(j)$ bounded digits. By goodness of the two steps,
$$
 \ell_{j+1}\ge 0.9 Z_j\ge 0.9\cdot2.8 Z_{j-1}>2.5 U .
$$
Thus by (5) the log rate lies within $e^{-2U}$ of $L_j$ eventually. The sum of the lengths of these intervals is finite. In fact the count of earlier prefixes with $m\le U<m+1$ is at most $e^{m+1}(2+m)^{O(1)}$ by the estimate in §2. The remaining choices cost only $\exp(o(m))$. The tail sum proves the claimed exclusion on taking the countable union over bounds. No choice of a particular infinite list was made in covering this exceptional set.

## 6. When the sine test is linear to the required precision

Work along (11), now with finitely many deletions. Use a greedy separated set in $\mathcal S_n$, then strip the deleted factors as follows. Some one fixed deletion pattern occurs on at least $2^{-\#D}$ of the selected scales, where $D$ is the set of deletions. Keep this class and divide it by its common deletion product. We obtain pure root scales $s_i$ with successive ratios at least 8 and
$$
 m=\#\{s_i\}\gg_D |A_n|,\qquad
 s_i\le e^{0.6 W_n}\quad(n\ \rm large). \tag{13}
$$
The latter bound follows because the last $n-t$ steps are square roots, the old part has logarithmic width at most $W_t$, and $Z_t/Z_n\le 2.8^{-(n-t)}$.

Use [§3 of the dimension proof](the-dimension-of-counting-rates.md#3-every-sufficiently-separated-set-of-scales-makes-a-signal), taking $L=W_n$, $K$ a fixed common multiple of the indices with $K\ge2$, and $X=e^{(10K+20)L}$. In the notation of that proof, $P(z)$ is the integral of the truncated, oddly extended counting error against
$$
 X^{-1}V(x/X)\prod_{i=1}^m (1+z\sin(2\pi x/s_i))\,dx .
$$
Here all the selected signs are positive. That proof gives the following estimates, with the implicit constants independent of $n$.
$$
 \sup_{-1\le z\le1}|P(z)|\ll L^b,\qquad
 P'(0)\gg_D m,\qquad
 \sum_l |[z^l]P(z)|\le (1+L)^{C_1}. \tag{14}
$$
The sign-function errors cost $o(1)$ in the coefficient sum, and $P(0)=0$. A sawtooth term of degree $l$ requires, after pairing conjugates, a match
$$
 \left|\sum_{i\in I}\frac{\epsilon_i}{s_i}-\frac h s\right|
 \le X^{-1},\qquad |I|=l,\quad h\ge1,\quad
 s\in\mathcal S=\bigcup_m\mathcal S_m,\quad s\le X^4. \tag{15}
$$

Fix a sufficiently small $\delta>0$ shortly and put $J=\lfloor\delta n\rfloor$. We show that the total absolute contribution in degrees $2\le l\le J$ is $o(1)$.

**Large harmonics.** There are $\exp(O(n^2))$ signed subsets of at most $J$ indices since $m\le\exp(O(n))$. Also $(1+\log X)^{O(1)}=\exp(O(n))$ scales occur up to $X^4$. For a fixed signed subset and $s$, the sum of $1/h$ for matches with $h>e^{n^3}$ is
$$
 O\!\left(e^{-n^3}+\frac{e^{0.6 L}}{X}\right).
$$
Indeed there are at most $1+2s/X$ choices and $h\gg s e^{-0.6 L}$ by separation and (13). This proves negligibility. If $s$ uses any later change, $s\ge e^{0.9 Z_n}$, already forcing $h>e^{n^3}$ for all sufficiently large $n$. It remains to take $s\in\mathcal S_n$ and $h\le e^{n^3}$.

**Recent digits.** If any digit after $t$ differs among the scales of (15), let $j$ be the last such index. Multiply (15) by the common product after $j$, at most $e^L$. The stripped scales lie in $\mathcal S_j$ with the same separation. The new tolerance is at most $e^{-10 W_j}$, $l\le j$ if $\delta<1/2$, and $h\le e^{10 j^3}$ since $j>t\ge n/2$. This is exactly the case excluded in §5. Thus all digits after $t$ are common.

**Old digits.** After stripping the common product we have a sum of $l+1$ terms involving reciprocal scales from $\mathcal S_t$, with magnitude at most $e^L/X$. Each scale has integral $K$th power. The field of all terms in this sum has degree at most $K^{l+1}$. Multiplying by $\prod_{i\le t} p_i^K=e^{K W_t}$ clears the denominators, since every stripped scale has $K$th power dividing that integer. All conjugates of each reciprocal scale have magnitude at most one. By the norm of a nonzero algebraic integer, a nonzero sum has magnitude at least
$$
 \exp\big(-K^{l+1}(K W_t+\log(l+h+1))\big).
$$
Choose $\delta>0$ so small that $\delta\log K<\rho\log(2.8)/2$ and $\delta<1/2$. The exponent in absolute value is $o(L)$ since $W_t+\Delta\le (L+\Delta)2.8^{-\rho n}$, $W_t$ grows exponentially in $n$, and $\log h\le n^3$. Thus the sum must be exactly zero.

But the reciprocals of different pure root scales are linearly independent over the rationals. They are positive $K$th roots of rationals, and no ratio of two different ones is rational by prime factorization. Apply [Carr and O'Sullivan, Theorem 1.1](https://arxiv.org/pdf/math/0703522#page=2), or the classical independence theorem of Besicovitch. The target $h/s$ is a rational multiple of one such reciprocal. When $l\ge2$ an exact match is impossible. This proves the claimed negligibility.

**Higher degrees.** Choose a fixed $0<z_0<1/2$ so small that $(1+L)^{C_1}z_0^{J+1}=o(1)$, possible since $\log L=O(n)$. It is important to choose a small fixed argument instead of paying a derivative loss proportional to $n$. Equation (14) gives
$$
 P(z_0)=z_0P'(0)+o(1)\gg m,\qquad |A_n|\ll Z_n^b \tag{16}
$$
along the unbounded set of indices (11).

## 7. The last changes and the size of the error

By (8) and (16), $T_n$ stays bounded along a subsequence. It is nondecreasing, hence bounded everywhere. Each transition from a good step to a bad one costs at least a fixed increment as in §4. There are infinitely many good steps, so eventually every step is good. The convergence of $T_n$ and (7) imply
$$
 \sum_{i\ \rm large}|r_i-1|<\infty .
$$
Eventually $Z_i/Z_{i-1}=1+2r_i$, so $\log(Z_i/3^i)$ has absolutely summable increments and $Z_i/3^i$ tends to a finite positive limit. Since $\log p_i=2r_i Z_{i-1}$, the same conclusions hold for $\log((\log p_i)/3^i)$ and $(\log p_i)/3^i$ respectively. This gives both claims in (2). Also $q_{i+1}>p_i$ eventually, so only a bounded number of replacement intervals overlap. The prime-count conclusion follows.

For (3) the lower bound now works at **every** sufficiently large index $n$, taking $t=\lceil n/2\rceil$ in §6 and fixing a common smaller $\rho>0$. By (8), (13) and (16) the integral is at least $c W_n^b$ for some $c>0$. Replacing the truncated error by the whole one costs $O(X^{-1})$. The integral from $|x|>X^2$ is $o(1)$ by (1) and the second moment $O(X^2)$ of the probability measure. For instance $(\log(2+|x|))^b\ll|x|^{1/2}$ on the tail, which costs $O(X^{-1})$. Thus the supremum through $X^2$ is $\gg W_n^b$. The logarithms of these consecutive cutoffs grow in bounded ratio by (2), proving the lower bound throughout. The upper bound is in (1).

For the converse, between $q_n$ and $q_{n+1}$ the floor expansion gives $O(2^n)$ rounding error and $O(x\sum_{i>n}q_i^{-1})=O(1)$ linear tail, as in [the dimension construction](the-dimension-of-counting-rates.md#6-a-family-attaining-the-dimension). Equation (2) gives $2^n\ll(\log x)^b$. The zero matching and prime-count properties follow as in that construction.

## 8. What remains if more primes may be deleted

Consider just the product-count bound in (1) together with the zero or prime-count matching hypothesis, allowing an unbounded deficit of primes. Equations (4)–(12) still apply. The test of §6 still bounds the number of separated **pure root** scales by $O(Z_n^b)$ along (11). It is the reduction from all the scales to a fixed deletion pattern in (13) that may now have an unbounded cost.

For example a low-degree signed sum of reciprocals of scales with the same root digits and different deletion factors can be an exact rational multiple of one radical. The independence theorem cannot rule this out. Individual integer harmonics in the single-index calculation still have a controlled total by the positive product over deleted primes. It is the combined effect of many different indices of the same root pattern that is missing from the sharper argument. The [dimension result](the-dimension-of-counting-rates.md) avoids that difficulty by accepting a logarithmic loss.

## 9. Small exact examples

There is an actual obstruction to simply declaring all mixed matches absent for the deletion scales. For the first six deleted primes,
$$
 \frac{1}{10}-\frac{1}{105}+\frac{1}{2310}=\frac{1}{11}.
$$
The three scales on the left increase by factors above eight. They hit the **first** harmonic on the right, and the sign in the cubic term of the test with the deletion signs included is negative. Indeed the coefficient of $\sin(A-B+C)$ in $\sin A\sin B\sin C$ is positive, and the four Möbius signs multiply to $-1$.

Run [the finite checks](../../certificates/prime-birth/typical_optimal.py) with Python 3.10 or later and assertions enabled.

~~~sh
python3 certificates/prime-birth/typical_optimal.py
~~~

Of 20,480 such signed triples over divisors of $30{,}030$, 42 hit a first harmonic and 24 have negative sign. The script also checks a rational special case of the one-free-prime argument and enumerates signed sums on nine separated pure radical scales. The latter uses coordinates in an independent basis of radicals. The independence theorem is a mathematical input. Finally it tests (9) at 99,999 interior points for $\epsilon=0.02$ in floating point. The proof uses only the existence of a sufficiently small positive $\epsilon$.
