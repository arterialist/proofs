# What can another scan settle before we know the answers?

**17 December 2026 · A finite inverse problem and a proposed exact design rule.** We study measurements that report the largest adjusted value. The example on a surface is geometrical probe imaging. On the [raw prime curve](the-raw-readout.md) it is the highest point after subtracting a moving parabola. The signals have different origins. Their measurement maps share a mathematical form.

## 1. A three-pixel example

A valley has two lips at height zero. Its middle has unknown height $z$ between $-3$ and $-1$. Imagine a probe that at each point sees the larger of the local height and either neighbor's height minus 1. Every admissible valley produces exactly the same readings, $0,-1,0$. Even noiseless data leave the bottom uncertain by two units.

A sharper probe at the center, charging 2 for each neighbor, reads $\max(z,-2)$. It can do no worse than leave one unit uncertain. It might do much better if the answer is $-1.2$. The worst case is real, since $-3$ and $-2$ still produce identical records.

Two questions follow. How large can the remaining uncertainty be everywhere? Can we choose a small set of new measurement locations with a guarantee that holds for **every** possible set of new answers?

## 2. Precisely what the first measurements allow

Let $X$ be a finite set of pixels. The unknown heights satisfy
$$
 L_x\le h_x\le U_x,\qquad h_x-h_i\le D_{ix},
$$
where the real matrix $D$ has zero diagonal and $D_{ik}\le D_{ix}+D_{xk}$. For example $D_{ix}=s|x-i|$ imposes a slope limit. Asymmetry permits different bounds going uphill and downhill. Use finite prior height bounds here. They can be omitted if the displayed formulas below still give finite bounds.

Earlier measurements with known cost rows $C_j$ say
$$
 \ell_j\le M_j(h)=\max_x(h_x-C_{jx})\le u_j. \tag{1}
$$
The maximum is the highest adjusted value. The candidate surface
$$
 V_x=\min\{U_x,\min_j(u_j+C_{jx})\},\qquad
 H_x=\min_k(V_k+D_{kx})
$$
obeys all upper and difference constraints and dominates every admissible surface. Indeed any admissible value is bounded by every term of the minimum. The triangle inequality gives the difference constraints for $H$, and using $k=x$ gives the upper bounds. If $H$ violates any lower bound the data are inconsistent. Otherwise it is the greatest admissible surface.

For each reading form the set of positions that could support its lower bound,
$$
 W_j=\{x:H_x\ge\ell_j+C_{jx}\}.
$$
Assume consistency, so each is nonempty. Then the **smallest possible height at position $i$** is
$$
 \boxed{\ a_i=\max\left\{\max_x(L_x-D_{ix}),
       \max_j\min_{x\in W_j}(\ell_j+C_{jx}-D_{ix})\right\}.\ } \tag{2}
$$
Each measurement needs at least one witness in $W_j$, so any admissible $h_i$ is at least the right side. Conversely the greatest surface with an additional cap $h_i\le t$ is
$$
 F^i_t(x)=\min\{H_x,t+D_{ix}\},\qquad a_i\le t\le H_i. \tag{3}
$$
Both functions inside this minimum satisfy the difference constraints, hence so does their minimum. The floors and measurement lower bounds follow from (2), choosing a minimizing witness for each. The surface has $F^i_t(i)=t$. This proves all the marginal intervals are exact.

### When a plausible picture must itself match the data

The vector $a$ satisfies the difference constraints, by taking coordinatewise minima over solutions, but different coordinates can need different witnesses. If two heights lie in $[0,1]$ and their maximum must be 1, both minima are zero. They cannot be simultaneously attained.

With maximum absolute loss over pixels, the unconstrained minimax error is $w_{\max}/2$ where $w_{\max}=\max_i(H_i-a_i)$. Report the coordinate midpoints. If the output must itself satisfy all the measurements, the exact radius becomes
$$
 r_*=\max\left\{\frac{w_{\max}}{2},
       \max_j\left(\ell_j-\max_{x\in W_j}(a_x-C_{jx})\right)\right\}. \tag{4}
