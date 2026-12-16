# How few readings can work?

**17 December 2026 · Research draft for review.** A counter may run through $T$ whole numbers, but how many times must we look at it? This is a different question from the longest time we need to wait. The distinction matters when a record has many frequencies but a limited set of possible causes.

For a specified family, the proposed answer is **logarithmically many random readings**, even allowing errors comparable to a small fraction of the natural fluctuations. This is an information bound. The decoder compares many candidate histories and can be computationally expensive. The argument has not been independently reviewed or formalized.

## 1. Result and prior information

Fix a sufficiently large starting prime $p$ and the family of infinite paths from [the branching construction](many-arithmetics-with-one-count.md). Write $\lambda=(5+\sqrt{17})/4$ and $\beta=\log 2/\log\lambda$. Each system deletes $p$, replaces prime $r_j$ by $q_j=\sqrt{r_j}$ at step $j$ and makes no other changes. Its count $N(x)$ has slope one. The construction provides common bands $Y_j\le r_j\le 3Y_j$ for $j\ge2$ with
$$
 \log Y_j\asymp_p\lambda^j,\qquad Y_{j+1}=Y_j^\lambda/(\log Y_j/32)^4.
$$
The first choice is near $(p-1)^2$ as specified there. The reader knows $p$ and the bands, but is not given the specific choices or future path. Put $M_T=(\log T)^\beta$. All implicit constants in this note may depend on $p$ and fixed exponents.

Take $s$ independent uniform indices from $\{1,\ldots,T\}$, allowing repeats. The observations consist of each index and the value $N(n)+z_n$ there. The full error array is fixed before selecting the indices and may depend on the true system. Write $B_T^2=T^{-1}\sum_{n\le T}|z_n|^2$.

**Theorem.** Fix any $0<\nu<2/3$.

* With $s=\lceil C\log T\rceil$ for sufficiently large $C$, a decoder recovers **every replacement of a prime at most $T^\nu$** with probability tending to one if $B_T=o(\sqrt{M_T})$. The conclusion also holds if $B_T\le c\sqrt{M_T}$ for a sufficiently small fixed $c>0$, using a robust comparison.
* No $s=o(\log T)$ uniformly achieves this guarantee for the whole smaller-order noise class. In fact for any such sample budget there are errors of size $o((\log(n+2))^{\beta/2})$ pointwise for which success averaged over paths tends to zero along a sequence of horizons. The reader can be randomized.
* With exact readings a simpler argument gives a necessary order at least $\log T/\log\log T$ along those horizons. The stronger logarithmic lower bound above is for uniform random samples with the stated noise class.

The theorem changes if locations can be aimed at specific candidate disagreements, or if errors are selected after the locations. The [example with a first split at 42 trillion](the-first-different-integer-count.md) makes the first distinction concrete.

## 2. A finite set of possible records

For large $T$ use every integer prime choice in the initial band and each band $Y_j\le T^2$ with $j\ge2$. We can use $[(p-1)^2,2(p-1)^2]$ for the first band. Keep only the candidates whose finite slope
$$
 a=(1-1/p)\prod_{j}(1+1/q_j)
$$
satisfies $|a-1|\le 4/T$. This finite dictionary contains the exact true record through $T$. The omitted roots exceed $T$ and their reciprocal sum is at most $2/T$ by the scale growth for all sufficiently large $T$. The number of candidate records is bounded by $T^{C_0}$ for a fixed $C_0$ because the sum of log band sizes is $O_p(\log T)$. This enumeration needs no test of whether a prefix extends to an infinite path.

The following estimates hold uniformly over the dictionary. Write $\mathcal U$ for the products of subsets of the selected square roots. Consecutive values have ratio bounded below by a constant greater than one. Indeed for $j\ge2$, $\log q_{j+1}\ge\gamma\log q_j$ for some fixed $2<\gamma<\lambda$ close enough to 2, uniformly from the start if $p$ is large. Also $\log q_1<\log q_2/(\gamma-1)$. Induction bounds the sum of all earlier logs by $\log q_j/(\gamma-1)$, so a last differing index gives separation. The dictionary includes $O(M_T)$ subset terms, since the number of bands is $\log_\lambda\log T+O_p(1)$. For each fixed $0<\eta<1$, there are $\gg_\eta M_T$ products of selected primes up to $T^\eta$, even if one specified factor is forbidden. Take all subsets through a fixed number of bands short of the last, omitting that factor. The sum of the retained log sizes can be made smaller than $\eta\log T$ by the geometric growth.

