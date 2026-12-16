# Predicting a repeated vibration from its response to rotation

**17 December 2026. Exploratory follow-up with one additional source.** The [first count test](one-more-level-design.md) on nonzero rotational groups did poorly on SiH₂. Nearest to twice the bend missed all 95 eligible low groups on full rank. Reusing the $J=0$ rank outperformed both methods there. We have seen those comparisons. Before evaluating this new rule we located [Mikhailenko and collaborators' 2024 empirical HDO data, SM3](https://doi.org/10.3390/molecules29235508), inspected the header and four ground-vibration rows, and read the paper's description of the five vibrational states. These data concern a molecule already in the comparison, with energies based on experiment. The HDO VTT table is computed. This is a local plan, without external registration.

## Fixed procedure

Use the first five values per rotational group as in the earlier design. Include SM3 as a separate table, using the current-study field. Include the zero-energy ground state at $(0,0,0)$ if omitted. The SM3 table covers these five types of vibration by design. The other lists range over many more levels. No group $J>1$ can determine a prediction in another group.

At $J=0$, let $b_0$ be the first positive level and let $x_{0i}$ be the other three in increasing order. For each $i=2,3,4$ make a prediction in each of the three groups $g$ with $J=1$ using only its first positive level $b_g$,

$$
z_{gi}=x_{0i}+2(b_g-b_0).
$$

Score $i$ by the sum over those groups of the distance to the nearest of their levels of ranks 2 to 4. Pick the smallest score, breaking ties by smaller rank. Incomplete calibration means abstaining. In any test group choose the rank nearest this prediction with that group's own $b_g$. Also test calibration with just the $J=1$ group showing the largest absolute change of bend energy, breaking ties lexicographically in $(K_a,K_c)$. Use coefficients 0 and 1 in place of 2 as separate controls, repeating selection and testing with the same coefficient.

We have in mind the first-order dependence of effective rotational constants on vibration, as in [Clabo, eq. 12](https://escholarship.org/content/qt7dk248wz/qt7dk248wz.pdf#page=22). This is a heuristic approximation in a fixed group. The sensitivity to one more bend could repeat even when its precise energy does not. The calculation is a finite difference in two directions.

## Evaluation

Score the calibration rank at $J=0$. Separately evaluate full-rank identification on $2\le J\le10$ and $11\le J\le20$ for all the previous datasets and SM3. Keep the previous eligibility test, the hard subset, and the score on the whole set of usable inputs including broken assumptions. Report coverage. Compare nearest to $2b_g$, always choosing rank two, reusing the labeled $J=0$ rank, and using that labeled rank in the coefficient-two prediction. No claims of independence across groups. Also track the number of correct results where reusing the $J=0$ rank fails and the number lost where it succeeds. The additional source is useful for testing transfer but the five types of states are already specified. No claim of blind molecular discovery is intended.
