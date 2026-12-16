# The resolution of an integer counter

**17 December 2026 · Research draft for review.** This note proposes a sharp exponent for how far one can identify hidden changes in a specified class of Beurling prime systems. The proof uses the [branching construction](many-arithmetics-with-one-count.md), the [one-record Fourier estimate](one-noisy-record.md) and, at one endpoint, the [logarithmic sampling result](how-few-readings-can-work.md). It has not been independently reviewed or formalized. No claim of priority is made.

## 1. What can a record of length $T$ reveal?

A replacement moves a prime $r$ down to its square root. A reading at an integer tells us how many products have arrived by then. Detecting that some new product appeared is easier than learning the precise label $r$ responsible for it. Many different square roots can lie between two consecutive integers.

For the family below, the proposed limits are as follows. Entries are exponents, with an arbitrarily small loss on the achievable side. For instance $4/3$ means we can identify the changed labels through $T^{4/3-\epsilon}$ for each fixed $\epsilon>0$ when $T$ is sufficiently large.

| Observations at integer locations up to $T$ | Resolution exponent for the original prime labels |
|---|---:|
| A sufficiently large constant times $\log T$ uniform random samples, exact or bounded RMS error | $2/3$ |
| $\lceil\sqrt T\rceil$ uniform random samples, exact | $1$ |
| All $T$ readings, with at most a constant times $\sqrt T$ arbitrary incorrect integer readings | $1$ |
| All $T$ readings, exact | $4/3$ |

For the third row only the number of incorrect integer readings matters in the upper bound. The lower example can have even a bounded multiple of $\sqrt T$ as its sum of squared errors. For the first row with exact logarithmically many samples the obstruction is the chance of missing the few distinguishing positions. When bounded RMS noise is allowed, even looking everywhere cannot improve that exponent in general.

The limits concern whole-number sampling or random observation as specified. An experiment allowed to query a carefully chosen real argument, or to choose integer locations after being given a short list of contenders, can have a different limit. The [86-case experiment](how-many-times-to-look.md) gives one example of designed sampling.

## 2. Precise model and claim

