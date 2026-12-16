# When fast reciprocal sums and products have to be transcendental

**17 December 2026 · Research draft for review.** The proof uses the truncated Vojta inequality for rational points, via the [two-variable estimate and its proof](how-far-can-you-divide-a-sum.md#2-two-variable-estimate). This is a proposed strengthening of a growth criterion, with no claim of independent refereeing, formal verification or priority. The easier [argument for Hančl's original cube question](how-far-can-you-divide-a-sum.md) is independent of the calculations below.

## 1. Three operations, the same test

How much freedom does repeatedly dividing by whole numbers give you? Choose a list of positive numbers $1/t_i$. You can add them, multiply together $1-1/t_i$, or multiply together $1+1/t_i$. In the second case, if the $t_i$ are distinct primes, the product is the limiting fraction of the integers that remain when all multiples of those primes have been discarded. For a finite list this is inclusion-exclusion. For an infinite list with summable reciprocals the leftover tail density is bounded by the sum of its reciprocals.

As the $t_i$ grow faster, it becomes harder to hit a specified target exactly. The comparison with one rational approximation at a time suggests a boundary at growth base 3. Taking the arithmetic of the last operation into account brings that upper bound below 3. The question of the best possible boundary remains.

**Theorem.** Let $2\le a_1\le a_2\le\cdots$ be integers, with $a_n\ge n^{1+\delta}$ eventually for some fixed $\delta>0$. Write
$$
 g(a)=\limsup_{n\to\infty}(\log a_n)^{1/n}.
$$
For arbitrary positive integers $c_n$ put $b_n=a_n c_n$. For **each** of the numbers
$$
 \sum_{n\ge1}\frac1{b_n},\qquad
 \prod_{n\ge1}(1-1/b_n),\qquad
 \prod_{n\ge1}(1+1/b_n),
$$
the following implications hold.

| If its value is | Necessary bound |
|---|---:|
| Rational | $g(a)\le2$ |
| Algebraic of degree at least three | $g(a)\le1+\sqrt2$ |
| Quadratic irrational | $g(a)\le\sqrt7$ |

In particular for $g(a)>\sqrt7=2.64575\ldots$ all three numbers are transcendental for **every** choice of the $c_n$. For example take $a_n=2^{\lceil (27/10)^n\rceil}$. The result does not include equality at $\sqrt7$.

Compare the rational unit-numerator case of [Laursen, *Transcendence criteria for infinite products of algebraic numbers*, Theorem 2.1](https://arxiv.org/pdf/2503.01575#page=3) and the criteria for sums in [*Transcendence of certain sequences of algebraic numbers*](https://doi.org/10.1007/s40993-024-00553-2). The product test there with $\beta=0$ uses a base $3+\delta'$ for some $\delta'>0$. Here the numerator of each increment is one and we use a recent geometric input. See also [Gravgaard, Hančl and Kristensen on expressible sets](https://arxiv.org/abs/2605.26839). These comparisons do not address arbitrary numerators or signed sums.

## 2. What a very accurate last step would have to look like

As in [the surface argument](how-far-can-you-divide-a-sum.md#2-two-variable-estimate), let $x$ be rational and $t\ge2$ integral, put $L=\log t$, and use either
$$
 u=x+1/t\quad\text{or}\quad u=x(1-1/t).
$$
Write $h(x)=\log\max(|a|,b)$ in lowest terms $x=a/b$, $b>0$. Suppose $x\to\xi$, $t\to\infty$, with $\xi$ a fixed **real quadratic irrational**. Let $\xi'$ be its conjugate and put $T=-\log|u-\xi|$.

The estimate off the exceptional curves from §2 of the companion argument works unchanged in degree two. For each fixed $\epsilon>0$ it gives
$$
 T\le 2h(x)+L+\epsilon(h(x)+L) \tag{1}
$$
eventually away from finitely many curves. The part requiring degree at least three was the exclusion of the curves. We will need just these two extensions, for each fixed $\eta>0$.

1. In the additive case, and in the multiplicative case if $\xi+\xi'\ne0$, when $h(x)\le(3/4-\eta)L$ one has either (1) or $T\le4h(x)+O_{\epsilon,\eta}(1)$.
2. For multiplication with $\xi'=-\xi$, when $h(x)\le(1-\eta)L$ one has (1) **unless**
$$
 t=\frac{3x^2+\xi^2}{2(x^2-\xi^2)}. \tag{2}
$$

To prove these assertions it suffices to consider a subsequence on one fixed exceptional curve violating (1). Take the smooth projective normalization $C$ over $\mathbb Q$. As shown in the [exceptional-set argument](how-far-can-you-divide-a-sum.md#why-the-exceptional-set-cannot-contain-a-subsequence), $C$ has genus zero and $t$ has at most two geometric poles. It has exactly two, since $x$ takes the irrational value $\xi$ at a limiting pole. They are conjugate, with common order $m\ge1$. The value of $x$ at the other pole is $\xi'$. There are rational points on $C$, hence $C$ is a projective line over $\mathbb Q$.

Let $e$ be the degree of $x$ on this line. For rational points on a fixed projective line a nonconstant rational function of degree $j$ changes height $H$ to $jH+O(1)$. This follows by writing the function as two coprime homogeneous polynomials, bounding their common divisor by a fixed resultant and using compactness on the real unit circle for the lower bound. Since $t$ has degree $2m$ and takes positive integral values, we have
$$
 h(x)=\frac{e}{2m}L+O(1). \tag{3}
$$
Choose a coordinate $z$ over $\overline{\mathbb Q}$ taking the two poles to $\infty,0$ respectively. Approach $\infty$ along the selected subsequence. The function $t$ is a Laurent polynomial with highest power $m$ and lowest power $-m$. All orders used below are local orders on the smooth curve.

The violation of (1) means $u-\xi=o(1/t)$. From the definition of $u$, the order of $x-\xi$ at $\infty$ is exactly $m$, and that of $x-\xi'$ at 0 is $m$ by conjugation. Write $\ell$ for the order of $u-\xi$ at $\infty$, also the order of $u-\xi'$ at 0. These orders are finite since $u$ takes rational values at the sequence of rational points. Then
$$
 T=(\ell/m)L+O(1),\qquad
 e=m+k\quad(k\ge0),\qquad \ell>e+m. \tag{4}
$$
The strict inequality uses the positive margin in (1).

### The polynomial obstruction

Write $x=P/Q$ with coprime polynomials in $z$ of degree at most $e$. In fact both have degree $e$ and nonzero constant terms, since the values at both poles are finite and nonzero. Set
$$
 A=P-\xi Q,\qquad B=P-\xi'Q.
$$
They are coprime. The exponents in $A$ run from 0 to $k$ and those in $B$ from $m$ to $e$, with nonzero endpoints. Define
$$
 R=(u-\xi)tQ,\qquad R'=(u-\xi')tQ.
$$
These Laurent polynomials have respective highest exponent $e+m-\ell$ and lowest exponent $\ell-m$. The identity we use is
$$
 RB-R'A=
 \begin{cases}
 (B-A)^2/(\xi-\xi'),& u=x+1/t,\\
 cA^2+(d-c)AB-dB^2,&u=x(1-1/t),
 \end{cases}
 \quad c=\frac{\xi'}{\xi'-\xi},\quad d=\frac{\xi}{\xi-\xi'} . \tag{5}
$$
Indeed $R=At+Q$ or $At-P$ respectively, and $R'$ uses $B$ instead of $A$.

In the first assertion of §2, (3) gives $m>2k$ and the coefficient of $AB$ in (5) is nonzero. If $\ell>2e$, the highest exponent of $RB$ is less than $m$ and the lowest of $R'A$ exceeds $m+2k$. Yet on the right the exponents of $A^2$ are at most $2k<m$, those of $B^2$ at least $2m>m+2k$, and those of the nonzero $AB$ all lie in $[m,m+2k]$. This is impossible. Consequently $\ell\le2e$ and (3)–(4) give $T\le4h(x)+O(1)$.

In the second assertion (3) gives $m>k$, and $c=d=1/2$. By (4) the exponents of $RB$ are strictly below $e$ and those of $R'A$ strictly above $e$. Since $2k<e<2m$, (5) forces $RB=A^2/2$. As $R$ is Laurent and $A,B$ coprime, $B$ has no nonzero root. Thus $B$ is a monomial and $e=m$. Solving $(At-P)B=A^2/2$ with $P=(A+B)/2$ gives (2). This proves both assertions. The finitely many possible curves for each tolerance allow the bounded errors to be taken uniformly.

### Why the exception matters

Write $r=\xi^2\in\mathbb Q$ in (2). Direct substitution gives
$$
 u=x\frac{x^2+3r}{3x^2+r},\qquad
 u-\xi=\frac{(x-\xi)^3}{3x^2+r}.
$$
The error can really be cubed. For instance set $r=1/5$, take positive odd $a,b$ with $5a^2-b^2=4$, and put $x=a/b$, $t=(b^2+3)/2$. Starting at $(1,1)$ the map $(a,b)\mapsto(9a+4b,20a+9b)$ gives infinitely many examples with $x\to1/\sqrt5$. They are examples of individual steps.

At any step (2), $T=3L+O(1)$ because $x-\xi$ has magnitude comparable with $1/t$. But (2) cannot occur twice in succession. Indeed $x^2/r=(2t+1)/(2t-3)$ is a ratio of odd integers. The corresponding ratio for $u$ is multiplied by $((t-1)/t)^2$, whose exponent of 2 is nonzero. For the next step starting at $u$ the ratio could no longer be a quotient of odd integers.

## 3. Controlling the tails without a regular growth assumption

Sort the $b_i$ for the sum and the minus product. For the plus product take its reciprocal and sort the $b_i+1$, using $(1+1/b_i)^{-1}=1-1/(b_i+1)$. This preserves the algebraic degree of a nonzero value. Denote the sorted sequence by $t_i$. In all cases $t_i\ge a_i$. Repetitions are permitted.

Let $x_n$ denote the partial sum or minus product and $\xi$ its limit. All the limits are positive and no partial value equals the limit. With
$$
 L_n=\log t_n,\qquad S_n=\sum_{i=1}^n L_i,\qquad
 T_n=-\log|x_n-\xi|,
$$
we have $h(x_n)\le S_n+O(1)$, and
$$
 |x_{n-1}-\xi|\asymp\sum_{i\ge n}1/t_i .
$$
For products this follows by taking logarithms, using convergence and the positive limit. Fix $s$ strictly between $1/(1+\delta)$ and 1. Since $\sum t_i^{-s}<\infty$, there is a fixed $c=1-s>0$ such that $T_{n-1}\ge cL_n-O(1)$. If $\xi$ is algebraic, evaluating its minimal polynomial gives $T_{n-1}\le (\deg\xi) h(x_{n-1})+O(1)$. Thus for some fixed $M$ and all large $n$,
$$
 S_n\le M S_{n-1}. \tag{6}
$$
We shall not need Roth's theorem.

Suppose that the claimed bound $g_*$ on $g(a)$ fails. Choose
$$
 g_*<\lambda<D<g(a).
$$
There are arbitrarily large $n$ where $S_n/D^n$ is a new record. Fix $h$ so large that $D^{-h}<c(1-1/D)$. Then
$$
 S_{n-h}\le D^{-h} S_n<cL_n.
$$
Choose $j\le n-h$ maximizing $S_j/\lambda^j$ up to that index. We have $n-j=O(1)$ uniformly. Indeed
$$
 \frac{S_n}{M^h\lambda^{n-h}}\le \frac{S_{n-h}}{\lambda^{n-h}}
 \le\frac{S_j}{\lambda^j}
 \le\frac{S_n}{D^{n-j}\lambda^j},
$$
so $(D/\lambda)^{n-j}\le(M/\lambda)^h$. In particular $S_j$ grows at least exponentially in $j$. For each $i\le j$ the tail from $i$ through $n-1$ costs at most $n/t_i$ and the rest costs $O(e^{-cL_n})=O(1/t_i)$. Including the lower bound from the first summand gives
$$
 T_{i-1}=L_i+O(\log n),\qquad
 S_{j-r}\le \lambda^{-r}S_j\quad (0\le r<j). \tag{7}
$$
The first estimate is needed only for $i=j$ and the few preceding indices. It avoids assuming that just after a chosen record there is no long cluster of equal or comparable denominators.

## 4. Growth at the selected records

We work along these $j$, writing $o(S_j)$ for errors negligible there, also when using a fixed number of earlier indices. By (6) all the nearby $S_i$ are comparable to $S_j$.

If $\xi$ is rational, $T_{j-1}\le h(x_{j-1})+O(1)$ gives $S_j\le2 S_{j-1}+o(S_j)$, contradicting (7) with $\lambda>2$. For $d\ge3$ use the [two-variable lemma](how-far-can-you-divide-a-sum.md#2-two-variable-estimate) for $x=x_{j-2}$ and $t=t_{j-1}$. As the tolerance can be arbitrarily small, (7) gives
$$
 L_j\le 2S_{j-2}+L_{j-1}+o(S_j),\qquad
 S_j\le2 S_{j-1}+S_{j-2}+o(S_j).
$$
This contradicts $2/\lambda+1/\lambda^2<1$.

### Quadratic limits

Here $\lambda>\sqrt7$. For each nearby $i\le j$ we have the elementary bound
$$
 L_i\le 2S_{i-1}+o(S_j). \tag{8}
$$
First consider addition or multiplication with nonzero trace $\xi+\xi'$. Pass to a subsequence where $L_{j-1}/S_{j-2}$ has a limit.

* If that limit is at most $4/3$, then $S_j\le 3 S_{j-1}+o(S_j)\le 7 S_{j-2}+o(S_j)$ by (8).
* Otherwise $h(x_{j-2})\le(3/4-\eta)L_{j-1}$ for some fixed $\eta>0$. The first assertion of §2 shows that $L_j\le4 S_{j-2}+o(S_j)$, since in (1) the term $L_{j-1}$ is itself at most $2 S_{j-2}+o(S_j)$. Again $S_j\le7 S_{j-2}+o(S_j)$.

Both contradict (7).

For the remaining case, multiplication with trace zero, consider a pair ending at $i=j$ or $i=j-1$, so that $x=x_{i-2}$, $t=t_{i-1}$ and $u=x_{i-1}$. Passing to subsequences if necessary we may fix for each pair whether (2) holds and assume the ratios $L_{i-1}/S_{i-2}$ have limits.

If (2) fails for the pair, there are two possibilities.

* If the ratio has limit at most 1, $S_i\le 6 S_{i-2}+o(S_j)$ by (8).
* If the limit exceeds 1 the second assertion of §2 gives
$$
 L_i\le S_{i-1}+S_{i-2}+o(S_j).
$$
Thus $S_i\le2 S_{i-1}+S_{i-2}+o(S_j)\le7 S_{i-2}+o(S_j)$.

This suffices when (2) fails for $i=j$. If it holds then $L_j=3L_{j-1}+o(S_j)$, so
$$
 S_j=S_{j-2}+4 L_{j-1}+o(S_j).
$$
Now (2) fails for $i=j-1$, by the exponent of 2 argument. In the first possibility above $S_{j-2}\le 2 S_{j-3}+o(S_j)$. Hence $S_j\le9 S_{j-2}+o(S_j)\le18 S_{j-3}+o(S_j)$ by (8). In the second possibility $S_j\le5 S_{j-2}+4 S_{j-3}+o(S_j)$. Both are impossible since
$$
 18<(\sqrt7)^3,\qquad 5\sqrt7+4<(\sqrt7)^3.
$$
This proves the theorem.

## 5. The relation to missing primes

For example, delete the ordinary primes in a list $p_1<p_2<\cdots$ with $p_n\ge n^{1+\delta}$ eventually. If their survivor density is algebraic, it follows that
$$
 \liminf_{X\to\infty}\frac{\#\{i:p_i\le X\}}{\log\log X}\ge\frac{1}{\log\sqrt7}.
$$
Indeed for every $\lambda>\sqrt7$ we have $\log p_{n+1}\le\lambda^{n+1}$ eventually. Use $p_n\le X<p_{n+1}$, and let $\lambda$ decrease to $\sqrt7$. If the density has degree at least three, replace $\sqrt7$ by $1+\sqrt2$. In particular the algebraic factors contributed by **finitely many** prime-root replacements in [the density formula](why-prime-roots-survive.md#2-statement) cannot be compensated exactly by an arbitrarily sparse list of outright deletions. An infinite product of algebraic numbers can have a transcendental value. This last observation is why the conclusion here does not cover infinitely many replacements.

## 6. Exact checks

Run the [check script](../../certificates/prime-birth/reciprocal_growth.py) from the repository root with Python 3 and SymPy 1.14.

~~~sh
python3 certificates/prime-birth/reciprocal_growth.py
~~~

It checks (5) and the cubic formulas symbolically. It enumerates 2,686,700 triples of orders in the ranges $1\le m\le200$, $0\le k<m$, $e+m<\ell\le e+2m$, and verifies the separations of exponents used above. It checks 100 exact quadratic examples up to an 826-bit $t$, including failure of the integer condition for an immediate repeat. It also verifies the last growth inequalities on 2,003,001 integer configurations. The geometric estimate, treatment of exceptional curves and passage to the limit are mathematical arguments, outside the scope of these tests.
