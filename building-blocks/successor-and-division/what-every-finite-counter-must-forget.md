# What every finite counter must forget

**17 December 2026 · Proposed theorem and proof for review.** This note returns to [the original idea](../../ORIGINAL_IDEA.md) of time advancing by one at each step. It asks how accurately a fixed amount of memory can preserve differences in time. We do not claim novelty or independent verification.

## The question without primes

Build a machine that sees one kind of event. Each event changes its state by a fixed rule. You may give the machine any rule you like and at most $N$ different states. You may even draw the rule at random before the run. Two machines use the same setting. They see two runs of events. Can you tell from the final states if their counts differ?

No division, primes or arithmetic circuits have been prescribed. Yet after at most $N-1$ steps every setting is on a cycle. Repeating that many steps again, where the repeat length is the length of the cycle, gives the same state. The question of **how often two times look alike** has become a question of **which integers divide their difference**.

Here is the stronger connection. Suppose we know the best worst-case miss probability for each memory size. At an appropriate scale, that single number determines the total information released by prime powers through $N$, up to an error bounded independently of $N$. That is accurate enough to keep the fluctuations in the Riemann hypothesis.

The hypothesis is used below in interpreting those fluctuations. The bounded-error comparison itself uses the prime number theorem and elementary probability. The [finite design example](which-remainder-to-check.md) uses neither asymptotic result.

**Further results.** [The limiting staircase](prime-steps-in-the-best-counter.md) identifies the bounded correction and two different limits at prime powers. [A finite optimization](a-finite-problem-for-the-counter-correction.md) treats the remaining range.

## 1. Exact model and the optimal error

The state update and initial state are deterministic for each fixed shared seed, independent of the event counts. The seed is read-only. There is no external clock, position input or fresh randomness at each step. Equal counts must always be reported equal. Distinct counts range over all nonnegative integers with difference in magnitude from 1 through $\lfloor e^Z\rfloor$. Let $V(N,Z)$ be the smallest possible worst probability of reporting equality on such a pair. The counts are fixed independently of the setting.

Then
$$
 V(N,Z)=\min_w \max_{1\le m\le e^Z}
                \sum_{\substack{d\le N\\d\mid m}}w_d,\qquad
 w_d\ge0,\quad\sum_{d\le N}w_d=1. \tag{1}
$$
All periods and differences are positive integers. To see the lower bound, take the distribution of the eventual cycle lengths. For each $m$, the counts $N-1$ and $N-1+m$ collide whenever the period divides $m$. A procedure that always accepts equal counts cannot tell them apart then. The same argument covers different encodings on the two sides by holding the other side fixed. For the upper bound, draw $d$ according to $w$ and use the $d$-state rollover counter. It collides exactly at multiples of $d$. This also gives an exact finite-dimensional optimization, with the minimum attained.

