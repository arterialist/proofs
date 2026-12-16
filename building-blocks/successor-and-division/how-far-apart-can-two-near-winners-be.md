# How far apart can two near winners be?

**17 December 2026 · Draft inequalities, sharp examples and an application to the prime dial.** The starting point is [Twin peaks, a quantitative form of Pimentel's perturbation argument, Proposition 1 and Theorem 2](https://math.berkeley.edu/~alanmh/papers/TwinPeaks.pdf#page=2). The note there gives a probability bound with constant 16 in terms of mean speed. Below we derive 8, a two-sided integral estimate, and a separate stability inequality. These arguments are proposed for review. No priority claim is intended.

## 1. The question for an instrument

Suppose a device chooses the location with the highest score. Turning a knob gives points to locations in proportion to how far to the right they are. There may be many competing peaks. If every score is a little uncertain, how far apart could two good answers be?

A single setting can be arbitrarily fragile. At the precise moment the winner jumps, two distant peaks tie. Across a whole sweep there is a constraint. **The average squared distance between the outermost good answers is controlled, from above and below, by the tolerance and how far the winner travels.** No independence, normal noise, or smooth peak shape is needed. Changing the shape can change the coefficient by a factor of four.

There is also a distinction between two questions. How wide is the set of plausible answers? And how much do the answers from two fixed instruments differ? The second can have a substantially smaller upper bound.

## 2. Setup

Let $f:\mathbb R\to[-\infty,\infty)$ be upper semicontinuous, finite somewhere, with $f(x)+tx\to-\infty$ at both ends for every real $t$. A closed constraint on $x$ can be imposed by setting $f=-\infty$ elsewhere. Write
$$
 H(t)=\max_x\{f(x)+tx\},\qquad R(t)=\max\arg\max_x\{f(x)+tx\}.
$$
For $\epsilon>0$ let
$$
 E_t=\{x:f(x)+tx\ge H(t)-\epsilon\},\quad
 l(t)=\min E_t,\quad r(t)=\max E_t,\quad D(t)=r(t)-l(t).
$$
The interval between its extremes can contain poor answers. We measure the span, including the gaps. All sets of near choices on a compact tilt range stay in a common compact set by the decay assumption at the endpoint tilts.

The function $H$ is finite and convex. Its right derivative is $R$ and its left derivative is the smallest exact winner. For example the difference quotient from $t$ to $t+h$, $h>0$, lies between $R(t)$ and $R(t+h)$ by evaluating each maximum at the other winner. Exact winners are ordered as the tilt increases by adding their two optimality inequalities. Compactness and upper semicontinuity force $R(t+h)\to R(t)$ from the right. The analogous argument from the left gives the smallest winner. In particular $R$ is nondecreasing, and increments of $H$ are integrals of $R$.

## 3. A two-sided bound

For $a<b$ and $0<h<(b-a)/2$ we claim
$$
 \boxed{
 \begin{aligned}
 2\epsilon\big[R(b-h)-R(a+h)-2\epsilon/h\big]_+
  &\le\int_a^b D(t)^2\,dt\\
  &\le8\epsilon\big[R(b+h)-R(a-h)+2\epsilon/h\big].
 \end{aligned}} \tag{1}
$$
The upper bound holds for any $h>0$. Here $[z]_+=\max(z,0)$.

### A common area calculation

Integrate over each span with a distance weight. At any $t$,
$$
 J(t)=\int_{l(t)}^{r(t)}|z-R(t)|\,dz
 =\frac{(R(t)-l(t))^2+(r(t)-R(t))^2}{2},
 \qquad \frac{D(t)^2}4\le J(t)\le\frac{D(t)^2}2.
$$
We will reverse the order of integration. The endpoints of the near sets are measurable by compactness and closedness of the graph on bounded ranges. The same proofs apply to random profiles with measurable extrema.

### Upper bound

For $z$ in the span, set $H^*(z)=\sup_s(sz-H(s))$. At the endpoints $H^*(z)\le-f(z)$, hence
$$
 0\le H(t)+H^*(z)-tz\le\epsilon
 \tag{2}
$$
there, and throughout the span by convexity in $z$. At fixed $z$ the middle expression is convex in $t$, with derivative $R(t)-z$ almost everywhere. On its sublevel set (2) the integral of the absolute derivative is at most $2\epsilon$. The function can fall by at most $\epsilon$ and rise by at most $\epsilon$ there.

Comparing a near winner at $t$ with the optimum at $t+h$ gives $r(t)\le R(t+h)+\epsilon/h$. Likewise $l(t)\ge R(t-h)-\epsilon/h$. Thus all $z$ in the area calculation lie in an interval of length at most $R(b+h)-R(a-h)+2\epsilon/h$. Integrating first in $t$ and using $D^2\le4J$ proves the upper bound.

### Lower bound

Fix
$$
 R(a+h)+\epsilon/h<z<R(b-h)-\epsilon/h .
$$
There is a tilt $\tau\in(a+h,b-h]$ with $L=R(\tau-)\le z\le R(\tau)=U$, by taking the first crossing. Both $L$ and $U$ are actual winners at $\tau$. For $t\le\tau$ the deficit of the fixed candidate $U$ is
$$
 H(t)-H(\tau)+(\tau-t)U=\int_t^\tau(U-R(s))\,ds .
$$
At $a$ it exceeds $\epsilon$ by the contribution on $[a,a+h]$ alone. Choose $t_-$ where it equals $\epsilon$. On $[t_-,\tau)$ the span contains $z$ because $R(t)\le L\le z\le U$ and $U$ is a near winner. When $L<U$,
$$
 \int_{t_-}^\tau |R(t)-z|\,dt
 \ge\frac{z-L}{U-L}\int_{t_-}^\tau(U-R(t))\,dt
 =\frac{z-L}{U-L}\epsilon.
$$
Repeating on the right using candidate $L$ gives at least $(U-z)\epsilon/(U-L)$. When $U=L=z$ the two integrals equal $\epsilon$ each. Thus the integral over $t$ for this $z$ is at least $\epsilon$ even if all intermediate locations between two winners are forbidden. Integrate over $z$ and use $D^2\ge2J$. This proves (1).

If the range swept by $R$ omits no intermediate values, $U=L$ at the crossings and 4 replaces 2 in the lower bound. The same improvement holds when $f$ itself is concave, since then every $z\in[L,U]$ is a true winner and the preceding argument uses $z$ itself as both fixed candidates.

## 4. Sharpness and why the intermediate answers matter

Here are three profiles with very different behavior. The statements refer to squared span divided by tolerance, per unit distance traveled by the exact winner.

* **Smooth parabola, coefficient 8.** For $f(x)=-x^2/(2v)$, $v>0$, one has $R(t)=vt$ and $D(t)^2=8v\epsilon$ exactly.
* **Two isolated choices, coefficient 2.** Allow only $x=0,d$ with equal scores. Then $R$ jumps by $d$ at zero and $D=d$ just when $|t|\le\epsilon/d$. On any fixed interval containing zero in its interior, the integral is $2\epsilon d$ for sufficiently small $\epsilon$.
* **A filled segment, coefficient 4.** Allow every $x\in[0,d]$ with equal scores. The rightmost winner is identical for every setting. Now $D(t)=\min(d,\epsilon/|t|)$, taking $d$ at zero. On the whole line its squared integral is $4\epsilon d$, and cutting to the same fixed interval loses $O(\epsilon^2)$.

In fact the **entire best-score curve** $H$ and exact rightmost response $R$ coincide in the last two cases. They do not tell us which uncertainty law applies.

For a finite sequence of jumps, with the extreme tilt settings away from jumps, the isolated-choice calculation adds over the jump lengths provided exactly two candidates tie at each jump and the set of candidates is finite. In a small fixed neighborhood of each jump all other candidates lose by a fixed margin. Outside those neighborhoods the winner is uniformly separated. With a concave piecewise linear score and the full intervening segments allowed, the filled-segment calculation adds instead. Near a jump the two adjacent exterior pieces have slopes in the objective bounded away from zero. Their contributions enlarge the span by at most $O(\epsilon)$, hence affect the integral by at most $O(\epsilon^2\log(1/\epsilon))$ there. Away from jumps the span is $O(\epsilon)$. These arguments also work locally if a compact range uses just finitely many pieces.

**Application to division.** Use the [background-corrected prime dial](where-the-rotations-change-direction.md#3-a-dial-that-visits-every-transition) with $f=-\Phi$ on $[0,\infty)$. A compact range of strictly positive tilts with no endpoint ties uses only finitely many pieces. Allow all locations and the coefficient is 4. Keep only the prime-power corners and it is 2. The exact readings and the optimum values for positive tilts stay the same. Allowing intermediate points can double the leading mean squared ambiguity without changing a single regular reading. The statements remain true for the normalized and prime-only dials.

## 5. Random profiles and long sweeps

Assume every $R(t)$ is integrable, with $\mathbb E R(t)=m+vt$ for all real tilts. No integrability assumption on the random vertical offset is needed. If $D(t)\ge d>0$, testing $H(t+h)$ at $r(t)$ and $H(t-h)$ at $l(t)$ gives
$$
 H(t+h)+H(t-h)-2H(t)\ge hd-2\epsilon.
$$
The left side is always nonnegative and has mean $vh^2$, by integrating the slopes on the two intervals. Choosing $h=4\epsilon/d$ proves
$$
 \Pr(D(t)\ge d)\le\min(1,8v\epsilon/d^2).
$$
The parabola gives equality at $d=\sqrt{8v\epsilon}$ for $v>0$.

If in addition the law of $D(t)$ does not depend on the tilt, take expectations of (1) on increasingly long intervals with fixed $h$. Then
$$
 2v\epsilon\le\mathbb E D(0)^2\le8v\epsilon. \tag{3}
$$
For a deterministic sweep with $R(t)=vt+o(t)$ as $t\to\infty$ the corresponding lower and upper limits of the long-run mean square lie in the same interval. For example $v=1$ for the raw rotation dial because its displacement from the knob is bounded. The sharp lower constant in (3) can be realized with stationary widths by taking a uniformly shifted lattice of spacing $d$, scoring its sites by $-x^2/(2v)$ and forbidding the rest. The distance from a tilt to the closest switch is uniform on $[0,d/(2v)]$. For $\epsilon<d^2/(2v)$ the span is $d$ just when the distance is at most $\epsilon/d$. This gives exactly $2v\epsilon$.

## 6. Comparing two instruments

Let $f_1,f_2$ have the same allowed domain and assume $\sup(f_1-f_2)-\inf(f_1-f_2)\le\epsilon$ on it. Use the corresponding $H_i,R_i$. Then
$$
 \boxed{\int_a^b (R_1-R_2)^2\,dt
 \le\epsilon\big[\max_i R_i(b)-\min_i R_i(a)\big].} \tag{4}
$$
The difference $H_1-H_2$ stays within the same bounds as $f_1-f_2$. Subtract the midpoint to obtain a continuous function $G$ with $|G|\le\epsilon/2$. Its derivative is $R_1-R_2$ almost everywhere. Integrating by parts against the difference of the two nondecreasing right-continuous functions, with the Stieltjes measure on $(a,b]$, gives
$$
 \int_a^b (R_1-R_2)^2\,dt
 =[G(R_1-R_2)]_a^b-\int_{(a,b]}G\,d(R_1-R_2).
$$
Bounding the two endpoint terms and using the sum of the two variations gives (4), since $x+y+|x-y|=2\max(x,y)$ and $x+y-|x-y|=2\min(x,y)$. The constant is sharp. With just two locations 0 and $d$, raising the score of one by $\epsilon$ moves a switch by $\epsilon/d$. The squared difference integrates to $\epsilon d$ across an interval containing both switches.

The range of score differences is important. A shared vertical offset, however large, leaves the choices unchanged. Independently bounding errors by $\delta$ at every location gives $\epsilon=2\delta$ as a sufficient input. This is a guarantee about an actual pair of readouts over a sweep. It does not give a pointwise guarantee right at a switch.
