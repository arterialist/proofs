# Reading hidden replacements from one noisy record

**17 December 2026.** Design for a synthetic stress test, fixed before scoring. No real sensor is modeled. The proof concerns an infinite family. Here use finite edits with exact integer counts as ground truth. Test whether product frequencies improve on the single frequencies in a finite record. The experiment does not assume the theoretical asymptotic error or noise bounds already hold at these sizes.

Use the first 15 primes. For each of 16 permutations, the first 7 primes are replaced by square roots, the next is deleted and the other 7 are kept. NumPy default_rng, seed 271828, choose all permutations first. All primes beyond the list stay ordinary. The reader knows the candidate list and that the product of the ordinary survival fractions is at least 1/2. It does not get the permutation or the number of changed primes. Use the prefixes of lengths 4096, 65536 and 1048576 from each record of cumulative counts at 1, 2, 3, … .

Subtract a line through zero whose total over the measured positions equals the total of the readings. For a positive integer $w>1$, let $A(w)$ be the complex mean of the residual times $\exp(-2\pi i n/\sqrt w)$ at the whole-number index $n$. Use threshold $\tau=1/(8\pi)$ throughout.

* Baseline. Call $p$ replaced if $-\Im A(p)>\tau$. Call it deleted if $|A(p^2)|>\tau$.
* Product evidence. Set $k$ to the number of positive replacement detections by the first baseline rule. Call $p$ replaced if more than $k/2$ other candidates $q$ have $-\Im A(pq)>\tau$. Call it deleted if more than $k/2$ candidates $q$ have $\Im A(p^2q)>\tau$, allowing $q=p$. No conditioning on the individual detection of $q$.

For each method, a double positive is a conflict counted as incorrect, and a double negative means kept. Report correct decisions out of 240, whole lists right out of 16, and conflicts. The two candidate frequencies $1/p$ and $1/\sqrt p$ in the baseline are its only probes per prime. The second method uses additional computation on the same record.

Use the following conditions and share the same random vector within each list. Seed 1618033 for independent standard normal readings, one vector per list.

1. Exact data.
2. Gaussian errors of standard deviation 1.
3. Gaussian errors of standard deviation 8.
4. Standard deviation 2 plus coherent interference aimed at the baseline. Cancel the predicted positive-frequency coefficient at the first replacement and at the deletion. Add the predicted replacement signal at the first kept prime and the predicted deletion signal at the second kept prime.
5. The preceding case with additional coherent interference canceling the predicted product lines between the first replacement and the next five replacements. This deliberately concentrates errors in one row of the larger table.

A canceled or added complex coefficient means subtract or add the corresponding real sinusoid, counting the Nyquist component just once. These stress tests are designed using the true labels to create structured errors. The decoder is the same in all conditions. The last case tests the limit of a finite vote. No training, adjustment after seeing the results or claims of independent trials are intended. Check accelerated Fourier evaluation against direct sums and the product counts against an independent integer formula.
