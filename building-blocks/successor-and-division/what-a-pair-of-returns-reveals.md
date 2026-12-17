# What a pair of returns reveals

**17 December 2026 · Proposed mathematical argument for review.** The starting point is a pair of [crystal-cell counts](when-two-crystals-differ-by-one.md). It leads to finite networks with identical decay rates, even as parameters change together. A different measurement reveals an arithmetic difference exactly. [Seven-node simulation](distinguishing-two-electrical-networks.md) · [Measurement error bound](a-voltage-error-bound.md)

This uses a classical idea. The point and line actions of the seven-point projective plane also occur in [Buser, Conway, Doyle and Semmler, *Some planar isospectral domains*, page 8](https://arxiv.org/pdf/1005.1839#page=8). Here the states of our networks are choices of a sublattice. The construction is a mathematical model, with no claim that the heat or electrical spectrum of a bulk crystal is given by these matrices. No novelty claim.

## 1. Why even a family of spectra can agree

Let $m$ be odd and positive. Use as vertices all **oriented** index $2m$ sublattices of the face-centered or body-centered cubic parent. These are the two sets $X_F,X_B$ of equal size $N$. The 24 cube rotations act on each set. Write $P_g$ for the permutation matrix of rotation $g$. Any one rotation fixes the same number of states in each set.

There is more. There is a single real orthogonal matrix $U$ carrying the constant vector to itself with
$$
 U P_g^B = P_g^F U \qquad\text{for every rotation }g.                \tag{1}
$$
To construct it, split the choices into an index-two part and an identical odd-index part as in [the counting argument](when-two-crystals-differ-by-one.md#split-off-the-factor-two). At two the two actions are those on nonzero vectors in a binary three-space and on nonzero linear forms on the same space, by the perfect pairing of the two parent lattices. Equivalently these are the points and lines of the Fano plane. Let $A$ be their $7\times7$ incidence matrix, with a one when the form evaluates to zero on the vector. Rows are indexed by the F side. Evaluation is rotation invariant, so $A$ intertwines the two actions.

Every point belongs to three lines and two different points lie on exactly one common line. Thus $A^TA=2I+J$ with $J$ the all-ones matrix. On the constant direction $A$ acts by 3. On the perpendicular space $A/\sqrt2$ is an isometry. This proves (1) with
$$
 U=\left(\frac{J}{7}+\frac{A-3J/7}{\sqrt2}\right)\otimes I_m,
$$
where $I_m$ is the identity on the common **set of index $m$ choices**, whose size is generally different from $m$. The tensor product here simply repeats the same seven-by-seven matrix for every odd choice.

Consequently any combination $\sum_g c_g P_g$ with the same coefficients on both sides has the same spectrum, as do arbitrary products of such matrices. Adding a multiple of the mean projection $J_N/N$ also preserves (1). The transformation $U$ mixes vertices. It cannot be replaced by a relabeling, as the following experiment shows.

## 2. The additional observable

For a state $v$ let $x_v,y_v,z_v$ be the indicators that the half-turns $X,Y,Z$ about the three Cartesian axes fix it. These are the diagonal entries of $P_X,P_Y,P_Z$. Two of those rotations generate the third. Hence pointwise
$$
 x_v y_v=y_v z_v=z_v x_v=q_v
$$
is the indicator that all three fix the state. Each single sum agrees across networks, but
$$
 \boxed{\displaystyle
 \sum_{v\in X_F}q_v-\sum_{v\in X_B}q_v=2\,\tau_3(m).}                \tag{2}
$$
Indeed the index-two parts have three and one simultaneous fixed choices respectively and the odd part has $\tau_3(m)$, the number of ordered triples of product $m$. See [the direct proof](when-two-crystals-differ-by-one.md#which-odd-choices-survive-those-rotations).

This is a concrete reason to use a tensor. Write $\Pi=\sum_v(e_v\otimes e_v)(e_v\otimes e_v)^T$. Then
$$
 \sum_v q_v=\operatorname{tr}\!\left(\Pi(P_X\otimes P_Y)\right).
$$
The projection $\Pi$ insists that both tests refer to the **same** state. Replacing it by the identity gives just the product of the two individual traces. Multiplying $P_XP_Y$ instead gives the third rotation and loses the distinction again. The choice of what is compared matters as much as the number of dimensions.

## 3. What one local pulse reads

Use identical unit capacitors at all vertices and one unit conductance per vertex to a common floating center with no capacitance. Each swap of the involution $X$ adds one undirected unit conductance between the swapped states. Repeat for $Y$, retaining parallel connections. Current balance eliminates the center by replacing its voltage with the mean. In units of the nominal resistance times the capacitance, free decay obeys $\dot u=-Lu$ with
$$
 L=(I-J_N/N)+(I-P_X)+(I-P_Y).
$$
This is also the generator with reversed sign of a continuous-time random walk. All decay rates agree by (1), even replacing the last two coefficients by arbitrary matched positive weights. A local reading $r_v(t)=(e^{-tL})_{vv}$ means setting only capacitor $v$ to one volt initially and reading that same node a time $t$ later. In probability language this is a return probability.

The three summands commute. For either involution $P$ we have $e^{-t(I-P)}=aI+bP$ with $a=(1+e^{-2t})/2$, $b=(1-e^{-2t})/2$. Consequently
$$
 r_v(t)=\frac{1-e^{-t}}{N}
       +e^{-t}\left[a^2+ab(x_v+y_v)+b^2 z_v\right].                \tag{3}
$$
The mean over $v$ agrees. In the mean of the squares every constant and single-indicator term still agrees. Only the three cross terms can differ. Subtracting B from F gives
$$
 \frac1N\left(\sum_F r_v(t)^2-\sum_B r_v(t)^2\right)
 =\frac{2\tau_3(m)}N\,e^{-2t}(2a^2 b^2+4ab^3).                     \tag{4}
$$
At $t=\log 2$ this is $1980\,\tau_3(m)/(128^2 N)$. Thus even the **mean squared return** can distinguish two networks with identical decay rates. It sees how individual modes are distributed over the labeled states. Measuring a trace of the squared evolution would only give the mean return at twice the time.

For $m>1$ odd, the right side after removing the known multiplier is three exactly when $m$ is prime. This does not suggest building a network to identify primes. It takes $7\sum_{abc=m}a^2b$ vertices, and the signal in the average falls rapidly with size. With common-scale copies excluded, replace $N$ by the restricted size and $\tau_3(m)$ by the number of triples of greatest common divisor one, because the even and odd decomposition respects every odd common scale. These primitive triple counts are exactly the coefficients of [the RH measurement](when-two-crystals-differ-by-one.md#4-the-connection-to-rh).

## 4. The seven-node case

Put $m=1$. Then both networks have $N=7$ and each single rotation fixes three vertices. In F all three fixed sets coincide. There are three singletons and one orbit of four under $X,Y$. The two swaps on this orbit give a square. In B there is one common fixed point, then three pairs of vertices, one pair fixed by each of $X,Y,Z$ separately. On the pair fixed by $Z$ the other two rotations swap the same pair, so the network has two conductances in parallel there.

The dimensions for joint eigenvalue signs $(+,+),(+,-),(-,+),(-,-)$ of $P_X,P_Y$ are $4,1,1,1$ by taking traces of $(I\pm P_X)(I\pm P_Y)/4$. The first space contains the constant vector. The rates are therefore $0,1,1,1,3,3,5$. At $t=\log 2$ equation (3) gives
$$
 r_v=1/14+\big(25+15(x_v+y_v)+9z_v\big)/128.
$$
One arbitrary node can be ambiguous. A singleton is present in both networks and has identical return for **all** times. Two distinct nodes always suffice in the stated pair of designs because B has only one singleton and F has no middle reading. See the [simulation and decision rule](distinguishing-two-electrical-networks.md) for numerical values and the [perturbation argument](a-voltage-error-bound.md) for what happens to the separation away from ideal conditions.
