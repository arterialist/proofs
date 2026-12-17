# Networks that need higher moments

**17 December 2026 · Derivation and exact numerical checks for review.** This extends the [seven-node electrical example](distinguishing-two-electrical-networks.md). We construct finite pairs indistinguishable by every lower-order average of the specified local measurements. We also quantify how little information the first distinguishing order can give. The models are explicit and no physical test is claimed.

## 1. The 30-state example

Imagine three switches, each of which can be flipped or left alone. There are eight possible commands, including doing nothing. Combining commands means adding their three bits modulo two. Equivalently use the vector space $E=\mathbb F_2^3$. Here are two ways those same commands can move 30 states.

* System A has two stationary states and seven sets of four states. In each four-state set a different nonzero command acts trivially. The other movements are the translations of the four-element quotient by that command.
* System B has seven sets of two states and two sets of eight states. On the two-state sets each of the seven nonzero binary linear functions of the command decides whether to swap. On the eight-state sets all commands act by translation on the full space.

Each nonzero command leaves six states fixed on each side. Two distinct nonzero commands leave two states simultaneously fixed on both sides. Three independent commands leave **two** fixed states on A and **none** on B. This is a precise form of information hidden from pairwise tests. The [general lower-bound argument](how-many-joint-tests-are-necessary.md) gives 30 as the smallest possible size per side in the reversible command model.

## 2. A whole hierarchy

