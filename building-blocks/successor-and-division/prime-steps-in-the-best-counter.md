# Prime steps in the best counter

**17 December 2026 · Research draft for review.** The previous [finite-memory theorem](what-every-finite-counter-must-forget.md) leaves an unknown bounded error. This note identifies its limit in one range and explains why it can have two different limiting values at the same setting. No priority or independent verification is claimed.

## 1. Start with a machine

Two machines count identical pulses using the same randomly chosen rule. Each has at most $N$ states. Each pulse changes the state according to that fixed rule. The counts must be chosen independently of the setting. If the counts agree we require that the machines always report equality. Let $V(N,Z)$ denote the smallest possible worst probability of missing a nonzero difference of at most $e^Z$. There is no upper bound on the common starting count.

Let $\psi(N)$ be the log of the least common multiple through $N$. Define
$$
 H=\psi(N),\quad Z=\alpha N,\quad C_N=Z-HV(N,Z).
$$
The earlier argument shows that $C_N$ stays bounded for any fixed $0<\alpha<1$. Dividing $C_N$ by $H$ tells us how much the best counter can improve on the elementary miss bound $Z/H$.

**What happens when we turn the dial?** Write $s=1/(1-\alpha)$. For $s>2$ between consecutive integers, the answer after rescaling is
$$
 \boxed{\lim_{N\to\infty} s C_N=\psi(\lfloor s\rfloor).} \tag{1}
$$
The limiting curve climbs exactly when the dial passes a prime or a power of a prime. Going past 6 adds nothing. Going past 7 adds $\log7$. Going past 8 adds $\log2$. Going past 9 adds $\log3$.

**At an integer $s=q\ge2$** the prediction is sharper than a choice of whether to include the endpoint:
$$
 \boxed{\liminf_{N\to\infty} q C_N=\psi(q-1),\qquad
        \limsup_{N\to\infty} q C_N=\psi(q).} \tag{2}
$$
Thus there is a genuine failure of convergence exactly at the prime powers. Here $q$ stays fixed and the memory size grows. This assertion concerns a correction to an optimal probability, measured on the scale $1/N$. It does not assert a discontinuity of order one in a device's ordinary failure rate.

The [smaller discrepancy range](a-finite-problem-for-the-counter-correction.md) has a different law. In particular as $\alpha$ increases to $1/2$ from below the limiting correction goes to zero, whereas just above it the limiting correction approaches $(\log2)/2$.

## 2. The test distribution

