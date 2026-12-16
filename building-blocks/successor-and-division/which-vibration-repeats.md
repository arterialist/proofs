# Which vibration repeats?

**17 December 2026 · Experiments on published spectra.** A molecule has a bending vibration. You find two more levels, both close to twice the energy of one bend. Is one of them a second bend, or are you seeing a different motion? It resembles the [original question](../../ORIGINAL_IDEA.md) about counting. You can make 8 by multiplying earlier numbers. To make 13 you need a new piece.

In the [previous test](recovering-vibrations-from-energy-levels.md), looking for a sum gave a particularly bad answer for silylene, SiH₂. The bend is at about 998.61. The three candidates are at 1,978.35, 1,993.00 and 2,005.54. **Both wrong answers are closer to double the first number than the right answer is.** Energies here and below are reported in inverse centimetres, as in the tables.

We tried two ways to break the tie.

1. **Look higher up the same list.** Predict where a third bend would appear for each possible assignment. Ask a yes-or-no question at a place where the answers should differ. This helped on some hard examples but was brittle.
2. **Change the rotation.** The energy of the repeat could shift about twice as much as the energy of the original bend, even if the absolute energy is a poor match. This identified the repeat at zero rotation in all eight tables examined. Using the same rule to follow the level at high rotation was much less reliable. A [separate exact calculation](which-measurement-can-withstand-error.md) finds which comparison tolerates the largest errors at the starting point.

These are emulated measurements on assigned energy lists. The tables include experimental reconstructions, calculated energies and mixtures of the two. Several describe the same molecule or nearby isotopes. They are far from eight independent discoveries. This test uses the idea of recovering building blocks from combinations. It makes no use of RH and offers no evidence of a new force or of hidden spatial dimensions.

## How the count test works

Use one group with fixed rotational labels $g=(J,K_a,K_c)$. After subtracting the energy of the first entry, write the next four positive levels in order as $b,x_2,x_3,x_4$. Assume the ground vibration comes first, then one bend, then two stretches and a second bend in some order. These are real restrictions. We check how often they fail. If rank $i$ is the repeat, predict the next three levels by sorting

$$
3(x_i-b),\quad b+x_j,\quad b+x_k,\qquad
\{i,j,k\}=\{2,3,4\}.
$$

A quadratic in the number of bends through $0,b,x_i$ takes the value $3(x_i-b)$ at three. The other predictions simply add a stretch to one bend. The unknown interactions in these last two sums are a weakness. With $b+x_i$ in place of the first prediction, **all three lists would be identical**, so these observations could not separate them.

Between the smallest predicted value for rank 2 and the nearer end of the range predicted by ranks 3 and 4, put a cutoff halfway across the gap. Ask whether there is another entry by then. If this rules out rank 2, pick the coordinate where the remaining two sorted lists differ most. At the midpoint, ask whether that many new levels have appeared. The [fixed procedure](../../certificates/prime-birth/one-more-level-design.md) handles ties, abstentions and cutoffs below the last known level.

For example in SiH₂ at $J=0$, rank two predicts a minimum near 2,939.23. Both alternatives predict about 2,976.96. The next actual entry is at 2,951.68, below the cutoff of about 2,958.09. The answer correctly selects the second level. We used this case in developing the test.

**Why use a midpoint?** Suppose that two models predict sorted lists $a,b$ of the same length, and the tolerance on each level is $r$. Count through any threshold, including the endpoint. If some $|a_j-b_j|>2r$, a query at the midpoint separates the models by comparing the count with $j$. If every difference is at most $2r$, the coordinatewise midpoint is itself an ordered list that fits both models. Even the full list can be ambiguous. This proves the optimal tolerance for the two-model problem with unrestricted cutoffs. It does not guarantee that either model fits real data to that accuracy. The first bit in our three-model test is restricted to the minimum.

## Did the extra count help?

The following comparison uses $1\le J\le10$, with 120 possible groups per table. A usable group has a distinct set of first five entries. An eligible group also has the assumed set of initial assignments in the right order, allowing a permutation of the overtone and stretches. All 120 have usable inputs here. Each score counts eligible successes. Counting broken starting assumptions as failures gives the same numerators out of 120 for the complete assignment.

