# A prediction for a different prime range

**17 December 2026 · Follow-up plan.** The [first sample](what-a-finer-ruler-revealed.md) already showed a miss. In a model that ignores how rapidly the fluctuations change with resolution, the Brownian box ratio at our two chosen cutoffs is about 4.350. The actual primes near $10^8$ gave 3.775. This motivates the following correction. The new interval has not been used to choose the model.

## What will be predicted?

Use the same box and gap counts, cutoffs $1/32$ and $1/512$, and logarithmic unit $h=2^{-10}$ as in the [original plan](wave-resolution-test-plan.md). Reserve $[2^{29},2^{30})$ for this comparison, with external guards. Include secondary units $2^{-12}$ and $2^{-14}$. The primary score is absolute error on the fine-to-coarse box ratio. A secondary score is absolute error on the fine gap-to-box share.

Before scoring this interval, simulate a stationary-increment Gaussian velocity with variance function
$$
 V_h(u)=\frac{2B(h|u|)}{h\log(1/h)},\qquad |u|\le64,
$$
where $B$ is the smooth background of [the zeta rotation signal](where-the-rotations-change-direction.md#2-the-distance-identity). This $B$ is not Brownian motion. The process is anchored at zero and integrated once, then penalized by $-u^2/2$. Use the same grids and guard widths as for the Gaussian control in the first sample. Use independent PCG64 streams with seeds $2026121800+j$ for $h=2^{-j}$. Use 32 replicates for each scale, scoring the finer grid first.

The reason for this variance is that averaging an independently phased slope difference of the distance signal gives variance $2F(v)$ at displacement $v$, treating each positive height as a separate mode. At distances less than $\log2$ the formula has no arithmetic hinge, so $F(v)=B(v)$ **exactly**. The full simulated domain lies in that range. A Gaussian process with this covariance is an approximation to random phases. Equal second moments do not imply equal distributions.

The expansion $2B(v)=v(\log(1/v)+1-\gamma_{\rm E}-\log(2\pi))+O(v^2)$ as $v\downarrow0$ suggests rougher behavior than a Brownian approximation at fixed $h$ over the tested cutoffs. We predict that the corrected box ratio will be **lower** than 4.350 and closer to the new prime measurement. We will also compare with simply reusing the first prime measurement. That is a more demanding baseline. Report all three absolute errors even if the correction loses.

## Repeating the division comparison

Also repeat the squarefree, cubefree and independent-mask comparisons on the new interval. Keep $L=2^{16}$ and use the original primary cutoffs. Use a fresh independent-mask seed, 2026121703. The target is to check whether the primary box ratios still separate the three rules in increasing order from cubefree to squarefree to independent retention, and to report the numerical changes. This comparison does not tune the prime correction.

## Predictions frozen before inspecting the next sample

The [simulations](../../certificates/prime-birth/wave_predictions.csv) give the following values with the finer grid. The program separates the [prediction and measurement commands](../../certificates/prime-birth/wave_next_range.py).

| Log unit | Box ratio | Fine gap-to-box share | Gap ratio |
| --- | ---: | ---: | ---: |
| $2^{-10}$ | 3.8205 | 0.5331 | 4.1307 |
| $2^{-12}$ | 3.8808 | 0.5232 | 4.1735 |
| $2^{-14}$ | 3.8984 | 0.5211 | 4.2251 |

All results are about finite observations of specific systems. Success would not establish independence of zeta heights or a model for a physical fluid.
