# The shape of counting and division

**A plain-language interpretation, followed by the proofs · 16 December 2026**

## Start with a hidden number

Imagine that a number has been chosen, but you can see it only through clocks. A six-position clock shows the remainder after division by six, from 0 to 5. Give yourself a new clock at each step of counting.

Suppose the hidden number leaves remainder 1 on the 2-clock and 2 on the 3-clock. It must leave remainder 5 on the 6-clock. The 6-clock adds no information. Now see what happens at the next two steps.

* **At 7, every reading is possible.** Add 60 to the hidden number. Every earlier reading stays the same, because 60 is divisible by 1 through 6. On the 7-clock the hand advances by four. Repeating that move visits all seven positions.
* **At 8, there are two possibilities.** For instance, if the 4-clock reads 1, the 8-clock can read either 1 or 5. The earlier clocks repeat after 420 steps. Adding 420 swaps those two possibilities on the 8-clock. One new bit settles which is right.

Every number after 1 does one of three things.

| What arrives | New readings still possible | Example |
|---|---:|---|
| A prime $p$ | All $p$ | 7 opens a new direction |
| A higher power of $p$ | $p$ | 8 adds one binary digit |
| A number with different prime factors | 1 | 6 combines earlier readings |

You can discover these three behaviors just by stepping the clocks. You never need to tell them which numbers are prime.

## What the higher-dimensional object is

Give each independent direction a column. In the columns for 2, 3 and 5, the number 12 is the point $(2,1,0)$. It has two twos and one three. The number 18 is $(1,2,0)$. Multiplying gives 216 at $(3,3,0)$, by adding the columns. Exact division is walking back along columns without going below zero.

There is a precise sense in which ordinary counting sees a projection of this object. Give the first three columns weights $\log 2,\log 3,\log 5$ and add up their contributions. The result for 12 is $\log 12$. Taking the exponential restores the usual number. **Up to a choice of units, this is the only linear projection that respects the order of all whole numbers.** The proof is below. Also, no fixed finite number of axes suffices if divisibility must mean moving forward in coordinates.

The number line is the projection. Primes are the first steps along the independent axes. There is a difference between showing this representation is forced by the arithmetic and claiming that some extra physical space causes primes to occur.

## Where tensors enter

A tensor product keeps all combinations of independent choices. Two clocks with 2 and 3 positions have six possible pairs of readings, and every pair occurs. That is a 6-clock. The 2-clock and 4-clock have eight conceivable pairs, but only four occur. A reading of 3 on the 4-clock, for example, rules out a reading of 0 on the 2-clock.

There are two useful ways to organize the same integers.

* For **remainders**, adding one advances all the clocks in parallel. A 6-clock can be separated into its 2-clock and 3-clock.
* For **factorizations**, multiplying by a prime advances just its column. Adding one can tie many columns together.

Consider three equally likely inputs, 7, 9 and 11. In a table with one row for each possible number of twos and one column for each odd part, the inputs all occupy the row for zero twos. Add one.

| Number | Number of twos | Odd part |
|---:|---:|---:|
| 8 | 3 | 1 |
| 10 | 1 | 5 |
| 12 | 2 | 3 |

Now knowing the row tells you the column exactly. Before the step the row told you nothing. The table of possibilities went from rank one to rank three. One step can create arbitrarily high rank in this way, even though it is reversible if subtraction is allowed.

## An experiment that finds the axes

Try treating a candidate $d$ as an independent direction. Multiply $a<d$ by $b<d^2$, both positive, with $b$ chosen so it cannot already be divided by $d$. Count how many consecutive exact divisions by $d$ the product permits.

For $d=6$, hold $a=4$ fixed. Try $b=1,3,9$. The products are 4, 12 and 36. They allow zero, one and two divisions by 6. For $d=8$, one division is possible since $2\times4=8$, but two are impossible under the rules. For $d=7$, even one division is impossible.

Put a mark in row 0, 1 or 2 for each pair according to its answer. Every column has one mark, so the number of occupied rows is the ordinary matrix rank. The ranks are exactly **1 for primes, 2 for higher prime powers and 3 for every remaining integer above one**. In the stronger version of the test one multiplier $a$ suffices to see all the rows for that $d$.

