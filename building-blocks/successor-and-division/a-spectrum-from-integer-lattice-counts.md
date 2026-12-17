# A spectrum from integer lattice counts

**17 December 2026 · Plan before computing the integer signals.** The [two earlier plane rules](a-frequency-prediction-from-counting-grids.md) used known smooth terms involving real zeta values. We have seen their spectra. The new experiment changes the ambient dimension itself and uses integer arithmetic to remove the smooth terms.

## Geometric input

Use $d=2,3,4$. Count all subgroups $L$ of index $n$ in $\mathbb Z^d$ with no common integer scale. This means $L$ is not contained in $j\mathbb Z^d$ for any $j>1$. Denote the count by $A_d(n)$. Distinct subgroups are counted even if related by a rotation. This is a full-rank lattice problem.

Let $r=d^2$ and write $\prod_{j=0}^d(1-2^j z)=\sum_{i=0}^{d+1}c_i z^i$. For positive integers $M$ compute
$$
 S_d(M)=\sum_{i=0}^{d+1} c_i
        \sum_{2^i n\le M} A_d(n)(M-2^i n)^r .
$$
Take **exact integer sums**. The filter is chosen to cancel powers of size $M^{r+j}$ for $j=0,\ldots,d$. No numerical value of zeta, prime table or zero list may be supplied to the signal generator. A sieve generated within the calculation is allowed. Compare small cases with direct enumeration of Hermite normal forms.

## Measurements

Record $M=\lfloor\exp(y)+1/2\rfloor$ at $y=4+j/64$, $j=0,\ldots,896$. After computing the integer, divide by $M^{r+1/(2d)}$. Use the same zero-padded Fourier extraction as in the [plane test](a-frequency-prediction-from-counting-grids.md), at steps $1/32$ and $1/64$ in $y$, treating the rounded indices as measurements at the original grid. Report separately the effect of raising the lower bound of the sampled range from 4 to 8. For this sensitivity check reapply a Hann window over the shorter interval. Use $d$ times the angular frequency as the displayed ordinate.

For the main step $1/32$, in each dimension record the strongest ten retained peaks in $8<\gamma<50$ and list which true ordinates match once within 0.30. For the top three in each dimension we predict a peak within 0.20 of the first positive ordinate. We predict at least six, five and four distinct matched ordinates among the ten retained peaks at dimensions two, three and four respectively. Compare the raw locations of the first wave against the inverse-dimension scaling prediction.

Save the additional measurements at **every** $M=m^d$ up to the maximum index reached. These are sparse whole-number samples of the proposed RH criterion. Report how far such an experiment can go numerically. It cannot verify an asymptotic bound. No parameters will be inferred from the known ordinates to adjust the integer sequences.