## 3. Many whole-number disagreements

Two dictionary entries $N_1,N_2$ differing on any requested prime satisfy
$$
 \frac1T\sum_{n\le T}|N_1(n)-N_2(n)|^2\gg M_T. \tag{1}
$$
To see this take a prime $r\le T^\nu$ replaced in just the first system, interchanging the two systems if needed. Choose $0<\eta<2/3-\nu$. Multiply $r$ by the $\gg M_T$ products $v\le T^\eta$ of the first system avoiding $r$, including 1. At the corresponding frequencies $1/\sqrt{rv}$, [Theorem 1 for one record](one-noisy-record.md#2-model-and-theorem) gives coefficients differing by $(1-1/p)/(2\pi i)+o(1)$ after removing each slope. The errors there are uniform because $d=p$ is fixed and the separation is uniform. Restoring the slopes changes these differences by $O(\sqrt{rv}/T)$ by summation by parts. Now use the Gram bound (4) of that note for these frequencies to get (1).

We also need a uniform fourth moment,
$$
 \frac1T\sum_{n\le T}|N(n)-n|^4\ll M_T^2. \tag{2}
$$
A second moment alone would allow rare large deviations to dominate. Here is a proof of (2).

Write $E(x)=N(x)-ax$ and $f(y)=\lfloor y\rfloor-\lfloor y/p\rfloor-(1-1/p)y$, a bounded periodic function of mean zero and period $p$. On $[0,T+1]$,
$$
 E(x)=\sum_{u\in\mathcal U,\ u\le T+1} f(x/u)+O(1)
$$
by the geometric tail. Use uniform measure there. At dyadic level $j$ partition this interval into equal intervals of length $\ell_j=(T+1)2^{-j}$. Write $D_j$ for averaging on the level $j$ cells minus averaging on the previous level, $j\ge1$. For each term the $L^4$ norm satisfies
$$
 \|D_j f(\cdot/u)\|_4
 \ll_p \min\left(\frac{u}{\ell_j},(\ell_j/u)^{1/4}\right). \tag{3}
$$
For coarse cells integrate the mean-zero periodic function over full periods plus end pieces. For fine cells the fraction of the interval occupied by parent cells meeting a jump is $O(\ell_j/u)$, since there are $O((T+1)/u)$ jumps. On the other cells the oscillation is $O(\ell_j/u)$ by the slope. These give (3).

Let $F$ denote the displayed finite sum. At each fixed level the right sides of (3) sum to $O_p(1)$ over $u$ by geometric separation. For each $u$ they sum to $O_p(1)$ over levels. Therefore
$$
 \sum_{j\ge1}\|D_j F\|_4^2\ll_p M_T.
$$
The initial average is $O_p(1)$ by summing $O_p(u/(T+1))$. If $X$ is the previous level average and $D$ the next difference, $\mathbb E[X^3D]=0$. Expanding the fourth power and applying Hölder gives $\|X+D\|_4^2\le\|X\|_4^2+4\|D\|_4^2$. Iterating proves the continuous fourth moment bound. The cell averages converge away from the finitely many jumps for fixed $T$.

Monotonicity transfers this estimate to whole numbers. If $E(n)>2a$, its absolute value stays at least $|E(n)|/2$ on $[n,n+1]$. If $E(n)<-2a$, use $[n-1,n]$. These intervals overlap at most twice almost everywhere. Finally $|(a-1)n|\le4$. This proves (2).

By (1), (2) and Cauchy–Schwarz there exist fixed $b,\delta>0$ such that **every** pair needing distinction satisfies
$$
 \#\{1\le n\le T: |N_1(n)-N_2(n)|\ge b\sqrt{M_T}\}\ge \delta T. \tag{4}
$$
Indeed a sufficiently small $b$ makes the contribution below threshold less than half the mean square in (1). Bound the remainder by the square root of the fourth moment times the square root of the fraction above threshold.

## 4. Decoder

Choose the dictionary entry with the fewest sampled residuals of magnitude at least $b\sqrt{M_T}/3$. A sufficiently small $c$ in the theorem ensures by the mean square bound that the fraction of all locations where the true noise exceeds or equals this threshold is at most $\delta/16$. By independent sampling and the elementary binomial tail bound, with probability $1-O(\exp(-c' s))$ fewer than $\delta s/4$ samples are this bad. At the same time every pair in (4) has at least $\delta s/2$ sampled disagreements of the indicated size, except with probability $O(T^{2C_0}\exp(-c''s))$ by a union bound. On this event any entry wrong on the requested primes has strictly more large residuals than the truth. This proves the upper bound with a sufficiently large constant in the sample size.

For smaller-order noise one may avoid the threshold entirely. Choose a least-squares fit over the dictionary. The same separation gives a lower bound proportional to $\sqrt{M_T}$ for the sampled root mean square distance between any two entries needing distinction. The sampled root mean square noise is $o_{\mathbb P}(\sqrt{M_T})$ by Markov's inequality. The triangle inequality now suffices.

## 5. Why the sample count cannot be made uniformly smaller

Use the uniform independent label distribution conditioned on survival in [§6 of the branching proof](many-arithmetics-with-one-count.md#6-keeping-many-choices-forever). Its survival probability before conditioning exceeds $1/2$. Take
$$
 T_j=\left\lceil(4Y_j)^{1/\nu}\right\rceil .
$$
The requested answer determines the entire prefix through step $j$. By (9) in that proof the probability of any particular such prefix is at most $2/C_{j+1}\ll T_j^{-\epsilon}$ for some fixed $\epsilon>0$. This also bounds the probability of any one requested answer.

When the readings are exact, the uniform error bound $|N(n)-n|\ll M_T$ gives $O(M_T+1)$ possible integer values per fixed index. Even with adaptive index choices, fixing the internal random coins yields a decision tree with at most $(C_1(M_T+1))^s$ transcripts. Multiplying this number by the maximum probability of an answer proves the stated noiseless lower bound.

For the stronger claim let $s(T)=o(\log T)$. Choose a nondecreasing function $b_0(n)\to\infty$, at least one, so slowly that
$$
 s(T_j)(1+\log b_0(T_j))=o(\log T_j).
$$
For example take the exponential of the square root of the tail infimum of $\log T_j/(1+s(T_j))$ over $T_j\ge n$. At each integer define the reported value to be
$$
 n+h(n)\,k_n,\qquad
 h(n)=\frac{(\log(n+2))^{\beta/2}}{b_0(n)},\qquad
 k_n=\operatorname{round}\!\left(\frac{N(n)-n}{h(n)}\right).
$$
These errors meet the pointwise smaller-order condition and thus the root mean square condition. The reports come from a fixed function of the path before any samples are selected.

For uniform $n\le T$, $\mathbb E_n |k_n|^2\ll 1+b_0(T)^2$ uniformly over paths. For $n\ge\sqrt T$ this follows from (2) and Cauchy–Schwarz. The first $\sqrt T$ values are harmless even with the pointwise $O(M_T)$ error bound. An integer $k$ has a prefix-free binary encoding of length $O(1+\log(1+|k|))$, by giving a sign, unary length and binary magnitude. Thus the expected total encoded length of the $s$ answers, with indices given, is $O(s(1+\log b_0(T)))$ by Jensen's inequality.

At $T=T_j$ this expectation is $o(\log T_j)$. The probability of exceeding $(\epsilon/2)\log_2 T_j$ bits tends to zero. Fix the random indices and internal randomness, independent of the path. Each shorter transcript allows one proposed answer, and there are $O(T_j^{\epsilon/2})$ possible short transcripts. Their success probability is $O(T_j^{-\epsilon/2})$ by the prefix probability bound. Averaging gives the claimed failure. Passing to a subsequence with summable average success probabilities also gives failure along that subsequence for almost every fixed surviving path.

Here it matters that the sampled indices were uniform and independent of the path. In particular the noisy lower bound is not a ruling about active search at carefully selected locations.
