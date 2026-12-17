# Can the waves reconstruct the grid?

**17 December 2026 · Prediction after seeing the integer experiment, before computing any amplitudes.** We know the finite signal and peak table in [two to four dimensions](what-the-integer-grids-revealed.md), including the failure of the four-dimensional peak count. This test asks how much can be explained by superposing predicted waves **without** choosing any amplitude, phase or offset from the data.

Let $T_d(s)$ be the [transform of the filtered count](the-same-zero-in-every-dimension.md#5-the-continuous-transform). At each positive zeta zero $\rho$ use the coefficient
$$
 a_d(\rho)=K_d(\rho/d)\frac{\prod_{j=0}^{d-1}\zeta(\rho/d-j)}{d\,\zeta'(\rho)}.
$$
We use only numerically isolated simple zeros for this finite prediction. Use $2\Re(a_d(\rho)\exp(i\Im(\rho)\log M/d))$ for each wave. Add the residues of $T_d(s) M^{s-1/(2d)}$ on the negative real axis through $s=-12$ wherever poles occur. We predict a finite count of such real poles for $d=2$ and an infinite but rapidly converging real correction for $d=3,4$. We will give a separate derivation of the infinite formula with a specified limiting prescription.

Compute the relative root-mean-square error, the Euclidean norm of the error divided by the Euclidean norm of all the normalized integer readings in the group. At rounded indices use their actual logarithms in predicting phases. Use 3, 10, 30, 100 and 300 positive zeros. Report errors with and without the real correction. The following are the targets.

1. With 100 zeros and the real correction, predict relative error below 0.01 in each dimension on all 897 log readings. Also score the sparse power readings at indices at least 2 separately.
2. In dimension four, apply the original peak finder on the original 32 per unit grid to the 100-zero prediction with the real correction. Predict the same three matched ordinates within the original tolerance of 0.30, including the first wave ranking second. Predict that at least eight of the original ten measured maxima have different counterparts within 0.06 in the predicted top ten. This tests whether the apparent misses themselves follow from the finite wave calculation.
3. As a diagnostic only, lengthen the simulated log interval from $[4,18]$ to $[4,32]$ and then $[4,60]$ at the same rate. Keep the same rule and 100 zeros. Predict at least six matches in four dimensions at the longest length. These are model outputs, with no corresponding long integer experiment in hand.

The known zeros are inputs to these reconstructions. They were withheld from the original count and peak extraction. Matching a known finite trace provides a test of the proposed explanation, with no implication that the entire infinite expansion converges term by term in an arbitrary order.