The cycle observation and its application to the least common multiple are classical. See [Demaine, Eisenstat, Shallit and Wilson, *Remarks on Separating Words*, §1](https://arxiv.org/pdf/1103.4513#page=2). The extra issue here is the optimal **probability** against all differences in a prescribed size range.

## 2. The bounded-error result

Write
$$
 H=\psi(N)=\log\operatorname{lcm}(1,\ldots,N).
$$
Fix $0<\delta<1/2$. Uniformly for $\delta H\le Z\le(1-\delta)H$, we propose
$$
 \boxed{0\le Z-H V(N,Z)\le C_\delta.} \tag{2}
$$
The constant is independent of the amount of memory. In particular, at $Z=\alpha N$ for any fixed $0<\alpha<1$,
$$
 \boxed{\psi(N)=\frac{\alpha N}{V(N,\alpha N)}+O_\alpha(1).} \tag{3}
$$
This is a statement about an optimized probability. Estimating it accurately by actually running machines could require many trials. The state count excludes the fixed program and seed.

**The easy direction.** Let $q_p$ be the highest power of prime $p$ through $N$. Give $q_p$ probability $\log q_p/H$. The product of all selected powers dividing a difference $m$ is itself a divisor of $m$. More explicitly, the sum of the probabilities over the powers dividing $m$ is at most $\log m/H$. Thus $V\le Z/H$.

**Strategy for the other direction.** We will construct a random positive integer $M\le e^Z$ for which every integer $d\le N$ satisfies
$$
 \Pr(d\mid M)\ \ge\ (Z-C_\delta)/H. \tag{4}
$$
For any choice of $w$ the weighted average of these probabilities is at least this large. Hence some fixed allowable difference $m$ costs the counter at least this much. Randomizing the difference is only a proof device.

The construction must meet a budget **on every outcome**. Simple rounding of a last prime can lose $\log N$, which would grow with the memory size. The next lemma keeps the loss bounded.

## 3. Choosing primes without wasting a whole prime's price

Let $n$ items have weights $w_i$ in an interval of length $R$, with mean $\bar w$ and
$$
 S=\sum_{i=1}^n(w_i-\bar w)^2.
$$
Suppose $S\ge c n$ with fixed $c>0$, $R$ bounded, $\bar w>0$, and $\bar w/n\to0$. Let $p$ be bounded away from 0 and 1. For all sufficiently large $n$ there is a random subset with each item included with probability exactly $p$ and with total weight on every outcome within $R$ of $p\sum w_i$.

**Proof.** Write $pn=k+f$ with $k$ an integer and $0\le f<1$. Prepare two lists of fractional inclusions
$$
 \begin{split}
 a_i&=p-f/n+ f\bar w(w_i-\bar w)/S,\\
 b_i&=p+(1-f)/n-(1-f)\bar w(w_i-\bar w)/S.
 \end{split} \tag{5}
$$
Both lie in $[0,1]$ for large $n$ by the assumptions. The first sums to $k$, the second to $k+1$. Each has weighted sum $p\sum w_i$ because $\sum w_i(w_i-\bar w)=S$. Their mixture with probabilities $1-f,f$ has each marginal $p$.

For either list, if more than two entries are fractional, choose a nonzero direction supported there preserving the sum and weighted sum. This is possible by two linear equations. Move to one of the two endpoints allowed by the unit cube, choosing probabilities to preserve the conditional expectation of the whole vector. At least one more entry becomes integral. Repeat until at most two fractional entries remain. Since the sum is integral, either none remain or two sum to 1. Round this last pair to $(1,0)$ or $(0,1)$ according to its entries. The change of weight is bounded by their weight difference, at most $R$. Mixing the lists proves the lemma, including $f=0$ by using only the first list.

## 4. A distribution of discrepancies that tests every counter

Choose a fixed integer $T>4/\delta$ and take large $N$. Set
$$
 L_0=\operatorname{lcm}(1,\ldots,T),\qquad
 L_1=\prod_{p\le N/T}q_p,\qquad
 b=\log L_0,\qquad c=\log(L_1/L_0).
$$
Here $L_0\mid L_1$. The primes $p>N/T$ have no squares through $N$. Their combined weight is
$$
 W=\sum_{N/T<p\le N}\log p=H-b-c.
$$
The prime number theorem gives $H\sim N$, $b=O_\delta(1)$ and $c/H\to1/T$. Crucially, every period $d\le N$ either divides $L_1$ or has the form $p a$ with $p>N/T$ and $a\le T$. In the second case $a\mid L_0$.

Put $R=\log T$ and
$$
 v=\frac{Z-b-R}{H-b}.
$$
Start $M$ at $L_0$. With probability $v$ multiply by $L_1/L_0$, otherwise leave it. Denote the binary choice by $J$. It remains to decide which large primes to include. Conditionally on $J$, request marginal
$$
 p_J=\frac{Z-b-R-Jc}{W}
$$
for every large prime. Both probabilities stay away from 0 and 1 since $c/H\to1/T<\delta/4$. The weights $\log p$ lie in an interval of length $R$. Their variance is bounded below by a positive constant, since by the prime number theorem two separated fixed subintervals of $(N/T,N]$ in the variable $p/N$ each contain a positive fraction of the primes in the group. The mean is $O(\log N)$ and the number of primes is $\asymp N/\log N$. Apply §3.

The resulting log size is at most $b+Jc+p_JW+R=Z$. The unconditional marginal of each large prime equals
$$
 \mathbb E p_J=(Z-b-R-vc)/W=v.
$$
Every divisor of $L_1$ is covered whenever $J=1$, and every period $pa$ from the second case is covered whenever $p$ is chosen. This proves (4) since
$$
 Z-Hv=R+(1-v)b\le R+b.
$$
This finishes (2) for large $N$. A larger constant absorbs the bounded range. Equation (3) follows since $V(N,\alpha N)\to\alpha$.

## 5. What RH says about a counter

The result [checked by Sutherland](https://math.mit.edu/~drew/shortgrh/) gives the classical RH scale $\psi(N)=N+O(\sqrt N\log^2 N)$. Consequently, for fixed $0<\alpha<1$,
$$
 V(N,\alpha N)=\alpha+O_\alpha(\log^2 N/\sqrt N).
$$
Conversely this estimate for even **one** fixed $\alpha$ implies the same bound for $\psi(N)$ by (3), hence the classical RH criterion. Passing between integer and real arguments changes the main term by at most 1. This equivalence translates a known theorem into the language of counting with finite memory. It furnishes no independent proof of RH.

There is more information than an error bar. Put $V_N=V(N,\alpha N)$. Expanding (2) using the RH bound gives
$$
 \sqrt N\,(V_N-\alpha)
   =-\alpha\,\frac{\psi(N)-N}{\sqrt N}
        +O_\alpha(\log^4 N/\sqrt N). \tag{6}
$$
Thus the optimal error inherits the **unsmoothed** fluctuations, down to a vanishing additive error in this normalization. In particular both signs occur with excursions of order at least $\log\log\log N$ along subsequences after scaling by $\sqrt N$, by [Littlewood's oscillation theorem](https://matwbn.icm.edu.pl/ksiazki/aa/aa40/aa4034.pdf#page=1). This differs from the bounded smooth wave in [the uniform design](the-waves-in-a-damaged-remainder-clock.md), which addresses a different sampling rule and a different size regime.

**Why this matters for the original question.** One starts with an arbitrary rule for taking a single step and a finite number of states. Repetition forces a cycle. A cycle hides exactly the time differences divisible by its period. An optimal mix of cycles remembers, to bounded error on the log scale, the cumulative contribution of prime powers. No physical claim about the universe is implied by these steps. They supply a reason that identical arithmetic can appear in unrelated instruments whenever they share these constraints.

## 6. Faults in a large collection of machines

Take many separate counters, each with at most $N$ states, each ticking once per event. Their settings may repeat. Suppose two possible counts can be confused if at least a fraction $a$ of the counters agree. For example erasing a fraction $h$ and allowing a fraction $t$ of arbitrary readings leads to $a=1-h-2t$ with the appropriate integer rounding. Let $D_*(N,a)$ be the supremum over finite collections of the **least positive difference** for which a pair of nonnegative counts agree on at least this fraction of states. Both counts may start beyond the initial transient. For any fixed $0<a<1$,
$$
 \log D_*(N,a)=a\psi(N)+O_a(1). \tag{7}
$$
For the lower bound choose the distribution from §2. Up to log difference $aH-1$ the fraction agreeing is at most $a-1/H$. Approximate the weights by rational proportions with total absolute error below $1/(2H)$ and use enough copies of each period to realize them. For the upper bound choose $Z=aH+C_\delta+1$ in (2), with $\delta<\min(a,1-a)/2$. The error forced on any distribution of cycle lengths exceeds $a$. At offset $N-1$ this gives an ambiguous pair for the collection. This proves (7).

For comparison the bank using every period exactly once, with $k/N\to a$, has log repeat $N^{1/u+o(1)}$ where $\rho(u)=a$ and $u>1$. Thus at a fixed damage fraction choosing the mix of settings can change even the **exponent** in the log repeat. Formula (7) lets the number of machines grow as needed. It is not a comparison at equal total hardware cost.
