# How many backup signals are enough?

**17 December 2026 · Follow-up.** We have seen the [pair experiment](integer-readings-design.md) results. At 1,048,576 observations all 16 lists survived interference on individual frequencies with the pair rule, and none survived the additional five canceled pair lines. Testing a third order was motivated by that failure. This specification precedes calculating third-order results. There is no fitting of model parameters.

Retain the same 15 candidates, line estimator, threshold $1/(8\pi)$, labels, and the largest sample size. Repeat the original 16 lists and test a fresh group of 16 lists using permutation seed 314159 and error seed 1414213. Use three signal conditions on each list.

* The clean data.
* The last condition of the pair design, with targeted line cancellations and additions including damage to five pair signals. Reuse its normal noise vector with standard deviation 2.
* Add to that last condition cancellations of five genuine triple frequencies. In permutation order let the seven replacements be A, B, C, D, E, F, G. Cancel ABC, ABD, ABE, ABF, ABG using the same sinusoid prescription. This makes eleven cancellations involving A in total. The line injected at a kept prime is still present.

Use a hard positive replacement decision for each product of one, two or three distinct candidates, with the same sign and threshold as for a single. Choose the unique replacement set with minimum Hamming distance from those decisions among **all** subsets of the candidates. A candidate set predicts a hit exactly on its nonempty subsets of size at most three. The reader does not know how many primes are replaced. A tie means abstaining on the whole list. Compare to the original pair rule and to the same closest-set decoder restricted to singles and pairs.

For the two new readers call a prime deleted if the old negative-sign deletion signal at its square times $q$ is present for more than half of the decoded replacements $q$. A double positive is a conflict as in the earlier test. No interference is intentionally directed at those product deletion signals. Report the number of fully correct lists, the number of correct candidate decisions and ties, separately for old and new permutations. Also report the range of the numbers of wrong hard decisions among all singles, pairs and triples, including any incidental interference or finite-record errors. A Hamming error bound applies to those decisions, not automatically to adding a specified number of waves to a finite record.
