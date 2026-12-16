# How far can you divide a sum?

**17 December 2026 · Proposed solution to a question in Hančl (1996), for review.** The main external input is the truncated Vojta inequality on a rational surface and on curves. This argument has not been independently reviewed or formalized. I have not established priority or whether a prior solution exists.

## 1. The question

Start with $1/8$. Cube its denominator to get $1/512$. Cube that denominator to get $1/134217728$, and continue forever. Before you add the fractions, you may divide **each** one by any positive whole number you choose. There is no upper limit on these divisors. Can you make the sum a fraction? A square root? Any solution of a polynomial equation with integer coefficients?

[Jaroslav Hančl, *Transcendental sequences*, pp. 177 and 179](https://dml.cz/bitstream/handle/10338.dmlcz/136667/MathSlov_46-1996-2_6.pdf#page=4) proved the corresponding result using fourth powers and asked about cubes. The following gives a proposed negative answer to all three questions.

**Theorem.** For every sequence of positive integers $c_1,c_2,\ldots$,
$$
\sum_{n\ge1}\frac1{2^{3^n}c_n}
$$
is transcendental. More generally, the same holds with $2$ replaced by **any fixed integer $b\ge2$**.

The useful extra information is that one partial sum turns into the next by adding the reciprocal of an integer. A bound for how close a single fraction can get to an algebraic number ignores this extra restriction. We make use of the restriction twice. For algebraic numbers of degree at most two, the denominators have enough common factors that we can simply cancel them. For higher degrees, we look at the arithmetic of a pair of variables together.

A [longer argument](fast-reciprocal-sums-and-products.md) covers more general lists of denominators as well as products. It is not needed below.

This question arose here in studying [when deletion of prime factors can be hidden from a count](why-prime-roots-survive.md). The multiplicative version of the lemma below works for the factors $1-1/p$ in the density of the integers left after such deletions. The result on sums itself does not require RH.

## 2. Two-variable estimate

For a rational number $x=A/B$ in lowest terms write $h(x)=\log\max(|A|,|B|)$, the logarithmic height. All logarithms are natural. Use either one of the two changes
$$
u=x+1/t,\qquad u=x(1-1/t),\qquad x\in\mathbb Q,\quad t\in\mathbb Z,\ t\ge2.
$$

**Lemma.** Fix a real algebraic number $\xi$ of degree $d\ge3$. Along any sequence with $x\to\xi$ and $t\to+\infty$, for every $\epsilon>0$ one eventually has
$$
-\log|u-\xi|\le 2h(x)+\log t+\epsilon(h(x)+\log t). \tag{1}
$$

We use [OpenAI, *Vojta's conjecture and strong Bombieri–Lang*, Theorem A, p. 2](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Vojtas-conjecture-and-strong-Bombieri-Lang-December-11-2026/paper.pdf). We use only the case of rational points over $\mathbb Q$, with a fixed smooth projective variety $X$, a reduced divisor $D$ with geometric normal crossings and a big line bundle $H$. Outside a proper closed set, it gives
$$
 h_{K_X+D}(P)\le N^{(1)}(D,P)+\eta h_H(P)+O_\eta(1). \tag{2}
$$
Here $N^{(1)}$ counts finite primes of contact with the divisor, weighted by $\log p$ and counted once. Finitely many excluded primes are harmless. The discriminant term is zero for $\mathbb Q$. See [the scope of the Lean statements](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/lean/docs/383.md), [Sutherland's checks](https://math.mit.edu/~drew/vojta/) and [the separate Alpöge and collaborator record](https://math.mit.edu/~drew/alpoge-anon-claude/project-06/index.html#VojtaConjectureProved). I use the mathematical statement (2). Checking those formal developments is separate from checking this deduction.

### The surface

Start on $\mathbb P^1_x\times\mathbb P^1_t$ and resolve the rational map to $\mathbb P^1_u$ by the following point blowups, giving a smooth projective surface $X$ with morphism $u$.

* For addition the only base point is $(\infty,0)$. Write $z=1/x$. Locally $u=[t+z:tz]$. After one blowup the chart $t=zv$ gives $[v+1:zv]$. Blow up the remaining simple base point $(z,v)=(0,-1)$. The other chart gives the same point and no others.
* For multiplication the two simple base points are $(0,0)$ and $(\infty,1)$. In coordinates at these points the two entries of $u$ form regular parameters up to units. Blow up each once.

Let $H_x,H_t$ be the pullbacks of the point divisors of the two factors. Use $H=H_x+H_t$, big as the birational pullback of an ample divisor. The canonical divisor satisfies
$$
K_X\sim -2H_x-2H_t+E
$$
with $E$ effective and exceptional. This follows directly from the Jacobian of a point blowup, which has one simple zero along the new exceptional curve. On the points under consideration $h_E\ge-O(1)$, since they avoid its support.

Take $D$ to be the sum of the fiber $t=\infty$ and all the fibers $u=\xi'$ as $\xi'$ ranges over the conjugates of $\xi$. This is defined over $\mathbb Q$. The conjugate fibers are disjoint and smooth. Indeed before resolving they are graphs of $x=\xi'-1/t$ or $x=\xi't/(t-1)$, respectively, and their strict transforms are smooth. No exceptional component occurs in a conjugate fiber. In the additive case the first exceptional curve has generic image $\infty$ and the second maps isomorphically to the $u$-line. In the multiplicative case each exceptional curve maps isomorphically to that line. The fiber at $t=\infty$ was untouched and meets the graphs transversely at distinct points. These observations verify the normal crossings requirement. By functoriality and additivity of heights,
$$
 h_{K_X+D}\ge -2h(x)-\log t+d h(u)-O(1). \tag{3}
$$

Write $u=a/b'$ in lowest terms with $b'>0$, and take $F$ the homogeneous integral minimal polynomial of $\xi$. Since $t$ is integral, away from finitely many primes every finite contact requires $p\mid F(a,b')$. This follows by reducing the two morphisms $t,u$ and their indicated fibers on a common model outside finitely many primes. As $u\to\xi$, factoring $F$ over $\mathbb C$ gives
$$
 N^{(1)}(D,P)\le\log|F(a,b')|+O(1)
 \le d h(u)+\log|u-\xi|+O(1). \tag{4}
$$
The same $h(u)$ occurs in (3) and (4), **after reducing the fraction**. No coprimality between $t$ and the old denominator is needed. Apply (2) with $0<\eta<\epsilon$ and absorb the bounded terms for large $t$. This proves (1) off a proper closed set.

### Why the exceptional set cannot contain a subsequence

Otherwise a fixed curve contains infinitely many of these rational points. Pass to its smooth projective normalization $C$, discarding singular points. We can take the curve geometrically integral over $\mathbb Q$, since distinct conjugate components meet in finitely many points. Both coordinate functions have limits along the sequence, $x\to\xi$ and $t\to\infty$. In particular $t$ is nonconstant. Let $B$ be its reduced pole divisor on $C$.

The points on $C$ have bounded $N^{(1)}(B,\cdot)$ since $t$ is integral. Indeed, the morphism $t:C\to\mathbb P^1$ carries $B$ into $\infty$, and this remains true outside finitely many primes. It follows that $B$ has at most two geometric points and $C$ has genus zero. To see this directly from (2), if $\deg(K_C+B)=2g-2+\deg B$ were positive, use $H=K_C+B$ and $\eta=1/2$. This would bound an ample height outside a finite set, contradicting finiteness of rational points of bounded ample height. This is the curve argument behind Siegel's theorem.

By compactness a subsequence converges in $C(\mathbb C)$ to a point $P_0$ of $B$ with $x(P_0)=\xi$. Morphisms from a smooth projective curve to the projective line are defined even at the poles, with value $\infty$ there. The Galois orbit of $P_0$ has size at most two, so the same is true of its image under $x$. This contradicts $d\ge3$ and proves the lemma.

## 3. Put the fractions in increasing order of denominator

Sort the numbers $b^{3^i} c_i$ with repetitions into $t_1\le t_2\le\cdots$. This is legitimate by absolute convergence. At most $n-1$ of the original denominators are less than $b^{3^n}$, so $t_n\ge b^{3^n}$. Set
$$
 L_n=\log t_n,\qquad S_n=\sum_{j=1}^n L_j,\qquad x_n=\sum_{j=1}^n 1/t_j,\qquad \xi=\lim x_n.
$$
The bound $h(x_n)\le S_n+O(1)$ follows by taking the product as a common denominator and using boundedness of the sums. Also,
$$
-\log(\xi-x_n)\ge L_{n+1}-O(\log(2+L_{n+1})). \tag{5}
$$
For example $\sum_j t_j^{-s}\ll 1+\log(1/s)$ for $0<s<1/2$ by $L_j\ge(\log b)3^j$, splitting at $3^j\asymp 1/s$. Bound the tail by $t_{n+1}^{-1+s}\sum_j t_j^{-s}$ with $s=1/L_{n+1}$. This even saves a logarithm in the error. In particular $\xi-x_n\le\exp(-(1-o(1))L_{n+1})$. Sorting allows an arbitrary number of original denominators to change places.

### Degree at least three

Apply (1) with $x=x_{n-1}$ and $t=t_n$, so $u=x_n$. Equations (1) and (5) give
$$
L_{n+1}\le 2S_{n-1}+L_n+o(S_n),\qquad
S_{n+1}\le 2S_n+S_{n-1}+o(S_n). \tag{6}
$$
To absorb the error in (5), first use any fixed tolerance to obtain $L_{n+1}=O(S_n)$, then let the tolerance tend to zero. For every $\lambda>1+\sqrt2$ the last inequality gives $S_n\ll_\lambda\lambda^n$ by induction, using $\lambda^2>2\lambda+1$. Take $\lambda<3$ as well. This contradicts $S_n\ge(\log b)3^n$.

### Degree one or two

For such a fixed $\xi$, a rational $a/q\ne \xi$ sufficiently close to it satisfies $|\xi-a/q|\gg q^{-2}$. For degree two evaluate the integral quadratic polynomial at $a/q$ and use the mean value theorem. Degree one is easier. Equations (5) and $q\le\exp(S_n)$ first give $L_{n+1}\le 3 S_n$ eventually, so $\log(2+L_{n+1})=O(n)$.

The true denominator divides the least common multiple of $t_1,\ldots,t_n$. Among the first $n$ sorted entries there are at least two **distinct original indices** $\ge n-1$. Their denominators share the factor $b^{3^{n-1}}$. Thus for $n\ge2$ the reduced denominator $q_n$ of $x_n$ satisfies
$$
 \log q_n \le S_n-(\log b)3^{n-1}.
$$
Use this in (5) and the degree-two bound. We obtain
$$
 S_{n+1}\le 3S_n-2(\log b)3^{n-1}+O(n).
$$
After division by $3^{n+1}$ the decrease is eventually at least $(\log b)/9$ at every step. This is impossible for the positive sequence $S_n/3^n$. All algebraic degrees have been excluded.

## 4. What has been used

The cube in the question is exactly where the elementary comparison with the square of a denominator loses its margin. The shared factors restore it for the two lowest degrees. For the other degrees the two-variable estimate gives room because $1+\sqrt2<3$. It applies the integer condition on the last divisor to a surface and then to the exceptional curves. Ignoring those curves would leave a genuine gap. The estimate deliberately says nothing about degree two on the exceptional curves.

This argument is about **all** choices of the $c_n$. Numerical agreement for a few choices could not establish it. Related criteria and terminology can be found in [Laursen, *Transcendence of certain sequences of algebraic numbers*](https://doi.org/10.1007/s40993-024-00553-2) and [*Transcendence criteria for infinite products of algebraic numbers*, §§1–2](https://arxiv.org/abs/2503.01575). The publication date of the question does not establish its current status. The [finite checks](../../certificates/prime-birth/last_reciprocal_charts.py) use SymPy to verify the six resolved affine charts over the base points and the two formulas at infinity. They force all 720 orders of six terms in each of bases 2, 3 and 12 and check 10,800 cumulative denominator bounds. Reproduce with Python 3 and SymPy 1.14.

~~~sh
python3 certificates/prime-birth/last_reciprocal_charts.py
~~~

The code checks polynomial identities and examples of the denominator argument. The use of (2) and the proof for infinitely many arbitrary choices require mathematical review.
