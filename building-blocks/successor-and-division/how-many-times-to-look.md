# How many times do we have to look?

**17 December 2026 · Finite measurement experiment.** The counter tells us only how many products are at or below a whole-number cutoff. It never tells us which products they are. The task is to identify which one of 86 known multiplication rules we are observing.

| What the observer can do | Exact counter | Each reading may be off by one |
|---|---:|---:|
| Decide all cutoffs beforehand | **4** | At most 24 |
| Choose the next cutoff after each reply | **3** | At most 8 |

These are worst-case guarantees over all 86 rules. Both clean numbers are optimal **within the specified pool of 4,096 possible cutoffs**. The noisy values are upper bounds. Errors may change direction at every step. The strong reduction in measurements comes with a large amount of prior information. We know the candidate list and we can query any pool position, including going back. A physical device running only forward would need random access to a stored record or repeatable experiments.

## The 86 cases

Use [the small branching example](many-arithmetics-with-one-count.md#9-finite-examples-with-exact-bounds). From the ordinary primes remove 101 and replace three primes by their square roots. The [dictionary](../../certificates/prime-birth/integer-dictionary.csv) uses every one of the 86 first-two-step prefixes. For each prefix add one certified prime in the next band. Columns after the three prime labels give a multiplicative-order witness for the last prime and the complete factorization of that prime minus one. The smaller primes are verified by enumeration.

All cases have the ordinary zeta zeros in the open right half-plane. Every count stays within eight of ordinary counting up to $10^{19}$, by the [same finite slope argument](the-first-different-integer-count.md#what-else-agrees). Indeed every third selection leaves a target beyond $10^{38}$, verified in the program. Every list can be continued to slope exactly one without changing any of these counts, by starting the further primes beyond $10^{38}$ as in that argument. The measurements identify the dictionary entry. They say nothing about which such continuation was used.

We compute each count using integer square roots. For a triple $r_1,r_2,r_3$ at a positive integer $n$ the formula is
$$
 N(n)=\sum_{S\subseteq\{1,2,3\}}(m_S-\lfloor m_S/101\rfloor),\quad
 m_S=\left\lfloor\sqrt{\left\lfloor n^2/\prod_{i\in S}r_i\right\rfloor}\right\rfloor .
$$
Only the offset $N(n)-n$ is needed. Subtract before converting to floating point. The [design](../../certificates/prime-birth/few-readings-design.md) and dictionary were committed at [f9b28c0](https://github.com/arterialist/proofs/commit/f9b28c0c13c0f784029e05f34fc582b706ed63db) before scoring the schedules. The adaptive and optimality checks are follow-ups.

## Fixed cutoffs

Generate a pool of 4,096 uniform integer cutoffs up to $10^{19}$ using the recorded seed. For each of the 3,655 unordered pairs, mark positions where their predictions differ by at least the required gap. Repeatedly choose the position separating the most pairs still unresolved, using the earliest draw to break ties. The [two resulting schedules](../../certificates/prime-birth/integer-cutoffs.txt) use gap 1 and gap 3 respectively. On each schedule the minimum over pairs of their largest absolute difference is exactly the requested gap. At gap 3 no measured value can be within one of both predictions at a distinguishing position. Thus even with a possible error of one on **every** observation only the true entry fits the entire schedule.

Four positions suffice in the clean case and no three positions in the pool suffice. For each possible pair $i<j$ of starting positions in sorted pool-index order, find all recipe pairs for which those two cutoffs give exactly the same answers. Each of these pairs imposes a set of allowable third positions, namely positions $k>j$ that separate it. Intersect these sets using bit operations. The [exhaustive checker](../../certificates/prime-birth/exclude_three_cutoffs.cpp) found an empty intersection for all 8,382,465 possible first two indices with a third still available. This covers all 11,444,858,880 triples. Any smaller successful fixed set could have been padded to a triple.

## Choosing the next question from the last answer

Maintain the set of recipes compatible with all replies. For each possible next cutoff and report, count how many recipes would remain compatible. Try the cutoff with the smallest worst such count. With exact observations this gives a tree of maximum depth three. Two do not suffice in this pool. Every possible first measurement leaves at least one group of 23 or more alternatives and no single column has more than eight distinct replies.

With error at most one, retain a recipe whenever its predicted offset is within one of the reported offset. Rounding a real reply to the nearest integer also preserves this guarantee. The greedy choice alone works in nine steps. For the last five levels, trying up to the three best cutoffs in order and searching for a successful continuation brings the maximum to eight. We check all possible integer answers, including overlapping error intervals. An independent traversal of the selected policy visits 7,106 distinct pairs of remaining state and depth allowance, representing 82,318 terminal reply sequences. Every terminal state contains exactly one recipe.

For example, with dictionary row 42 and repeated errors $+1,+1,-1$, the sizes of the candidate sets along the chosen path are
$$
 86\ \to\ 47\ \to\ 27\ \to\ 18\ \to\ 11\ \to\ 3\ \to\ 1.
$$

## What if we cannot design the schedule?

The table shows correct dictionary identifications out of $8\times86=688$ combinations, with ties counted as failures. For each horizon, eight draws each of scattered uniform and consecutive schedules are shared across the 86 cases. Each column is a prefix length. Gaussian noise has standard deviation one count. The repeated use of recipes and schedules precludes interpreting these as independent trials.

| Horizon | Schedule | Noise | 1 | 4 | 16 | 64 | 256 | 1,024 |
|---|---|---|---:|---:|---:|---:|---:|---:|
| $10^6$ | Scattered | None | 0 | 0 | 0 | 0 | 1 | 4 |
| | Consecutive | None | 0 | 0 | 0 | 0 | 4 | 14 |
| | Scattered | Gaussian | 0 | 0 | 0 | 0 | 1 | 3 |
| | Consecutive | Gaussian | 0 | 0 | 0 | 0 | 3 | 8 |
| $10^9$ | Scattered | None | 1 | 47 | 252 | 564 | 674 | 688 |
| | Consecutive | None | 1 | 2 | 4 | 13 | 60 | 157 |
| | Scattered | Gaussian | 1 | 18 | 121 | 390 | 601 | 677 |
| | Consecutive | Gaussian | 1 | 2 | 4 | 13 | 56 | 152 |
| $10^{12}$ | Scattered | None | 10 | 265 | 688 | 688 | 688 | 688 |
| | Consecutive | None | 1 | 2 | 8 | 51 | 102 | 233 |
| | Scattered | Gaussian | 8 | 67 | 395 | 687 | 688 | 688 |
| | Consecutive | Gaussian | 1 | 1 | 6 | 40 | 95 | 233 |
| $10^{16}$ | Scattered | None | 5 | 463 | 688 | 688 | 688 | 688 |
| | Consecutive | None | 5 | 12 | 30 | 122 | 196 | 291 |
| | Scattered | Gaussian | 4 | 109 | 556 | 688 | 688 | 688 |
| | Consecutive | Gaussian | 2 | 10 | 23 | 93 | 181 | 287 |

One lesson is easy to miss in an overall accuracy figure. At $10^6$ both strategies are poor. Even 1,024 scattered readings give only 4 successes without noise. Longer runs can allow the same number of observations to reveal much more. At $10^{12}$, 16 scattered clean readings succeeded in every tested case while 1,024 consecutive ones succeeded in 233. This concerns these candidates. See the [separate asymptotic sampling theorem](how-few-readings-can-work.md) for its assumptions.

## Reproduce

Use Python 3.10+, NumPy and a C++20 compiler. The [sampling program](../../certificates/prime-birth/few_readings.py) checks all prime and target certificates. The [decision tree program](../../certificates/prime-birth/reading_tree.py) can replay any dictionary row and cyclic error sequence. The full cross-check recalculates all 352,256 pool entries by a separate subset loop, including Python integers throughout. The C++ program is needed only to rule out three fixed readings.

```sh
cd certificates/prime-birth
python3 few_readings.py
work=$(mktemp -d)
python3 reading_tree.py --full-crosscheck --case 42 --errors 1 1 -1 --pool-file "$work/pool"
c++ -O3 -std=c++20 exclude_three_cutoffs.cpp -o "$work/exclude"
"$work/exclude" < "$work/pool"
```