## Why this reaches RH

Count the new information admitted at each step. Seven equally possible readings contribute $\log 7$. Two possibilities contribute $\log 2$. A determined reading contributes zero. Through step $N$ the sum is exactly the logarithm of the smallest positive number that resets all the clocks. This is the classical function $\psi(N)$.

The Riemann hypothesis has been proved. See [Sutherland's checks of the Alpöge–Claude proof](https://math.mit.edu/~drew/shortgrh/) and [the separate OpenAI verification](https://math.mit.edu/~drew/erh/). Applied here, it says that this cumulative information follows the count itself, with the size of the discrepancy bounded on the square-root scale up to logarithmic factors. A million steps supply roughly a million natural units of information. The theorem controls how far the total can stray, even though individual gains are jagged.

Why should one half be special? A fluctuation of size $x^\beta$ is a wave whose amplitude grows by $2^\beta$ each time the counting horizon doubles. The functional equation pairs exponents $\beta$ and $1-\beta$. At $1/2$ a pair grows at the same rate. RH places every nontrivial zero there. The symmetry alone would allow a faster wave paired with a slower one. The proof ruling these out is where the deep arithmetic lies.

There is a further question. Could one frequency be repeated? We can repeatedly count with some prime directions suppressed. Each prime keeps all its powers together. Compare the two halves of the count, then vary how much is suppressed as the horizon grows. The [finite-count calculation](finite-count-and-zero-multiplicity.md) shows that a repeated frequency would leave strictly more of a specific early contribution. It gives a test for the unresolved simplicity question. No finite sample made here decides it.

---

## Mathematical details

### 1. Discovering directions using the clocks

Write $L_t=\operatorname{lcm}(1,\ldots,t)$. Fix a horizon $N$ and a uniformly distributed secret $Z$ modulo $L_N$. Let $C_j=Z\bmod j$. The earlier readings through $n-1$ fix exactly one congruence class modulo $L_{n-1}$. The number of equally likely readings on the $n$th clock is
$$
r_n=\frac{n}{\gcd(n,L_{n-1})}=\frac{L_n}{L_{n-1}}.
$$
This is $p$ at $p^k$ and 1 otherwise by unique factorization. Hence the conditional entropy is $\log r_n=\Lambda(n)$ and $\sum_{n\le N}\log r_n=\log L_N$. For two clocks the joint reading has $\operatorname{lcm}(a,b)$ equiprobable values. Their mutual information is
$$
I(C_a;C_b)=\log a+\log b-\log\operatorname{lcm}(a,b)=\log\gcd(a,b).
$$
In particular the readings are independent precisely for coprime moduli. For coprime $a,b$ the Chinese remainder isomorphism induces $\mathbb C^{ab}\cong\mathbb C^a\otimes\mathbb C^b$ by sending the basis index $j$ to $(j\bmod a,j\bmod b)$. The one-step cyclic permutation becomes the tensor product of the two one-step permutations.

### 2. A geometry defined before choosing primes

Start with the matrix $K(i,j)=\log\gcd(i,j)$, obtainable by repeated remainders. It is positive semidefinite since
$$
K(i,j)=\sum_{d\mid i,\ d\mid j}\Lambda(d).
$$
Define vectors $h_n$ by this Gram matrix, quotienting out zero lengths and completing. One realization uses an orthonormal basis $e_{p,k}$, one for each prime and positive depth,
$$
h_n=\sum_{p^k\mid n}\sqrt{\log p}\,e_{p,k}.
$$
Each basis vector is the difference of successive prime-power vectors divided by $\sqrt{\log p}$. Thus this realization spans the space. Every realization with dense span is equivalent by an isometry. In the original count order the squared distance of $h_n$ from the span of all earlier vectors is $\Lambda(n)$. The distance between two clocks satisfies
$$
\|h_a-h_b\|^2=\log\frac{ab}{\gcd(a,b)^2}.
$$

There is a way to identify primes intrinsically in this space. Define $S_a h_n=h_{an}-h_a$. The new vectors have Gram matrix $K$ again by $\gcd(ai,aj)=a\gcd(i,j)$. Thus $S_a$ extends to a linear isometry, and $S_a S_b=S_{ab}$. In the explicit basis it shifts the $p$ chain forward by $v_p(a)$ places. Therefore
$$
\dim(\operatorname{range} S_a)^\perp = \sum_p v_p(a)=\Omega(a).
$$
**Primes are exactly those multipliers whose isometry leaves one dimension missing.** The missing directions for $a$ and $b$ intersect in the missing directions for their gcd. No prime labels are needed to define either the metric or the isometry.

The map $h_n\mapsto h_{n+1}$ cannot even be affine on this space. The relation $h_6=h_2+h_3-h_1$ would imply $h_7=h_3+h_4-h_2$, which is impossible by orthogonality. To represent both operations linearly one can retain each integer as its own basis state, as in §4.

### 3. The unique order-preserving projection

For the exponent vector $(v_p(n))_p$ a linear functional is a completely additive function $F$, so $F(ab)=F(a)+F(b)$. Suppose it is nondecreasing and nonconstant. For $a,b>1$, set $j=\lfloor k\log a/\log b\rfloor$. Then
$$
b^j\le a^k<b^{j+1},\qquad jF(b)\le kF(a)\le(j+1)F(b).
$$
Divide by $k$ and let $k\to\infty$. It follows that $F(a)=c\log a$ with $c>0$. This is a linear map on finitely supported vectors. It need not be a bounded projection on the usual infinite-dimensional Hilbert space.

For the dimension claim, suppose $a\mid b$ if and only if every coordinate of $F(a)$ is at most the corresponding coordinate of $F(b)$ in $\mathbb R^D$. Choose $k$ distinct primes $p_i$ and let $b_i$ be the product of all but $p_i$. Some coordinate of $F(p_i)$ must exceed that of $F(b_i)$, hence must be strictly larger than that coordinate of every $F(p_j)$ with $j\ne i$. The $k$ different strict winners require $k$ coordinates. Thus $D\ge k$ for every $k$. This argument concerns the order of divisibility. Mere one-to-one encoding requires no such dimension.

### 4. Multiplication and successor on a tensor product

Use $\ell^2(\mathbb N_{>0})$ with basis $|n\rangle$. Define $U|n\rangle=|n+1\rangle$ and $V_a|n\rangle=|an\rangle$. They obey $V_a U=U^a V_a$. The adjoint $V_a^*$ performs exact division and sends nonmultiples to the zero vector. The underlying semigroup is classical. Compare [Cuntz on the $ax+b$ semigroup](https://arxiv.org/abs/math/0611541). Our successor on the positive integers is unilateral.

Prime exponents give an identification
$$
|n\rangle\ \longleftrightarrow\
\bigotimes_{p}|v_p(n)\rangle,
$$
using the zero-exponent basis vector at all but finitely many sites and then completing. A product is a simultaneous shift of the individual factors. To test an arbitrary candidate $d>1$ define $\nu_d(n)=\max\{j:d^j\mid n\}$ and $B_d=\{b\ge1:d\nmid b\}$. The alternate two-factor decomposition is
$$
|n\rangle\longleftrightarrow|\nu_d(n)\rangle\otimes|n/d^{\nu_d(n)}\rangle
\quad\text{in }\ \ell^2(\mathbb N_0)\otimes\ell^2(B_d).
$$

The operator Schmidt rank of $V_a$ here means the least number of separated terms $A_i\otimes B_i$ in a sum representing it. For $e_p=v_p(d)>0$ put
$$
m=\min_{p\mid d}\left\lfloor\frac{v_p(a)}{e_p}\right\rfloor,\qquad
M=\max_{p\mid d}\left\lceil\frac{v_p(a)}{e_p}\right\rceil .
$$
**Rank formula.** The operator Schmidt rank is $M-m+1$. Indeed the shifts possible on the first factor are the values $j=\nu_d(ab)$ for $b\in B_d$. Each is at least $m$. Some $p\mid d$ has $v_p(b)<e_p$, giving $j\le M$. Conversely every $m\le j\le M$ occurs for $b=d^j/\gcd(a,d^j)$. One prime attaining the maximum ceiling ensures $d\nmid b$, and $ab=\operatorname{lcm}(a,d^j)$ has $\nu_d(ab)=j$ by a prime attaining the minimum floor.

For each $j$, restrict the second-factor map $|b\rangle\mapsto|ab/d^j\rangle$ to the corresponding input columns and set it to zero elsewhere. The operators so obtained are nonzero and have disjoint input supports. Multiplying them by the corresponding first-factor shifts gives the upper bound. Taking the first-factor matrix entries from 0 to $j$ in any separated expression forces all those independent operators into the span of its second factors. This gives the lower bound.

Consequently all multipliers have rank one precisely when $d$ is prime. The ranks have maximum two for $d=p^e$, $e>1$. If $d$ has two or more distinct primes they are unbounded, by choosing $a$ to be progressively higher powers of one of them.

**A finite version with no factorization input.** For $1\le a<d$, $1\le b<d^2$, $b\in B_d$, form the tensor
$$
T_{j,a,b}=\mathbf1_{\nu_d(ab)=j}\quad(0\le j\le2).
$$
Its flattening with rows $j$ and columns $(a,b)$ has rank 1, 2 or 3 according as $d$ is prime, a proper prime power or has several prime factors. This is a matrix rank after grouping two indices. An unrestricted three-way tensor rank would be a different question.

For a prime, only row 0 is possible by Euclid's lemma. For $d=p^e$, $e\ge2$, the product can use at most $2e-2$ copies of $p$, and $a=p$, $b=p^{e-1}$ achieves row 1. If $d$ has at least two primes, write $d=uv$ with $1<u<v$ and $(u,v)=1$ by splitting its prime-power factors into two groups. Hold $a=u^2<d$ fixed and take $b=1,v,v^2$. All three are admissible and give rows 0, 1 and 2. In every case one fixed $a$ realizes all nonempty rows. Their independence follows from disjoint supports.

**Successor can produce unbounded rank.** Fix any prime $p$ and any $r$. Start with equal amplitudes on the $r$ distinct inputs $p^j(1+pj)-1$, $1\le j\le r$. The first factor is always $|0\rangle$, so their sum has Schmidt rank one. After applying $U$ the state is
$$
r^{-1/2}\sum_{j=1}^r |j\rangle\otimes|1+pj\rangle .
$$
Both families are orthonormal. It has rank $r$ and equal squared Schmidt coefficients $1/r$. The argument is about an ordinary matrix of coefficients. It makes no physical assertion.

### 5. How the tensor enters the finite count

For each prime axis let $Q_p=V_p V_p^*$ be the projection onto multiples of $p$. Write $P_x$ for the projection onto the first $\lfloor x\rfloor$ integer states. For $\kappa>0$ the diagonal operator
$$
T(\kappa)=\prod_p (I-p^{-\kappa}Q_p)
$$
is well defined as a strong limit of contractions, since each basis entry stabilizes. The product is a tensor product of one-axis operators. A number with two distinct primes needs two factors to change from zero as $\kappa$ increases from zero. A number $p^e$ needs only one. Hence
$$
\left.\frac{d}{d\kappa}\operatorname{Tr}(P_xT(\kappa))\right|_{0^+}
=\sum_{p^e\le x}\log p=\psi(x).
$$
This derivative is at a fixed finite cutoff. It measures exactly the information from the remainder clocks. With $m=1/\kappa$ the quantity
$$
\operatorname{Tr}\big((P_x-2P_{x/2})T(1/m)\big)
$$
is the imbalance $W_m(x)$ used in [the finite test for zero multiplicity](finite-count-and-zero-multiplicity.md). Its Mellin transform is $(1-2^{1-s})\zeta(s)/(s\zeta(s+1/m))$ for $\Re s>1$. Each axis contributes the local ratio $(1-p^{-s-1/m})/(1-p^{-s})$. The counting cutoff is where the axes interact.

The usual [von Koch equivalence](https://doi.org/10.1007/BF02403071) gives $\psi(x)=x+O(\sqrt x\log^2 x)$ by RH. This supplies the claimed control of cumulative information. Neither independence of the clocks nor the uniqueness of the projection establishes this bound by itself.

[Small exact tests](../../certificates/prime-birth/clock_tensor_checks.py) · [How large the whole-prime fluctuations are](rare-prime-survival-and-rh.md) · [Original account](../../ORIGINAL_IDEA.md)