Fix the starting deletion $p$ sufficiently large in [§6 of the branching proof](many-arithmetics-with-one-count.md#6-keeping-many-choices-forever). Use its notation
$$
 \lambda=(5+\sqrt{17})/4,\quad a=(3-\lambda)/2,\quad
 H(Y)=Y^a(\log Y/32)^2,\quad Y_{j+1}=Y_j^3/H(Y_j)^2.
$$
At step $j\ge2$ we abbreviate $Y=Y_j$, $Q=\sqrt Y$, $H=H(Y)$ and $L=\log Y$. The prime $r_j$ is replaced by $q_j=\sqrt{r_j}$. At any one prefix the candidates lie in an interval of length $O(H)$ in $[Y,3Y]$. There are $d(Y)\asymp H/L$ possible next labels before losses. The construction gives a positive probability of surviving all stages under independent uniform choices of labels. All paths are distinct after they branch. Their counts have slope one, and
$$
 N(n)-n=O_p((1+\log n)^\beta),\qquad
 \beta=\log 2/\log\lambda .
$$
In §3 we restrict to a positive-probability closed subfamily by discarding a summably small fraction of labels. Use the resulting distribution conditioned on survival. The family, $p$ and the scales are prior information. The observer is not given the actual path.

**Theorem.** Let $0<\rho\le1$ and $\sigma\ge0$. Take $s=\lceil T^\rho\rceil$ independent uniform indices from $1,\ldots,T$, and at those indices read the record $N(n)+z_n$. The errors are fixed before sampling, with
$$
 \frac1T\sum_{n\le T}|z_n|^2=O(T^{-\sigma}).
$$
Use $\sigma=+\infty$ for exact data. At $\rho=1$ we can alternatively observe the whole record once. Define
$$
 \delta=\min(\rho,\sigma),\qquad
 \boxed{\nu_*=\frac{2(1+\delta)}3}. \tag{1}
$$

* For each fixed $0<\nu<\nu_*$ a reader can identify **all** replacements of primes at most $T^\nu$ with probability tending to one. The bound is uniform over the subfamily and any fixed constant in the error budget. No computational efficiency is asserted.
* For each $\nu>\nu_*$ no reader can do this uniformly. If $\delta=\rho$, exact data already suffice for the obstruction. If $\delta=\sigma<\rho$, even the full record can be made insufficient by errors with mean square $o(T^{-\sigma})$. The obstruction can use one fixed stream of integer errors per path across all horizons. For each reader, along a specified subsequence the success probabilities tend to zero for almost every surviving path.
* For $s=\lceil C\log T\rceil$ with sufficiently large $C$, the same exponent rule holds with $\rho=0$. Here bounded root mean square is allowed.

The boundary $\nu=\nu_*$ and optimal logarithmic factors are not claimed. The exponent is a resolution limit for these particular systems, with readings made at common integer cutoffs. It is not a statement about recovering unknown ordinary primes from a finite list of zeta zeros.

### Where the power comes from

Two neighboring possible prime labels of size $Y$ produce square roots about $1/\sqrt Y$ apart. Their reciprocals differ at scale $Y^{-3/2}$. By time $T$, the fractional shift is therefore of order $T/Y^{3/2}$. The challenge is to prove that this small shift changes a comparable fraction of integer readings even in the presence of earlier and later choices. On the other side one must find genuinely different, infinitely extendible alternatives which stay close. Both arguments are needed for (1).

## 3. A uniform supply of candidates with well-spread multiples

Impose the following condition on each $q=q_j$ for all $j$ beyond a fixed sufficiently large level. With $M_0=\lfloor\sqrt Q\,L^2\rfloor$, require a reduced fraction $b/c$ with
$$
 \sqrt Q/L^2\le c\le M_0,\qquad
 |p q-b/c|\le 1/(c M_0). \tag{2}
$$
Dirichlet approximation by pigeonholing fractional parts always supplies a reduced fraction with the indicated upper bound on $c$ and error. To bound failures it suffices to count labels admitting one with a smaller denominator.

At a single parent the possible $p q$ lie in a real interval of length $O_p(H/Q)$. At denominator $c$ there are $O_p(1+cH/Q)$ numerators to consider, allowing for the indicated tolerance. Each interval of approximation accounts for $O_p(1+Q/(cM_0))$ integer labels $r$ by the derivative of $p\sqrt r$. This costs at most
$$
 \sum_{c<\sqrt Q/L^2} O_p\big((1+cH/Q)(1+Q/(cM_0))\big)
 \ll_p H/L^4+\sqrt Q/L.
$$
Dividing by $d(Y)$ gives $O_p(L^{-3}+Y^{1/4-a})$, summable since $a>1/4$ and $\log Y$ grows geometrically. Remove those label cylinders at all sufficiently late stages of the original tree. Their **unconditioned** total probability can be made arbitrarily small, so survival still has positive probability. This argument does not assume that all children of a live vertex extend to infinity.

We will use the following implication. If $M\gg Q^{1/2+\epsilon}$ and $I$ is an interval on the circle of length $l\gg Q^{-1/2+\epsilon}$, then
$$
 \#\{m\in[M,2M]:m\equiv1\bmod p,\ \{mq\}\in I\}\gg_p Ml . \tag{3}
$$
Indeed write $m=pt+1$. In each block of $c$ consecutive $t$ the points are a rotated uniform grid of mesh $1/c$, to within $1/M_0$ by (2). The rotation may differ between blocks. There are $\gg_p M/c$ whole blocks and $cl\to\infty$, $M_0l\to\infty$. Each gives $\gg cl$ points as claimed.

## 4. Lower bound on visible disagreements

Let two paths first differ at some large $j$. Use $q<q'$ for their choices of square root there. Then
$$
 Q\le q<q'\le 2Q,\qquad
 1/(4Q)\le q'-q\ll H/Q. \tag{4}
$$
Let $N_0$ be the system with the common earlier changes only. Its products include every positive integer coprime to $p$, as every root can be squared. All its products have the form $mu$, $p\nmid m$, with $u$ a subset product of earlier roots. We have
$$
 \sum_{u>1}1/u\le \frac{1}{p-1},\qquad N_0(t)\le 2t \tag{5}
$$
by the product formula for the final slope. Write $N,N'$ for the two full counts.

**Lemma.** For any fixed $\epsilon>0$, if $Q^{3/2+\epsilon}\le X\le c_*Q^3$ for a sufficiently small fixed $c_*>0$, then
$$
 \#\{n\le X:N(n)\ne N'(n)\}\gg_p X^2/Q^3. \tag{6}
$$

**First range, $X\le 2000 Q^2$.** The next generation starts beyond $X$ since $q_{j+1}\asymp Q^\lambda/L^2$ and $\lambda>2$. Subtracting the common count leaves $N_0(n/q)$ and $N_0(n/q')$ respectively. Their difference is nonnegative term by term. Put $M=\lfloor X/(8Q)\rfloor$ and $l=\min(1/4,M/(10Q))$. By (3), with $\epsilon$ decreased if needed, $\gg_p Ml$ integers $m$ between $M$ and $2M$, coprime to $p$, have $\{mq\}\in(1-l,1)$. Each gives
$$
 m q<\lceil m q\rceil<m q'
$$
by (4), so a distinguishing cutoff. The cutoffs are distinct. Since $M/Q$ is bounded in this range, $Ml\gg X^2/Q^3$.

**Second range, $X>2000Q^2$.** Put $M=\lfloor X/(8Q)\rfloor$ as before and $h=\lfloor X/(1000Q^2)\rfloor$. Use disjoint windows of radius $3h$ about $m q$ for $M\le m\le2M$, $p\nmid m$. These lie inside $[1,X]$ for large $Q$. In the difference of the two counts the common $N_0$ cancels. In the first residual each window contains an upward jump at the center. We show that a fixed positive fraction of the windows contain **no** jump of the rival residual.

For a rival jump at an integer multiple of $q'$ it is necessary that
$$
 \|m\theta\|\le\tau,\qquad \theta=(q'-q)/q',\qquad \tau=3h/q',
$$
where the bars denote distance to the nearest integer. Here $(8Q^2)^{-1}\le\theta\ll H/Q^2=o(1)$ and $\tau<M\theta$ for large $Q$. If $2M\theta\le1/2$ there are no hits. Otherwise, counting the integers near $[M\theta,2M\theta]$ and then the $m$ associated to each gives
$$
 O((1+M\theta)(1+\tau/\theta))=O(M(\theta+\tau)).
$$
By taking $c_*$ small, this is less than $M/8$ for large $Q$.

Jumps from $q'$ times earlier products using $u>1$ cost at most $X/(Q(p-1))\le 9M/(p-1)$ by (5). Those using any later root cost $O(X/q'_{j+1})=o(M)$ by summing the reciprocals of all subset products involving such roots. This uses the rapid growth and the bounded total reciprocal product. Each jump eliminates at most one window. Since $p$ is large, a fixed positive fraction remain.

On a remaining window the difference is nondecreasing, with an upward jump of at least one at the center. On at least one side it is nonzero throughout, giving $\gg h$ distinguishing integers per window. Thus (6) follows from $Mh\gg X^2/Q^3$. This step handles possible cancellation by **future** replacements.

## 5. Upper bound on observations required

If $\delta=0$, including the logarithmic sample case, use the [logarithmic sampling theorem](how-few-readings-can-work.md). Its full-record version follows from the same separation argument. Now let $\delta>0$ and $\nu<\nu_*$. Consider all different records through $T$ from this family. There are at most $T^{O_p(1)}$ possibilities as in §2 of the sampling proof, since only choices from bands with $Y_j\le T^2$ and the first band can matter. We need to distinguish different requested answers. For large $T$ a first difference relevant to the answer has a smaller changed label $r\le T^\nu$, and $r$ is absent from the other replacement list by the disjoint bands.

If $r\le T^{2/3}/(\log T)^6$, use the coefficient at $1/\sqrt r$ in [Theorem 1 of the frequency estimate](one-noisy-record.md#2-model-and-theorem). Its difference has magnitude bounded below uniformly, by the scale separation for this family, and the slopes coincide. Thus the mean absolute count difference is bounded below. The maximum is $O((\log T)^\beta)$, giving a proportion $\gg(\log T)^{-\beta}$ of disagreements.

Otherwise the differing stage $j$ tends to infinity. We have $Q^2\le r\le T^\nu$ and $T\ll Q^3(\log T)^9$. Apply (6) with $X=\min(T,c_*Q^3)$. The lower requirement on $X$ holds for some $\epsilon>0$, since $\nu<4/3$. The fraction of disagreements is at least
$$
 \gg \frac{X^2}{TQ^3}
 \gg \frac{T^{1-3\nu/2}}{(\log T)^{18}} .
$$
In both cases the fraction is at least $T^{-\delta+\eta}$ for some fixed $0<\eta<\delta$ and all large $T$, by the strict inequality in (1).

One can use a finite dictionary without deciding whether an infinite continuation exists. In the larger dictionary of the sampling proof impose the parent interval constraints on each successive choice and (2) from the chosen starting level. The proof of (6) still applies. In (5) replace $1/(p-1)$ by $2/(p-1)$ using the finite slope check, and later terms beyond the dictionary contribute zero. In the Fourier comparison a difference of slopes $O(1/T)$ changes the coefficient by $O(\sqrt r/T)$ and the uniform maximum bound is unchanged. It is also harmless to enlarge the parent intervals and approximation errors by fixed factors to allow rational enclosures, keeping the lengths $O(H)$ and the grid errors $O(1/M_0)$. The needed prefix and slope tests thus involve finite computations. Alternatively, for the information bound the set of actual prefixes suffices.

Round the reports to the nearest integer. The fraction of the full record corrupted by rounding is at most $4B_T^2=O(T^{-\sigma})$ since every true reading is integral. With uniform random sampling, a binomial lower-tail bound followed by a union bound gives at least $s T^{-\delta+\eta}/2$ sampled disagreements for every pair with different answers, with probability tending to one. Indeed $s T^{-\delta+\eta}\ge T^\eta$. By Markov's inequality the number of sampled corruptions is less than $s T^{-\delta+\eta}/4$ with probability tending to one. These inequalities hold deterministically for the full record in place of sampling. A minimum Hamming distance fit to the rounded observations therefore gives the right requested answer. Only the fraction of wrong positions was needed for this direction.

## 6. Many possible next choices can look the same

Fix $\nu>\nu_*$ and choose $\nu_0$ strictly between $\nu_*$ and $\nu$, close enough to $\nu_*$ that
$$
 \theta=1/\nu_0>1-a.
$$
This is possible even for $\delta=1$ because $1-a<3/4$. Use $T=T_j=\lceil Y_j^\theta\rceil$. The answer through $T^\nu$ determines the choices through step $j$ for all large $j$, since $3Y_j<T^\nu$. We have
$$
 (1+\delta)\theta<3/2,\qquad
 \delta\theta<1/2+a,\qquad
 \delta\theta<\lambda/2. \tag{7}
$$
For the middle inequality, $\delta\theta\le 3\delta/(2(1+\delta))\le 3/4<1/2+a$.

At each prefix of length $j-1$ partition the possible next prime labels by bins of width $L^2$ in the variable $r$. Choose one fixed surviving continuation in each nonempty bin, and write $\widetilde N_j$ for its count. For different paths in the same bin at the same parent, this **reference record is identical**. The fraction of labels per parent that could be individually identified by one answer per bin is at most
$$
 O((1+H/L^2)/d(Y))=O(1/L). \tag{8}
$$
In using this ratio always count probabilities in the original product of independent label choices and then divide by the positive total survival probability. There is no lower bound assumed on the number of surviving children of a particular parent.

We will show for some fixed $\epsilon_1>0$ that, **uniformly for all $1\le X\le T_j$**,
$$
 \mathbb E_{\rm path}\frac1X
 \sum_{n\le X}|N(n)-\widetilde N_j(n)|^2
 \ll T_j^{-\delta-\epsilon_1}. \tag{9}
$$
The expectation is over the conditional surviving distribution. The summands are nonnegative integer squares. Thus (9) bounds the mean fraction of distinct integer readings too.

Only the next two layers can contribute, and no product can use both. Indeed $T_j=Y^{\theta+o(1)}$ with $\theta<3/2$, while $q_jq_{j+1}=Y^{(1+\lambda)/2+o(1)}$ and $q_{j+2}=Y^{\lambda^2/2+o(1)}$. Consequently the possible extra terms in the count after removing $N_0$ are just $N_0(n/q_j)$ and $N_0(n/q_{j+1})$.

**Step $j$.** At a single parent, $N_0(n/q)$ is nonincreasing in $q$. The sum of its variations over disjoint bins is at most its variation across the whole parent interval. Summing the latter over $n\le X$ gives
$$
 O\left(\frac XQ+\frac{X^2 H}{Q^3}\right).
$$
Indeed each earlier product $y\le X/Q$ moves its arrival position by at most $O(yH/Q)$ as $q$ crosses that interval. It can cross at most $1+O(yH/Q)$ whole numbers. There are $O(X/Q)$ such products by (5). A bin contains $O(L^2)$ integer labels, and each unconditioned child has relative mass $1/d(Y)$. Thus the expected mean absolute difference from this step is
$$
 \ll_p L^3\left(\frac1{QH}+\frac X{Q^3}\right). \tag{10}
$$
This averaging over siblings is useful. Rounding every product separately for a single pair of nearby candidate labels would lose too much at short horizons.

**Step $j+1$.** Write $Q_+=\sqrt{Y_{j+1}}\asymp Q^\lambda/L^2$. Two continuations in a bin have $|1/q_j-1/\widetilde q_j|\ll L^2/Q^3$. They also satisfy
$$
 |1/q_{j+1}-1/\widetilde q_{j+1}|\ll L^2/Q^3. \tag{11}
$$
To see this subtract their equations for the common remaining log product at the parent. The difference in $\log(1+1/q_j)$ is $O(L^2/Q^3)$ and the tails starting at $j+2$ are $O(Y^{-\lambda^2/2+o(1)})=o(Q^{-3})$. On the bounded range in use the inverse of $w\mapsto\log(1+w)$ is Lipschitz. This proves (11). Now there are $O(X/Q_+)$ earlier products to consider. Each moves by $O(X Q_+ L^2/Q^3)$ or less at this step, since the two new roots are comparable to $Q_+$. Counting possible crossed integers again, the mean absolute difference is
$$
 \ll 1/Q_+ + X L^2/Q^3. \tag{12}
$$

By (7), (10) and (12) are $O(T^{-\delta-\epsilon_2})$ for some $\epsilon_2>0$. The difference of the full counts is uniformly $O_p((\log T)^\beta)$ up to this horizon, since both paths survive. Multiplying the absolute bound by this maximum, decreasing $\epsilon_2$ if necessary, proves (9).

## 7. Obstructions across a single stream

First suppose $\delta=\rho$. For the logarithmic sample option use $\delta=\rho=0$ as well. With the same random indices, the clean observations and the reference observations are identical except on an event of probability $O(s T^{-\delta-\epsilon_1})=o(1)$ averaged over paths. At $\rho=1$ the union bound covers the entire record without sampling. When given reference observations, even a reader told the parent and bin can propose only one label per bin after fixing independent randomness. Thus its average chance of success is bounded by (8), up to the fixed conditioning factor. This proves the sample obstruction with no noise.

Now suppose $\delta=\sigma<\rho$, so $\sigma<1$. Use every second sufficiently large level $j$, with block endpoints $T_j$. On $T_{j-2}<n\le T_j$ report $\widetilde N_j(n)$, and before the first such block use the true counts. This defines one integer stream per path. All reports through $T_j$ agree for paths in a given bin at a given parent. Earlier completed blocks depend only on earlier prefixes, and the initial clean section is independent of all later choices. Here one may start at a large even level and take the first clean endpoint to be $T_{j-2}<Q$ there, since $\theta/\lambda^2<1/2$. Thus even when the reader sees all reports, the same bound (8) applies.

These blockwise errors satisfy the desired smaller-order condition for almost every path. By (9), Markov's inequality at dyadic values of $X\le T_j$ and at $T_j$ itself, and summability over the rapidly increasing horizons, almost surely for all sufficiently large selected $j$ we have
$$
 \sum_{n\le X}|N(n)-\widetilde N_j(n)|^2
 \ll X T_j^{-\sigma-\epsilon_1/2}\quad(1\le X\le T_j).
$$
The constant factor for intermediate $X$ follows by monotonicity. Restrict this to the current block to get $o(X^{1-\sigma})$. The contributions of completed blocks are also $o(X^{1-\sigma})$ because $1-\sigma>0$, their endpoints grow at least geometrically, and each contributes little-oh of its endpoint raised to $1-\sigma$. This proves the single-stream noise bound. The exceptional null set can be assigned zero noise.

Finally the average upper bounds on success are summable over the chosen levels, since $1/\log Y_j$ is summable. For each reader its success probabilities, conditional on the true path and averaged over the reader's random choices and any sample selection, therefore tend to zero along those levels for almost every path. This completes the proof.

## 8. Interpretation

There are two ways for evidence to go missing. Uniform samples can miss all the rare separating cutoffs. Alternatively, a small fraction of corrupted positions can erase them. The same power of the horizon describes both mechanisms in this family. Infinite exact zeta-zero information does not help separate the paths because all paths have identical zeros in the open right half-plane. The distinguishing information is in the timing of the jumps of the count.