| Table | Eligible | First bit right | Full rank right | Closest to twice | Always second | Fit all three later values | Full rank after losing first later value |
|---|---:|---:|---:|---:|---:|---:|---:|
| H₂¹⁶O, W2024 | 120 | 118 | 118 | 120 | 118 | 118 | 0 |
| HD¹⁶O, VTT | 87 | 87 | 85 | 87 | 0 | 82 | 83 |
| SiH₂, CATS | 95 | 33 | 29 | 0 | 89 | 33 | 0 |
| H₂S, AYT2 | 120 | 120 | 120 | 120 | 120 | 120 | 0 |
| H₂S, Ma entries | 120 | 118 | 118 | 120 | 120 | 118 | 0 |
| H₂¹⁷O, HotWat78 | 120 | 118 | 118 | 118 | 118 | 118 | 0 |
| H₂¹⁸O, HotWat78 | 120 | 120 | 120 | 120 | 120 | 120 | 0 |

The fit column minimizes the largest absolute discrepancy from the next three levels. All 95 eligible SiH₂ groups here have at least two candidates within 5% of twice the bend. Among them 84 have the expected three later assignments, yet the full rule still gets only 26 of those right. On W2024 the closest rule gets all twelve hard cases and the new rule gets ten. Simply losing the next entry destroys the comparison on several tables. At $11\le J\le20$ the H₂S subset tagged Ma has just 105 eligible groups out of 320. Of those, the 38 with the expected later labels give all 38 correct answers and the other 67 give none. A zero answer can reflect an incomplete list.

The [full results](../../certificates/prime-birth/rotation-comparisons.txt) include the harmonic control, the stress range, completeness of the predictions, the hard cases and changes after dropping the first new level. No missing or unexpected later labels are used to filter the primary score.

## What changes with rotation?

Keep the first five energies in each group and ignore their vibrational labels. The subscript 0 denotes the group with zero overall rotation. Let $b_g$ and $x_{gj}$ again be measured from the first entry in group $g$. Try each possible rank $i$ at rest, and look in the rotated group for a level close to

$$
x_{0i}+2(b_g-b_0).
$$

Equivalently, find which difference $x_{0i}-2b_0$ is best preserved. For each candidate sum the distances to the nearest ranks 2, 3 or 4 in each of the three groups with $J=1$. Choose the smallest sum. A second rule uses only the group with the largest change of $b$. In these data that group is always $(1,1,0)$.

