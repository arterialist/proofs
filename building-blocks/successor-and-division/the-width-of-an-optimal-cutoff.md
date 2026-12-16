# The width of an optimal cutoff

**17 December 2026 · Exact calculation and test on 17,898 pulsar candidate observations.** This grew out of [a question about bias in optimized counts](four-design-costs-and-the-prime-count.md). The formula here requires neither RH nor a noise model. No priority claim or independent review.

## 1. A concrete use

A telescope produces a number for each candidate. A simple rule accepts candidates above a cutoff. Set the cutoff on labeled examples to minimize mistakes. How many would it get wrong if **each example in turn had to be classified without seeing its own label or using it to set the cutoff**?

One approach removes each row, fits the cutoff from scratch on the rest and tests the omitted row. For this rule a much smaller computation gives exactly the same totals. With equal error costs, sort the scores once and sweep from left to right. At each cut, count how many mistakes it would make. Remember the best cost and the first and last positions that are best or within one mistake of best. Those numbers suffice even if the path between the extremes is bumpy.

[The accompanying experiment](../../certificates/prime-birth/pulse-cutoff-protocol.md) uses eight fixed measurements of real pulsar candidates and two cost ratios. The shortcut got **all 64 error totals** right when compared with literally refitting, including all score ties. Its purpose is faster checking of a rule. It does not make the rule itself more accurate.

## 2. Exact answer from two widths

Suppose the scores are sorted from low to high with binary labels 0 and 1. A cut after $j$ rows predicts 0 on the first $j$ and 1 thereafter. A tie group must stay together. Include the two constant predictions. A new point in the gap between the last rejected and the first accepted score can be classified either way. We allow both extreme threshold conventions, including strict and weak cuts at a score.

The **left policy** selects the smallest minimizing cut, accepting everything strictly above its last rejected score. With none rejected, accept all. The **right policy** selects the largest minimizing cut, accepting from its first accepted score onwards. With none accepted, reject all. These are the pointwise most and least positive rules among the minimizers. We give both policies' totals and use their mean when one score is needed. The mean equals the expected cost of a fair random choice between them.

Let $T$ be the lowest number of errors. Let $l_j,r_j$ be the first and last cut positions with cost at most $T+j$ and put $W_j=r_j-l_j$. The width counts rows that **some** two allowed cuts classify differently. Write
$$
 d={\bf1}_{l_1<l_0}+{\bf1}_{r_1>r_0}.
$$

**Claim.** With $n\ge1$ and unit error costs the average leave-one-out error rate of the two policies is exactly
$$
 \boxed{\frac{T}{n}+\frac{W_0+W_1+d}{4n}.} \tag{1}
$$

For example take the ordered labels $0,1,0,1$ with distinct scores. The error counts are $2,1,2,1,2$. The best training rate is one fourth. The two winning cuts disagree on two rows. Within one mistake of best the width reaches four, expanding on both sides. Formula (1) gives three fourths. This large change costs just a few integer operations to detect.

## 3. Proof including unequal costs

Fix penalties $a,b>0$ for a false positive and false negative respectively. Let $T$ now be the minimum **total weighted cost**, and $P(c)$ and $Q(c)$ the numbers of false positives and false negatives at cut $c$. Put
$$
 P_{\le u}=\max_{C(c)\le T+u} P(c),\qquad
 Q_{\le u}=\max_{C(c)\le T+u} Q(c),\qquad C(c)=aP(c)+bQ(c).
$$
Use $<$ for a strict inequality at the upper endpoint. These are four simple counters in a second pass after finding $T$.

| Policy | Total false positives on omitted rows | Total false negatives on omitted rows |
| --- | ---: | ---: |
| Left | $P_{\le a}$ | $Q_{< b}$ |
| Right | $P_{<a}$ | $Q_{\le b}$ |

