# A frequency prediction from counting grids

**17 December 2026 · Set after the test on remainders and before computing these grid profiles.** We have seen that the first gap signal has several strong peaks away from the zeros. We now switch to two counting rules with simpler arithmetic factors. We know the early zero ordinates and the expected transformation. They do not enter the calculation of either profile.

Use sublattices of the integer plane of index $n$. Write their generators as $(a,0),(b,c)$ with $a,c>0$, $ac=n$ and $0\le b<a$. For $d=2,3$ retain those for which $c$ is not divisible by a $d$-th power larger than one. Count the retained lattices and divide by $n$,
$$
 W_d(n)=\sum_{c\mid n,\ c\ d\text{-free}}1/c.
$$
Using [the same weight $K$ and sampling grid as before](can-remainder-counts-reveal-the-zero-frequencies.md), compute
$$
 G_d(x)=-2\zeta(d)\sum_{n\le x}W_d(n)K(n/x),
 \quad Z_d(y)=e^{y(1-1/(2d))}\big(G_d(e^y)-y-C_d+\zeta(d)e^{-y}\big),
$$
where
$$
 C_d=\gamma_{\rm Euler}+\log(2\pi)-1-(1+1/2+1/3)-d\,\zeta'(d)/\zeta(d).
$$
The real constants involve values on the absolutely convergent side of the Dirichlet series, with no zero ordinates needed. Use $4\le y\le18$, step $1/32$, and repeat with step $1/64$. Check against direct lattice counts at small sizes. The factor $\zeta(d)$ normalizes the density. The exponential magnification and small correction come from the proposed transform calculation.

## What will count as a success

Use the same Hann weighting, FFT sizes, peak separation of 0.9 on the displayed ordinate axis and peak search interval from 8 to 50 as before. The displayed ordinate is now **$d$ times the angular frequency** on the logarithmic axis. Record the ten strongest retained peaks or all if fewer. Match them one-to-one with zero ordinates.

1. Predict at least eight matches within 0.20 for $d=2$, and at least six within 0.25 for $d=3$ at the primary step. Report all recovered peaks, missed peaks and the twice-sampled comparison.
2. Predict that at both settings a peak among the three strongest gives the first positive ordinate within 0.15. The ratio of the two measured **unscaled** angular frequencies for this peak, cube rule over square rule, should be within 0.015 of $2/3$.
3. Compare with the previous gap signal at the three unmatched peak locations. Take a radius of 0.20 around each of 9.057, 11.784 and 27.280. At each location use the maximum amplitude in that interval divided by the maximum amplitude within 0.20 of 14.135 for the same signal. We predict smaller ratios for the square rule than for the previous gap signal in at least two of the three intervals.

Also vary the original gap restriction itself, summing over all positive gaps with no requirement that they be divisible by five. In the original formula drop the term $-(3/4)\log 5$ from the smooth offset and retain the $3/4$ magnification. Report the three ratios and leading peaks as a diagnostic. No conclusion about the cause of one spurious peak will follow from its proximity to another number alone.