Here is the physical approximation. Write an energy in group $g$ with excitation counts $v$ as $F(v)+R_g+\sum_i c_{gi}v_i$. Subtracting the ground energy removes $R_g$. Taking the difference between groups removes the unknown $F(v)$, even if it includes strong interactions. If the response term is linear in the counts, doubling one excitation exactly doubles its response. This is motivated by the first-order expansion of rotational constants in vibrational occupation numbers, see [Clabo, equation 12](https://escholarship.org/content/qt7dk248wz/qt7dk248wz.pdf#page=22). The level response itself is an approximation. It can change substantially with rotation and state mixing.

For SiH₂ under $(1,1,0)$, the absolute misses in rank order are about 0.408, 1.033 and 0.587. They identify the **second** level as the overtone. In HDO the same rule picks the **third**. A constant answer would miss one of these examples. Fitting a shift of zero in place of twice the change fails to select the initial rank on every table. A factor of one works on SiH₂ and H₂S but misses ordinary and deuterated water. These small comparisons do not establish that two is a uniquely optimal coefficient.

## What transferred and what failed?

We fixed [this follow-up comparison](../../certificates/prime-birth/rotation-response-design.md) after seeing the count failures. It includes an additional [empirical HD¹⁶O source](https://doi.org/10.3390/molecules29235508), whose supplementary table SM3 reports energies derived from absorption measurements. It was compiled for the five vibration types of interest. We inspected the paper, format and four ground-vibration rows before fixing the rule. The other HDO source, [VTT](https://academic.oup.com/mnras/article/402/1/492/1033940), is computed. They are two sources for one molecule.

Once the rank at rest is inferred, use the same prediction at a further rotation to select a level. Here are the full-rank results. Each pair of numbers covers $2\le J\le10$ and $11\le J\le20$, respectively, with 117 and 320 possible groups. The single-setting and three-setting rules selected the same rank at rest, so give identical results. Giving the true starting rank to the same prediction also gives identical results. The last column gives a different baseline with extra information, simply keeping the known starting rank at every rotation.

| Table | Usable | Eligible | Response correct | Closest to twice | Keep starting rank |
|---|---:|---:|---:|---:|---:|
| W2024 | 117 / 320 | 117 / 319 | 115 / 275 | 117 / 317 | 115 / 189 |
| HDO, VTT | 117 / 283 | 84 / 2 | 84 / 2 | 84 / 2 | 84 / 2 |
| SiH₂ | 117 / 320 | 92 / 112 | 39 / 32 | 0 / 4 | 86 / 95 |
| H₂S | 117 / 320 | 117 / 320 | 117 / 318 | 117 / 318 | 117 / 318 |
| H₂S, Ma | 117 / 187 | 117 / 105 | 117 / 105 | 117 / 105 | 117 / 105 |
| H₂¹⁷O | 117 / 320 | 117 / 316 | 115 / 272 | 115 / 312 | 115 / 187 |
| H₂¹⁸O | 117 / 320 | 117 / 267 | 117 / 224 | 117 / 261 | 117 / 191 |
| HDO, SM3 | 107 / 17 | 107 / 17 | 107 / 17 | 107 / 17 | 107 / 17 |

In the empirical HDO table all 60 low and 11 high eligible hard cases were correct, including for both simple baselines. Only 17 of the 320 higher groups supplied the required inputs. For high W2024 levels the response rule repaired 86 errors of the fixed-rank rule and lost none. For high SiH₂ levels it repaired four and lost 67. Some derivations of energies involve a common network of measurements. Assignments themselves can be approximate. For example [CATS](https://arxiv.org/abs/2004.01005) uses a potential fitted to empirical terms to compute many more levels.

**What this might be good for.** The response gives an interpretable check of competing assignments near the starting level, where simple doubling can be misleading. Following that assignment far away is a different problem. One could use the initial response to decide whether simple doubling has already failed, then flag the case for review. Choosing a rule for later rotations on that basis would be a new, post hoc procedure here. No evidence of superiority to working spectroscopic methods, automatic assignment of a raw spectrum or generalization to a new class of molecules is claimed.

## Reproduction

The first design is at [9255cb0](https://github.com/arterialist/proofs/commit/9255cb0c04d7ddd840a44cd53448065145446fcd), the second at [84c601e](https://github.com/arterialist/proofs/commit/84c601e745fce790f4edcf1359390b6d92e8d21d). These record the sequence locally. They are not external preregistrations. The error-radius analysis was developed after the observations.

The [count test](../../certificates/prime-birth/one_more_level.py), [rotation test](../../certificates/prime-birth/rotation_response.py) and [error certificates](../../certificates/prime-birth/rotation_radius.py) use the [previous hashes and data sources](recovering-vibrations-from-energy-levels.md#5-reproducing-the-checks), plus SM3. The latter contains 1,121 nonzero entries. Use its current-study energy field and add the conventional zero for the nonrotating ground state. Use the published rotational quantum labels. Entries with no assigned vibration still participate in the count when their rotational labels are available. No source tables are redistributed.

With Python 3.10+, NumPy and curl, run from the repository root with assertions enabled. The optional CSV files give the individual group results. Reuse a populated cache without the fetch flags if preferred.

~~~sh
cache=$(mktemp -d)
cd certificates/prime-birth
{
  python3 one_more_level.py "$cache" --fetch --self-test --csv "$cache/first.csv"
  python3 rotation_response.py "$cache" --fetch --csv "$cache/second.csv"
  python3 rotation_radius.py "$cache"
} > "$cache/results.txt"
diff -u rotation-comparisons.txt "$cache/results.txt"
~~~

In the log, the first table reports the number of eligible cases followed by correct bit and rank totals in the indicated order. The full-assignment numerators stay the same when all usable groups are included, since broken starting assignments then count as failures. The columns marked “cert” require the stated three later assignments and the measured maximum error smaller than the decision half-gap, with both gaps checked when the correct decision requires two readings. They explain successes after seeing the answers. They cannot be used to screen unknown spectra in advance.