To see why, fix an omitted point with mistake cost $w$. Among all the rules, split the cuts into those correct and those wrong at this point. Deleting the point leaves the cost of the first group unchanged and lowers every cost of the second group by $w$. A wrong cut can now be optimal exactly when the best such cut originally cost at most $T+w$. Every new optimum is wrong exactly when that original cost was **strictly** less than $T+w$. This includes the case that an original optimum already made the mistake.

The left policy errs on a negative point whenever some new optimum does. It errs on a positive point only when all do. The right policy reverses the two quantifiers. For each error type the mistakes in a collection of cuts form nested sets. The number made by at least one cut is therefore the largest count among them, giving the table. The argument treats thresholds as rules on the whole line, so removing a score that occurs only once does not restrict the newly available gap.

With unit costs, the union of the mistakes of the best cuts has size $T+W_0/2$. Indeed the two extreme cuts make equally many mistakes and differ on exactly $W_0$ rows. On extending either end to the one-extra-error limit by $v>0$ rows, the new extreme costs exactly $T+1$. The number of newly wrong rows is $(v+1)/2$ since the number newly wrong minus the number newly right is 1. They count with weight one half on averaging the policies. Summing over both ends gives (1), including when an end cannot be extended.

**Limit of the guarantee.** Scores, direction and penalties must be fixed independently of each refit. An algorithm that chooses among different features after deletion has a different set of minimizers. A threshold chosen at the midpoint of a numerical gap also has its own rule for unseen values. The two policies in this note must be used for exact agreement.

## 4. Keeping only seven integers

For unit costs use the prefix walk with $+1$ at a positive label and $-1$ at a negative label. Evaluate only between groups of distinct scores. Add the total number of negatives to get the errors at a cut. Keep seven integers for any consecutive block of whole score groups.

* Its length, its final walk value and the minimum of its prefixes including the empty prefix.
* The first and last prefix positions within 0 of the minimum, and the first and last within 1 of it.

To concatenate blocks $A,B$, shift the values in $B$ by the final value of $A$ and its positions by the length of $A$. Take the lesser of the two now comparable minima. For each allowance 0 or 1 above it, a block has either no eligible prefix, or an allowance of 0 or 1 relative to its own minimum. Thus the records give the earliest and latest eligible positions of the joined block. They also give its length and final value by addition. Since these operations recover the exact record, any parenthesization gives the same result. The number of negatives follows from the length and final value.

A stream already sorted by score needs constant additional storage and one sweep. A balanced tree of score groups can maintain these records after an insertion or deletion by updating the changed leaf and its ancestors, in $O(\log m)$ record operations for $m$ distinct scores. The tree itself uses $O(m)$ records. The [reference implementation](../../certificates/prime-birth/threshold_replay.py) includes the merge and tests different splits. It uses sorting for unsorted input. For general positive costs the two-sweep version in §3 suffices. Only sums, comparisons, and for the reported rate a division, are needed.


## 5. The radio observations