Use the exact cycle formulation in [§1 of the previous note](what-every-finite-counter-must-forget.md#1-exact-model-and-the-optimal-error). By finite minimax,
$$
 v:=V(N,Z)=\max_{\mathcal D}\min_{1\le d\le N}\Pr_{\mathcal D}(d\mid M). \tag{3}
$$
Here the maximum runs over probability distributions on integers $1\le M\le e^Z$. Replacing each $M$ by its gcd with $\operatorname{lcm}(1,\ldots,N)$ preserves every incidence. Use such an optimal distribution. We have the exact accounting identity
$$
 C_N=\mathbb E(Z-\log M)+
 \sum_{p^j\le N}(\Pr(p^j\mid M)-v)\log p. \tag{4}
$$
All terms are nonnegative. By the earlier theorem and the prime number theorem, $C_N=O_\alpha(1)$ and $v\to\alpha$.

For an integer $b\ge2$ fixed, set
$$
 W_b=\theta(N)-\theta(N/b)=\sum_{N/b<p\le N}\log p.
$$
If $Z-W_b\to+\infty$ on a subsequence, then $\Pr(b\mid M)\to1$ there. To prove this, on $b\nmid M$ the primes above $N/b$ supply at most $W_b$ in log size, since their squares exceed $N$ eventually. For each $p^j\le N/b$,
$$
 \Pr(p^j\mid M,\ b\nmid M)\le\Pr(p^j\mid M)-v,
$$
because $\operatorname{lcm}(p^j,b)\le N$ is covered with probability at least $v$. For $p\le N/b$ there are at most $1+\log_2 b$ further powers between $N/b$ and $N$. Each corresponding probability on $b\nmid M$ is bounded by the same estimate for the first power of $p$. Summing with weights $\log p$ in (4) gives
$$
 (Z-W_b)\Pr(b\nmid M)\ll_b C_N. \tag{5}
$$
This bound is useful even where the supply of large primes differs from the target by a tiny fraction of $N$.

It follows that whenever $Z-W_k\to+\infty$ all fixed powers through $k$ must be present with probability tending to 1. Thus
$$
 \liminf C_N\ \ge\ (1-\alpha)\psi(k) \tag{6}
$$
along those sizes. For $k=1$ the lower bound is zero and requires no condition.

## 3. Rounding with arbitrarily small fixed loss

Here is a refinement of [the rounding lemma](what-every-finite-counter-must-forget.md#3-choosing-primes-without-wasting-a-whole-primes-price). Among all primes in a fixed band $aN<p\le bN$, $0<a<b\le1$, request the same inclusion probability $r$ for each, with
$$
 \min(r,1-r) \gg N^{-1/2}.
$$
For any fixed $\epsilon>0$ and all sufficiently large $N$, one can meet these marginal probabilities with log sum within $\epsilon$ of its expectation on **every outcome**.

Reserve a fixed subinterval of relative endpoints within $(a,b)$ with log width below $\epsilon$. Outside it, round the constant fractional list $r$ by preserving its weighted sum until one fractional entry remains, using the endpoint construction of the lemma with just one equation. Round the last entry preserving its expectation. The resulting signed cost error $D$ has mean zero and $|D|\le\log N$. In the reserve, of total weight $W_R\asymp N$, request conditional marginal $r-D/W_R$. It is still at distance $\gg N^{-1/2}$ from both 0 and 1. Apply the lemma inside the reserve. Its two lists in (5) of the previous note change each entry by $O_{\epsilon,a,b}(\log^2 N/N)$, so they remain in the unit interval even with this shrinking margin. The prime number theorem gives the required variance within the reserve. The resulting rounding error is smaller than $\epsilon$, and averaging over $D$ gives the original $r$. Only the reserve width is made small. It stays fixed while $N$ grows.

## 4. How to attain a step

Suppose $k\ge2$, $\alpha>1/(k+1)$, and
$$
 W_{k+1}-Z\gg\sqrt N
$$
with a positive implied lower bound. We will show $\limsup C_N\le(1-\alpha)\psi(k)$ along these sizes.

Set $W=W_{k+1}$, $b=\psi(k)$, $c=H-b-W$. Always include the base $L_0=\operatorname{lcm}(1,\ldots,k)$ in $M$. With probability
$$
 r=\frac{Z-b-\epsilon}{H-b}
$$
extend it to the full product of the maximal powers at primes through $N/(k+1)$. Let $J$ be that choice, 1 or 0. Fill from the prime band above $N/(k+1)$ with common conditional marginal
$$
 \frac{Z-b-\epsilon-Jc}{W}.
$$
This stays at distance $\gg N^{-1/2}$ from both endpoints, since $c/N\to1/(k+1)$ and by the stated inequality. Section 3 makes the log size at most $Z$ on every draw. The mean inclusion probability of each high prime equals $r$. Its possible cofactors through $N$ are at most $k$, covered by $L_0$. All periods without such a prime are covered on $J=1$. Hence $v\ge r$ and
$$
 C_N\le Z-rH=(1-r)b+\epsilon.
$$
Let $N\to\infty$, then $\epsilon\downarrow0$. This proves the upper bound. For $k<s<k+1$ the prime number theorem gives both $Z-W_k\gg N$ and $W_{k+1}-Z\gg N$, so (6) proves (1).

## 5. What happens at a boundary

Fix $q\ge2$ and put $\alpha=1-1/q$. The lower bound (6) with $k=q-1$ and the upper bound of §4 with $k=q$ give the two outside bounds in (2) for all large $N$ in the limiting sense. To see that both occur, consider
$$
 W_q-Z=(\theta(N)-N)-(\theta(N/q)-N/q).
$$
This quantity divided by $\sqrt N$ is unbounded above and below. Indeed [Littlewood's oscillation theorem, see (1.5)](https://matwbn.icm.edu.pl/ksiazki/aa/aa40/aa4034.pdf#page=1) gives the same unboundedness for $(\psi(x)-x)/\sqrt x$, hence for $(\theta(x)-x)/\sqrt x$ since the difference is bounded at that scale. A one-sided bound for the displayed difference would extend to real $x$ with an $O(1)$ change before scaling, by taking $\lfloor x\rfloor$ and using integral $q$. Summing it at $x,x/q,x/q^2,\ldots$ would give a one-sided bound for $\theta(x)-x$ of order $\sqrt x$, a contradiction.

Along a subsequence with $Z-W_q\gg\sqrt N$, (5) forces even $q$ to be covered with probability tending to one. Thus (6) achieves the upper endpoint. Along a subsequence with $W_q-Z\gg\sqrt N$ and $q\ge3$, use §4 with $k=q-1$ to achieve the lower endpoint. That proof requires $\alpha>1/q$, explaining the separate case below.

### The two halves

Take $q=2$, so $Z=N/2$. Suppose $W_2-Z\gg\sqrt N$. We need the upper bound $C_N\to0$. Split the log weights into
$$
 W=\sum_{N/2<p\le N}\log p,\qquad
 U=\sum_{N/3<p\le N/2}\log p,\qquad
 b=\log2,\qquad c=H-W-U-b.
$$
Here $W/N\to1/2$, $U/N\to1/6$ and $c/N\to1/3$. Fix $0<\xi<1/4$ and a small $\epsilon>0$. Put $r=(Z-\xi b-2\epsilon)/H$. Choose one of three starting integers.

| Starting integer | Probability | Log cost |
|---|---:|---:|
| Full product of maximal powers at primes through $N/3$ | $r$ | $b+c$ |
| 2 alone | $\xi$ | $b$ |
| 1 | $1-r-\xi$ | 0 |

In the first two cases request the middle primes in $U$ with common probability $r/(r+\xi)$. In the last case request none. For each row request the primes in $W$ with the common probability that makes the expected total log cost **in that row** equal to $Z-2\epsilon$. All these high probabilities are allowed. For the first row the limiting residual cost divided by $N$ is $(1-r_*)/6>0$, where $r_*=(1/2)/(1/2+\xi)$. For the second it is $1/2-r_*/6$. Both are strictly below $1/2$. For the third the upper margin follows from $W-Z\gg\sqrt N$. Apply §3 in each band with loss at most $\epsilon$.

The unconditional marginal of each middle prime is $r$, and it is included only with 2. The high prime marginal is $r$ by the expected cost identity $Z-2\epsilon=rH+\xi b$. Every period is therefore covered with probability at least $r$. This proves $C_N\le\xi b+2\epsilon$. Let the two fixed parameters tend to zero after taking the upper limit. This proves (2) also for $q=2$.

## 6. What the transition means

In the original model, a new divisibility requirement appears at $q=p^j$. In this calculation the price of a counter's optimization changes because the supply of large primes becomes insufficient to fill its allowed log size without using smaller factors. A factor through $q$ that was optional in some settings becomes unavoidable in almost all of them. The price difference is $\psi(q)-\psi(q-1)$, exactly the information added by the original step.

The parameter $s$ is a transformed discrepancy limit. It is **not** physical time. Nor does (2) specify how frequently each behavior occurs or rule out intermediate subsequential values. The result gives a precise way in which a counting constraint alone can generate the prime-power steps, including a boundary effect that a uniform-density model would miss.