For $r\ge2$ use the [extremal sets](how-many-joint-tests-are-necessary.md#7-equality-and-examples) of size $n=B_r=\prod_{j=0}^{r-1}(1+2^j)$ for $E=\mathbb F_2^r$. Write $P_g$ for the permutation induced by $g$. For $k$ lists of coefficients $a_i(g)$ take $M_i=\sum_g a_i(g)P_g$ and consider
$$
 R_k=\frac1n\sum_v \prod_{i=1}^k(M_i)_{vv}
 =\frac1n\operatorname{tr}\!\left(\Pi_k\,(M_1\otimes\cdots\otimes M_k)\right),
 \qquad \Pi_k=\sum_v (e_v e_v^T)^{\otimes k}.
$$
This measurement compares the returns at the **same** state before averaging. Expand by linearity. The fixed-count difference for any proper subgroup is zero and the difference for the whole space is two. Therefore subtracting B from A gives the exact formula
$$
 \Delta R_k=\frac2n
 \sum_{\langle g_1,\ldots,g_k\rangle=E}\ \prod_{i=1}^k a_i(g_i).      \tag{1}
$$
It vanishes for every $k<r$. At $k=r$ the sum is over ordered bases.

The sets have identical spectra for all matched coefficients in a single $M_i$. The traces of every power agree because each product of permutations is another command. Newton's identities determine the characteristic polynomial. In fact the commuting involutions admit a simultaneous real eigenbasis and the multiplicity of character $\chi$ is $2^{-r}\sum_g\chi(g)\operatorname{tr}(P_g)$, identical on the two sides. The constant vector belongs to the common trivial character space, so an orthogonal intertwiner can be chosen to match constant vectors. It preserves the mean projection too.

### A passive network

Use the same floating center as in [the small circuit](what-a-pair-of-returns-reveals.md#3-what-one-local-pulse-reads). For nonnegative strengths let
$$
 L=\lambda(I-J_n/n)+\sum_{g\ne0} c_g(I-P_g).
$$
Here $J_n$ is all ones and $P_g$ is a symmetric permutation matrix. Every swap adds an ordinary undirected conductance. With $\lambda>0$ the network is connected. At time $t$ its return matrix is
$$
 e^{-tL}=(1-e^{-\lambda t})J_n/n+e^{-\lambda t}\sum_g \nu_t(g)P_g.
$$
The law $\nu_t$ adds independent random commands, taking each $g$ with probability $(1-e^{-2c_gt})/2$. This follows by exponentiating each commuting term. Thus at all positive times and all choices of weights the two systems have identical spectra and identical mean products of up to $r-1$ local returns. The center contribution is constant on the diagonal and all lower terms in its binomial expansion cancel. At order $r$ the difference is
$$
 \frac2n e^{-\sum_i\lambda_i t_i}
  \Pr\{g_1,\ldots,g_r\text{ form a basis of }E\},                   \tag{2}
$$
with independent $g_i$ from the corresponding $\nu_{t_i}$. It is positive if every law has full support, for example if the active commands generate $E$ at each measurement. A higher moment distinguishes the two although every trace of a power agrees.

A perfect real-valued reading at one state is not restricted to its first moment. For example one could raise the reading to any power before averaging. The order bound concerns specified joint averages. There is a separate operational interpretation with **binary** observations.

## 3. Binary return data and adaptive tests

Choose one hidden state uniformly. Each probe starts at that same state, applies a possibly randomized command and reports just whether the state was unchanged. In a passive trial this is a binary return event in the associated random walk, not an analog voltmeter reading. The coefficients and probe settings may be chosen from all previous answers. Conditional on the hidden state and settings, trials use fresh randomness. The hidden state itself is never identified. These rules are important.

For any particular binary transcript, freeze the settings along its branch. Its probability is the average of a product of diagonal success probabilities $p_i(v)$ or their complements $1-p_i(v)$. Consequently **every algorithm using fewer than $r$ such probes has identical transcript laws** on the two systems. This also applies to randomized algorithms by conditioning on the algorithm's seed. The conclusion allows arbitrary word commands but does not cover a sensor that reveals which state was reached.

For exactly $r$ probes, only the product of all $r$ success probabilities can differ. Its sign in that transcript is $(-1)^{\#\text{misses}}$. Define the total variation distance between distributions by half the sum of their absolute differences on all outcomes. For unrestricted command probes, (1) bounds the distance by
$$
 \mathrm{TV}\le\frac{2^r}{n}.
$$
A fixed list of basis commands attains this simultaneously on all transcripts. The optimal equal-prior accuracy is $(1+\mathrm{TV})/2$ by selecting the more likely system for each transcript. For the 30-state case this is $19/30$, about 63.3%. The best two-probe accuracy is 50%.

For passive probes the sharp supremum is lower. For a subspace $H\le E$,
$$
 \nu_t(H)=\frac{|H|}{|E|}\sum_{\chi|_H=1}\widehat\nu_t(\chi)
          \ \ge\frac{|H|}{|E|}.
$$
To check the identity expand the subspace indicator in the binary characters. Every transform value is nonnegative because it is a product of 1's and $e^{-2tc_g}$, and the trivial character gives one. After $j$ independent vectors the chance to escape their span is at most $1-2^{j-r}$. Thus, for every transcript, (2) bounds the absolute probability gap by $2\beta_r/n$, where
$$
 \beta_r=\prod_{i=1}^r(1-2^{-i}).
$$
Summing over the $2^r$ transcripts yields
$$
 \boxed{\displaystyle\sup_{\rm passive}\mathrm{TV}=\frac{2^r}{n}\beta_r.}
$$
The upper bound is approached by allowing the generating conductances times the observation times to grow while taking the center rate times time to zero. Then each $\nu_t$ tends to uniform and the center correction tends to zero. The supremum need not be attained by finite positive parameters. For 30 states this gives $7/80$, or about 54.4% optimal accuracy.

## 4. Measurement cost after the first distinction

Suppose each batch of $r$ probes starts at a fresh uniformly chosen state. Every conditional batch distance is at most $\delta$ as above, even if settings depend on earlier batches. Coupling equal histories optimally one batch at a time shows the full transcript distance after $b$ batches is at most $1-(1-\delta)^b\le b\delta$. Thus for a constant advantage the number of independent starts must be at least of order $n/2^r$ in this restricted protocol.

There is a different limit if the same hidden state can be retained indefinitely and deterministic word probes are allowed. Its stabilizer $H$ is a subspace. The system is determined by the parity of its codimension. Testing every nonzero vector determines $H$, so $2^r-1$ tests suffice for a guaranteed exact answer. **All are necessary in the worst case**. On the path where no nonzero vector tried belongs to $H$, the zero subspace and any unqueried one-dimensional subspace yield identical answers. They have opposite codimension parity and both occur. This bound is for certainty, for every possible hidden state.

## 5. Finite verification

The [constructor](../../certificates/prime-birth/hidden_rotation_orders.py) explicitly builds both permutation actions for orders two through six. It checks every subspace fixed count, every binary transcript difference for a basis, and the mean powers of the local response at $t=\log 2$, $\lambda=1$ and unit couplings for the $r$ standard basis commands. The laws of the individual bits of $\nu_t$ have weights $5/8$ and $3/8$. Clearing denominators lets the moment calculations use integers only. For $r\le4$ it additionally enumerates every candidate ordered basis and checks (2) by a second route.

| Order | States per network | First nonzero difference of mean powers | Optimal command TV | Passive TV supremum |
|---:|---:|---:|---:|---:|
| 2 | 6 | 0.0201416 | $2/3$ | $1/4$ |
| 3 | 30 | 0.00166666 | $4/15$ | $7/80$ |
| 4 | 270 | $8.74\times10^{-5}$ | $8/135$ | $7/384$ |
| 5 | 4,590 | $2.60\times10^{-6}$ | $16/2295$ | $217/104448$ |
| 6 | 151,470 | $4.13\times10^{-8}$ | $32/75735$ | $1519/12255232$ |

The [exact checks and numerical summaries](../../certificates/prime-birth/hidden_rotation_orders.csv) concern deliberately constructed networks. The 6-state pair and the 7-state electrical example differ by one additional common singleton before connecting the center. There is no general claim that natural systems exhibit these exact cancellations.

From `certificates/prime-birth` with Python 3.10 or later and no extra dependencies, run

```sh
python3 check_joint_fixed_bound.py > /tmp/groups.csv
diff -u joint_fixed_groups.csv /tmp/groups.csv
python3 hidden_rotation_orders.py > /tmp/orders.csv
diff -u hidden_rotation_orders.csv /tmp/orders.csv
```