$$
At radius $r$ the report must be between $H-r$ and $a+r$. The greatest candidate is $\min(H,a+r)$. It obeys the difference constraints and floors. The two terms in (4) are respectively the conditions that it exceed $H-r$ and have a witness for every reading. Thus the radius is both necessary and sufficient. In the two-height example this doubles the error from $1/2$ to 1.

## 3. Exact uncertainty after an unobserved second scan

Choose in advance a list of new probe settings $y$. At each, the clean reading is
$$
 P_y(h)=\max_x(h_x-K_{yx}).
$$
The new replies each have additive errors of absolute size at most $\tau_y$, with up to $f$ of the **new** replies allowed arbitrary errors. The model imposes no correlation restrictions among the errors. A possible record means a list of replies compatible with at least one surface. We ask for the greatest remaining width of the possible heights at each $i$, over all possible records. The maximizing record may depend on $i$.

Define
$$
 Q_{yi}=\min_x(K_{yx}+D_{xi}),\qquad
 b_{iy}=P_y(F^i_{a_i})+Q_{yi}-a_i+2\tau_y.
$$
The first expression is the effective cost of seeing a peak at $i$ when it necessarily raises some neighboring heights. In fact
$$
 P_y(h)=\max_i(h_i-Q_{yi}), \tag{5}
$$
because $h_x=\max_i(h_i-D_{xi})$ on the admissible class. In particular $b_{iy}\ge0$.

**Result.** Write $b_{i,(r)}$ for the $r$th smallest of the selected entries in row $i$, taking a missing entry as infinity. The exact worst remaining width at $i$ is
$$
 \boxed{\ B_i=\min\{H_i-a_i,\ b_{i,(2f+1)}\}.\ } \tag{6}
$$
With no arbitrary errors the smallest single-probe bound controls the joint guarantee. This concerns worst cases for a fixed design. After particular answers, combining them can narrow the interval further.

**Necessity.** Take any two surfaces sharing a record, with heights $t$ and $t+b$ at $i$. Outside at most $2f$ settings both are within tolerance. By (3) the first surface is below $F^i_t$. By (5) the second gives at least $t+b-Q_{yi}$. Hence
$$
 b\le P_y(F^i_t)-t+Q_{yi}+2\tau_y \le b_{iy}
$$
at all those settings. The second inequality follows since $F^i_t(x)-t=\min(H_x-t,D_{ix})$ is nonincreasing in $t$. The old width is also an upper bound.

**Attainment.** Set $b=B_i$ and use the two surfaces
$$
 h^-(x)=F^i_{a_i}(x),\qquad
 h^+(x)=\max\{h^-(x),a_i+b-D_{xi}\}. \tag{7}
$$
The added function satisfies the difference constraints by the triangle inequality and is below $H$ since $a_i+b\le H_i$. The maximum is therefore still admissible, and the two heights differ by $b$ at $i$. Their clean replies differ by
$$
 \left(a_i+b-Q_{yi}-P_y(h^-)\right)_+ .
$$
At all except at most $2f$ settings this is at most $2\tau_y$, so the midpoint works as a common reply. Split the exceptions into two groups of at most $f$ each. Give the first surface's clean replies on one group and the second's on the other. Each world needs at most $f$ arbitrary errors. This constructs one full common record and proves sharpness.

## 4. Turning the bound into a measurement plan

Give each position a target width $w_i$. Ignore positions with old width at most $w_i$. At every remaining position choose at least $2f+1$ settings satisfying $b_{iy}\le w_i$. This is an exact covering problem by (6). One can allow repeated settings as separate candidates if the error budget counts separate readings. The result is about plans fixed before the new answers. The [monotone example](division-and-the-cost-of-a-reading.md) shows how much allowing adaptive choices can change a problem.

For a direct measurement of height $h_y$ the bound after capping by the old width simplifies to
$$
 \min\{H_i-a_i,\ D_{iy}+D_{yi}+2\tau_y\}.
