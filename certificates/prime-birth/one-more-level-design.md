# One more observation for the nearly doubled vibration

**17 December 2026. Fixed before running the comparison on nonzero rotational labels.** This follows [the earlier test](../../building-blocks/successor-and-division/recovering-vibrations-from-energy-levels.md). We have seen the $J=0$ examples, including the close misses on HDO and SiH₂. We used them to design the rule. The files were already on disk. We inspected the format, sources and some sample rows. This is a local design record, without external registration or blinding.

## The question and the rule

Within each fixed $(J,K_a,K_c)$ group, subtract the smallest energy. Let $b,x_2,x_3,x_4$ be the four smallest positive levels in increasing order. Suppose the first is one bend, and the remaining three are its first overtone and the two stretches in unknown order. Which of those levels is a repeat? We ask first whether the second is a repeat. Predict the next three levels under each possible rank $i=2,3,4$ for that repeat. Sort the list

$$
y_i=\big\{3(x_i-b),\ b+x_j\ (j\in\{2,3,4\},\ j\ne i)\big\}.
$$

The first expression extrapolates a quadratic through zero, $b$ and $x_i$. The other two ignore cross interactions. The result predicts a third bend and a bend plus each stretch. Write $m_i$ for the smallest prediction. If $m_2$ lies strictly outside $[m_3,m_4]$, put a cutoff halfway from it to the nearer end. If it lies inside, abstain. The $m_i$ for $i=3,4$ are ordered. Abstain if the cutoff is at or below $x_4$.

1. Read **one bit**. Is there at least one further entry through the cutoff? If yes, choose the side predicting the smaller minimum. If no, choose the side predicting the larger one. When that selects rank two, stop.
2. If the bit indicated a stretch at rank two, decide between ranks three and four. Use the coordinate $k\in\{1,2,3\}$ where the two sorted predictions differ most in absolute value, breaking ties by smaller $k$. Is the count after $x_4$ through their midpoint at least $k$? If yes, choose the smaller prediction there. Otherwise choose the larger. Abstain on zero separation or a cutoff at or below $x_4$.

Test the rank-two bit and the complete decision separately. Compare always choosing two, choosing the closest to $2b$ among ranks two to four (ties to lower rank), and the rank minimizing maximum absolute discrepancy between predicted and observed sorted levels five through seven (same tie rule, abstain if fewer than seven levels). Include a control using the same cutoff procedure with $b+x_i$ instead of the factor-three extrapolation. Because the three predictions then coincide as multisets, it should always abstain. As another control, replace the extrapolation with the harmonic prediction $3b$. No fitting to the later levels, the group labels or another group.

## Data and scoring

Use the [pinned tables](spectral_recovery_check.py). Count W2024 H₂¹⁶O, VTT HD¹⁶O, CATS SiH₂, AYT2 H₂S, its empirical Ma subset, and HotWat78 H₂¹⁷O and H₂¹⁸O separately. Include $1\le J\le10$ as primary and $11\le J\le20$ as stress. No combined percentage. All rows with integer $0\le K_a,K_c\le J$ and $K_a+K_c$ equal to $J$ or $J+1$ enter that group. Sort the energy values. The decision sees only the first five energies including the origin, followed by threshold answers on the remaining rows. A tie among the first five or between the fifth and sixth including the origin invalidates the proposed input. Count group coverage against all allowed triples, including missing groups. Show $J=0$ separately as development.

* Main test. Score every group whose ordered labels start 000, 010, then a permutation of 020, 100, 001. Eligibility uses the reference assignments only here. The first bit targets label 020 at rank two. Also compare on the subset where the first four positive levels make the choice hard, defined as at least two of ranks two through four within 5% of $2b$. Later assignments cannot exclude a group. Count abstentions as failures.
* Reliability check. Also break out groups where the next three labels are a permutation of 030, 110, 011. Report failure of this assumption explicitly. For those with the expected assignments, compare the maximum error of the sorted predictions under the true model with the half-gap used for the decision. A small model error suffices but is not necessary. Check whether the bit would change if the first later entry were missing.
* Unfiltered check. On all groups with a unique first five values, score the complete assignment including 000, 010 and both stretches as an unordered pair. A broken starting assumption counts as failure, including absent levels. Show whether a rule that knows the answer in the same molecule at $J=0$ and always reuses that rank does as well. This has extra label information.

Multiple groups come from the same molecular calculations or measurement networks. Their assignments can be approximate or incomplete. They are not independent molecules. The trial emulates queries on published energy lists. It does not test the difficulty of obtaining a count from a raw spectrum or tell an experimenter that every level is detectable. The method requires knowledge of the type of molecule and of the rotational labels. The arithmetic analogy is to deciding whether the next object can be made from earlier ones and choosing a later count where competing rules disagree.