The measurements are from [R. Lyon, HTRU2, UCI, 2015](https://doi.org/10.24432/C5DK6R), described by [Lyon, Stappers, Cooper, Brooke and Knowles, 2016](https://academic.oup.com/mnras/article/459/1/1104/2608953). The High Time Resolution Universe collaboration collected the original data at Parkes Observatory. The catalogue includes 1,639 positive candidate observations and 16,259 labeled as interference or noise. The measurements summarize a repeating radio pulse and a curve relating dispersion to signal strength. The examples need not represent distinct sources.

We [fixed the protocol and code](https://github.com/arterialist/proofs/commit/af8d36ca06f7d3916ae17602ca00135ee4d0bedb) before scoring. The pinned archive uses carriage returns without line feeds. [An input fix](https://github.com/arterialist/proofs/commit/6c6cc2e3c98e8c983d45a269485da6cdd353317c) normalized them before either reader could use the data. We tested each of eight columns as a single fixed score at false-alarm cost 1 and missed-positive costs 1 and 10. Directions and costs are illustrative, with no optimization over the resulting scores.

The [C++ program](../../certificates/prime-birth/direct_cutoffs.cpp) reuses each sorted list and directly deletes and refits for all 17,898 rows in each task. It checks the totals against a second implementation of the two-sweep method. The [Python comparison](../../certificates/prime-birth/pulse_cutoffs.py) also tests the formula and, when costs are equal, the mergeable records. Every one of the 16 tasks agreed on the four error totals. The [small exhaustive calculation](../../certificates/prime-birth/threshold_replay.py) separately checks 43,688 cases through seven observations against literal removal including tie groups.

| Column | Miss cost | Left false alarms | Left misses | Right false alarms | Right misses |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 1 | 95 | 513 | 87 | 514 |
| 1 | 10 | 782 | 302 | 781 | 302 |
| 3 | 1 | 110 | 289 | 109 | 318 |
| 3 | 10 | 610 | 181 | 609 | 181 |
| 5 | 1 | 1 | 1,639 | 0 | 1,639 |
| 5 | 10 | 2,289 | 248 | 2,289 | 248 |

The fifth column illustrates why a low error rate can be misleading. With unit costs one policy misses **every positive** while getting over 90% of the labels right. Exact validation can expose such a failure even when it cannot repair it.

On the test machine the sum of C++ computation times over the 16 tasks was about **5.68 seconds** for direct refitting and **0.35 milliseconds** for the two sweeps. This excludes sorting, file access, Python comparisons and producing the original measurements. The fast path was averaged over 64 evaluations per task. On $m$ distinct input scores its work is linear in $m$ after sorting, compared with $nm$ group visits in this direct implementation. These timings are an illustration on one system. They give no comparison against every other optimized method or a telescope's end-to-end processing time.

## 6. Can the bias correction help here too?

The [separate mathematical argument](why-one-extra-error-can-triple-the-ambiguity.md) predicts that for suitable smooth populations, training error at the fitted cutoff lies below the best population error by $A n^{-2/3}$ to leading order **in expectation**. On a fresh draw the fitted cutoff's expected error lies above it by $(A/3)n^{-2/3}$. This suggests that if $D$ is training loss minus the average of training losses fitted on random halves, then one can estimate fresh-draw loss by adding
$$
 \frac{4}{3(2^{2/3}-1)}D
$$
to training loss. This uses the same Brownian minimum as the correction in the clock experiment. We also compared the simpler correction $2D$, appropriate to a different, smooth quadratic estimation model, and the exact leave-one-out score. The latter fits on one fewer row.

We treated the catalogue as a **discrete population** and drew training rows with replacement. Its features have ties and the catalogue does not satisfy the asymptotic smoothness assumptions. The question is how the estimates transfer anyway. We measured the true cost of each trained threshold on a fresh draw by averaging over the entire known population, including the gaps between training scores. Costs are divided by the mean class weight in the population. We used 1,024 samples at each of three sizes for each task, with shared draws. The [protocol](../../certificates/prime-birth/pulse-cutoff-protocol.md) specifies the paired half-samples and the zero-mean adjustment used only when scoring average bias.

| Estimate | Mean absolute bias over 48 cells | Root mean squared error on individual fits |
| --- | ---: | ---: |
| Training score | .018467 | .037168 |
| Add $2D$ | .006440 | **.034853** |
| Brownian correction | .004836 | .035313 |
| Exact leave-one-out | **.000411** | .035904 |

The lowest average bias comes from the leave-one-out calculation. The slight advantage on individual estimates in this experiment went to the simpler half-sample correction. This illustrates why knowing the expected bias of an optimizer does not promise that subtracting it wins on a single noisy sample. [The per-cell results](../../certificates/prime-birth/pulse-cutoff-comparison.csv) include Monte Carlo uncertainties. The shared draws make the results dependent.

For [all sixteen error comparisons](../../certificates/prime-birth/pulse-cutoff-counts.csv) and [reproduction instructions](../../certificates/prime-birth/pulse-cutoff-protocol.md), the source remains the UCI archive. There was no test on a different observatory or on new sky locations. No new astronomical sources were identified. The direct practical result is a small exact validation algorithm for a specified threshold rule.