$$
Indeed in (3) the alternative cap $H_y$ would already give a bound at least $H_i-a_i$ since $H_i\le H_y+D_{yi}$. Equivalently take all off-site costs sufficiently large. With symmetric slopes this requires covering each uncertain pixel with a ball of radius $(w_i-2\tau_y)/(2s)$ in the original distance when $s>0$ and $w_i\ge2\tau_y$.

### Why the settings form intervals on a line

Order the candidate settings and positions. Suppose every future tolerance is $\tau$ and both $K$ and $D$ obey the Monge inequality
$$
 A_{ix}+A_{jy}\le A_{iy}+A_{jx},\qquad i<j,\quad x<y.
$$
For instance, the cost of displacement through any convex function on the line has this property by comparing equal-length increments. It covers a parabolic probe, a linear slope bound, and the original tilted ruler whose cost includes a term $-yx$.

The effective matrix $Q$ is Monge too. For an off-diagonal pair $Q_{iy},Q_{jx}$ take minimizing intermediate positions $p,q$. When $p\le q$ use the Monge inequality on the final two costs in $D$ to swap destinations. When $p>q$ use it on $K$ to swap the first legs. Either way the sum for the ordered pair is no greater.

By (5),
$$
 P_y(F^i_{a_i})+Q_{yi}
   =\max_x \{F^i_{a_i}(x)+Q_{yi}-Q_{yx}\}.
$$
For each fixed $x$, the difference of columns is monotone as a function of $y$, in one direction for $x<i$ and the other for $x>i$. Its sublevel set is an initial or final segment, possibly empty or full. Intersecting them proves that the acceptable settings for each target form **one interval**.

For equal read costs, sort these intervals by increasing right endpoint. At each interval keep all previously selected positions, then add its rightmost unused positions until there are $2f+1$ selected inside it. If the interval lacks capacity, no plan works. Otherwise this gives the minimum count. To see why, maintain an optimum containing all greedy selections so far. Exchange any needed non-greedy choices in the current interval for the new rightmost ones, moving only to the right and staying inside it. Earlier intervals already have their greedy quota. Every later interval containing a moved point still contains its replacement, by the order of the right endpoints. This proves the exchange claim. For one required reading, the intervals that forced a new choice are disjoint and give a matching lower certificate.

## 5. What is classical and what to check

[Villarrubia (1997)](https://pmc.ncbi.nlm.nih.gov/articles/PMC4882144/) explains the dilation and erosion model of scanning probes and the role of contact locations in certainty maps. The largest possible subsolution of a max-plus equation and related covering problems are classical, as explained by [Tsiamis and Maragos](https://arxiv.org/pdf/1801.09850#page=5). The new questions pursued here are the exact lower endpoints with slope constraints, the simultaneous two-surface construction for future records, and the interval structure of the optimal design. No priority is claimed for the formulas or algorithms.

The [implementation](../../certificates/prime-birth/probe_uncertainty.py) and [finite checks](../../certificates/prime-birth/check_probe_uncertainty.py) use integer arithmetic in NumPy. Run the latter with Python 3.10 or newer. It constructs 100 small directed problems and exhausts surfaces on the four-site height grid $\{0,1,2,3\}^4$. It compares all pairs of compatible surfaces for each subset of five candidate readings with zero, one or two arbitrary errors in addition to bounded errors. The 38,400 coordinate optima agree with (6). It checks 800 explicit pairs from (7). The sharpness constructions preserve integrality of the surfaces on these inputs. The separate interval tests exhaust candidate selections in 1,200 small multicover problems and offsets of regular grids in 400 problems.

The [microscope experiment](choosing-the-second-scan.md) distinguishes synthetic rescans from the [observed steps](a-staircase-at-a-second-microscope.md). The argument here is finite. Unmodeled features between pixels, an uncertain tip shape, drift and forces on the sample may invalidate its assumptions.
