# How many joint tests are necessary?

**17 December 2026 · Proposed sharp bound for review.** A consequence of the [two crystal symmetries](when-two-crystals-differ-by-one.md) suggests a general measurement problem. We give an argument for arbitrary finite groups, including a lower bound on the sum of absolute subgroup Möbius coefficients. The nonsolvable case uses deep published group theory. The [network examples](networks-that-need-higher-moments.md) use only elementary binary vector spaces. No independent review, formal verification or priority claim.

## 1. The question

Take two systems with $n$ states each. A command rearranges the states reversibly. Commands can be composed and reversed, and the same command names are used on both systems. A single test counts how many states a command leaves unchanged. A joint test counts how many states are left unchanged by **every** command in a specified list.

Suppose all single counts agree. Can pairs still reveal a difference? Yes, already on six states. Suppose all pair counts agree too. How large must the systems be to hide a difference until triples?

| Smallest number of simultaneous tests revealing a difference | Minimum proposed size of **each** system |
|---:|---:|
| 2 | 6 |
| 3 | 30 |
| 4 | 270 |
| 5 | 4,590 |
| 6 | 151,470 |

This assumes access to every word in the commands, counted as one operation regardless of word length. The bound concerns the **number of outcomes compared on the same state**, with the resulting counts known exactly. It does not bound the number of lists one must search, the length of those words or the number of noisy observations needed to estimate a count. Observing the identity of each state or selecting arbitrary subsets would give different information.

## 2. Statement

Let $G$ be finite, with two finite $G$-sets $X,Y$ of size $n$. The two systems need not be transitive. Even if commands were originally specified differently, we can use the joint image of their words in $\mathrm{Sym}(X)\times\mathrm{Sym}(Y)$. For a subgroup $H$ let $X^H$ be the fixed set and define $\Delta(H)=|X^H|-|Y^H|$. Write $d(H)$ for its minimum number of generators. A joint test on $g_1,\ldots,g_k$ measures the fixed count of the subgroup they generate.

If all subgroup counts agree then the actions are isomorphic. Indeed descending subtraction of strict supergroup counts gives the number of states with each exact stabilizer, determining the multiplicity of every transitive orbit $G/H$ by orbit-stabilizer. Thus when the actions are not isomorphic,
$$
 r=\min_{\Delta(H)\ne0} d(H)
$$
is finite. For $r\ge2$ we claim the sharp bound
$$
 \boxed{\displaystyle n\ \ge\ B_r=\prod_{i=0}^{r-1}(1+2^i).}        \tag{1}
$$
There are examples of equality for every $r\ge2$. In every equality case, after restricting the commands to a suitable subgroup and passing to its effective action, the two systems are the binary vector space examples below, up to exchanging sides. On the full original group there could be more commands.

The tools are classical. For related questions see [Webster on linearly equivalent sets](https://arxiv.org/abs/math/0610205), [Bouc on marks and Möbius inversion in the Burnside ring](https://lamfa.u-picardie.fr/bouc/burnamscorr.pdf), and [Dalla Volta and Lucchini on groups requiring more generators than their proper quotients](https://doi.org/10.1017/S1446788700001312). In the single-operation case equality of fixed counts is equality of the permutation characters. We need all lists of shorter length, which can probe beyond cyclic subgroups.

## 3. The reduction to a subgroup sum

Write $\mu(H,K)$ for the Möbius function of the subgroup lattice, so $\mu(K,K)=1$ and $\sum_{H\le L\le K}\mu(L,K)=0$ when $H<K$. Set
$$
 M(K)=\sum_{H\le K}|\mu(H,K)|.
$$
The sum is over individual subgroups, without identifying conjugates. Choose an inclusion-minimal $K\le G$ with $\Delta(K)=D\ne0$. Every proper subgroup of $K$ has zero difference. On restricting to $K$, the difference in numbers of states with exact stabilizer $H$ is therefore $D\mu(H,K)$ by ordinary Möbius inversion. Taking absolute values gives
$$
 2n\ge |D| M(K).                                                   \tag{2}
$$
If $K$ has a quotient of prime order $p$, its kernel $H$ is maximal normal of index $p$ and $\mu(H,K)=-1$. States with this exact stabilizer occur in whole orbits of size $p$, hence $p\mid D$. In particular $|D|\ge2$ unless $K$ is perfect, meaning it equals its own commutator subgroup.

The estimates we will prove for every finite group $K$ are
$$
 M(K)\ge B_{d(K)},\qquad
 M(K)>2B_{d(K)}\quad\text{if $K$ is nontrivial and perfect}.          \tag{3}
$$
Take $B_0=1$. For $d(K)\ge2$ equality in the first estimate holds exactly for groups of order a power of two. Since $d(K)\ge r$, (2) and (3) give (1).

## 4. Quotients and the first two generator counts

For a quotient $J=K/W$, $M(J)\le M(K)$ since the intervals above subgroups containing $W$ are unchanged. Equality forces $W$ into every maximal subgroup of $K$ because each omitted maximal subgroup alone would contribute one. In proving (3) take a quotient $J$ of smallest order with $d(J)=d(K)=d$. Every further proper quotient has fewer generators. A quotient of a perfect group is perfect.

For $d=0$ the group is trivial. A nontrivial cyclic group has at least one maximal subgroup so $M\ge2$. For $d=2$ every element lies in a maximal subgroup. Two proper subgroups cannot cover a group, so there are at least three maximals. Since $\sum_H\mu(H,K)=0$ and each maximal has weight $-1$, $M$ is at least twice their number, giving $M\ge6$.

If a nontrivial finite group is perfect, every maximal subgroup has index at least five. Otherwise the associated nontrivial coset action would give a nontrivial perfect subgroup of the solvable group $S_4$. No maximal is normal, so each conjugacy class of maximals has at least five members. Conjugates of just one proper subgroup cannot cover a finite group. For example the union of the $q$ conjugates of a self-normalizing subgroup of index $q$ has size at most $1+q(|K|/q-1)<|K|$. Thus at least ten maximal subgroups are needed. This gives $M\ge20>2B_2$ in the perfect two-generator case.

For equality with $d=2$ there are just three maximals. A group covered by three proper subgroups has a Klein four quotient. To see this, each subgroup has elements outside the other two, since otherwise it would itself be a union of two proper subgroups. The intersection of any two lies in the third by multiplying a putative exception by an element unique to the third. Call their common intersection $W$. For elements $x,y$ in the first subgroup outside $W$, choose $z$ unique to the second. Both $xz$ and $yz$ must lie in the third, so $xy^{-1}\in W$. Hence $W$ has index two in each, is normal in all three and has index four in the group. The quotient has three order-two subgroups. For our minimal quotient $J$ this forces $J=C_2^2$, as passing to this quotient retains the generator count.

## 5. A quotient with an abelian minimal normal subgroup

Proceed by induction on $d\ge3$. Suppose $J$ has an abelian minimal nontrivial normal subgroup $A$. For $H=J/A$ one has $d(H)=d-1$. Indeed, a generating tuple of $H$ can be lifted and supplemented by one nonidentity element of $A$. Its conjugates by the lifts generate $A$ by minimality, since conjugation on $A$ factors through $H$. The reverse inequality uses the minimal choice of $J$.

Fix a generating $(d-1)$-tuple of $H$. Each of its $|A|^{d-1}$ lifts generates a proper subgroup $C$ projecting onto $H$. Its intersection with $A$ is normal in $J=CA$ since $A$ is abelian and $C$ normalizes the intersection. Thus $C\cap A=1$ and $C$ is a complement. Each complement accounts for exactly one such lift, so there are $c=|A|^{d-1}$ complements.

In this case one has the exact formula
$$
 M(J)=(1+c) M(H).                                                   \tag{4}
$$
For completeness, if $U\le J$ and $UA>U$, then
$$
 \sum_{U\le R\le J,\ RA=J}\mu(U,R)=0 .
$$
Indeed group the terms by $RA$. The sum of the groups with $RA\le V$ is zero for every $V\ge UA$, since it is $\sum_{U\le R\le V}\mu(U,R)$ and $V>U$. Inverting gives the assertion. Besides $J$ itself, all supplements of $A$ are complements by the preceding intersection argument. Consequently
$$
 \mu(U,J)=-\sum_{\substack{C\ge U\\C\text{ complement}}}\mu(U,C).
$$
Each summand equals $\mu(UA/A,H)$ by the projection isomorphism on $C$. There is no cancellation in taking absolute values. Sum over $U$ and interchange the two finite sums. Each complement contributes $M(H)$ and the subgroups containing $A$ contribute another $M(H)$. This proves (4).

It follows that $M(J)\ge(1+|A|^{d-1}) B_{d-1}\ge B_d$. If $J$ is perfect, then $|A|\ge4$. Otherwise the conjugation action on $A$ has abelian image and is trivial, making $J$ a direct product with a nontrivial abelian factor since a complement exists. For $d\ge3$ the factor $1+4^{d-1}$ is strictly larger than $2(1+2^{d-1})$.

For equality $M(J)=B_d$, we must have $|A|=2$ and $J=C_2\times H$. The complements are graphs of homomorphisms $H\to C_2$, so there are $2^{d-1}$ such homomorphisms. A basis of this vector space gives a surjection onto $C_2^{d-1}$, since a proper image would give a nonzero vanishing linear combination. Thus $J$ maps onto $C_2^d$. The minimality of $J$ forces equality with this elementary abelian group.

## 6. The nonabelian case

This section is the only part of the lower bound requiring the structure theory of finite simple groups. It can be omitted if all groups considered are solvable, since then every nontrivial minimal normal subgroup is abelian.

Assume $d\ge3$ and $J$ has no nontrivial abelian minimal normal subgroup. Put $b=d-1\ge2$. We use [Dalla Volta and Lucchini, Theorems 1.4 and 2.7](https://doi.org/10.1017/S1446788700001312). Our $J$ needs more than $b$ generators, but each proper quotient needs at most $b$. Their results give
$$
 J\cong L_k=\{(l_1,\ldots,l_k)\in L^k:
               l_1 A=\cdots=l_k A\},\qquad
 k=1+\frac{P_{L,A}(b)|A|^b}{|\Gamma|}.                              \tag{5}
$$
Here $L$ has a unique minimal nontrivial normal subgroup $A$, a direct power $S^t$ of a nonabelian finite simple group. The abelian alternative would supply an abelian normal subgroup of $J$. The group $\Gamma$ consists of the automorphisms of $L$ inducing the identity on $L/A$, and $P_{L,A}(b)$ is the probability that a uniform $b$-tuple of $L$ generates $L$ given that it generates the quotient. In this description $k\ge2$ and $d(L)\le b$, since $L$ is a proper quotient. See also [Sater, Propositions 2.7–2.8](https://arxiv.org/pdf/2608.12432#page=4) for this normalization. By [Detomi and Lucchini](https://doi.org/10.1112/jlms/jds076), $P_{L,A}(b)\ge1/2$.

**Three generators.** In $L_k$ the subgroup tying its first two coordinates together is maximal. In fact the kernel of forgetting the second coordinate is an independent copy of $A$. The tied subgroup maps isomorphically onto $L_{k-1}$. Any overgroup intersects that kernel in a subgroup stable under $L$, since the tied subgroup projects onto $L$ in its second coordinate. Minimal normality makes the intersection trivial or full, proving maximality. Conjugating the tie by the kernel gives $|A|$ distinct maximal subgroups, because the only element of $A$ commuting with all $L$ is the identity. As [a nonabelian finite simple group has order at least 60](https://math.uchicago.edu/~may/REU2016/REUPapers/Idelhaj.pdf#page=7), $M(J)\ge1+|A|>2B_3$.

**Four or more generators.** We need only a rough estimate in (5). The restriction of $\Gamma$ to $A$ is faithful. An automorphism trivial there changes each element of $L$ by an element centralizing $A$, and this centralizer is trivial by uniqueness of the minimal normal subgroup and the trivial center of $A$. The induced permutations of the $t$ simple factors commute with the transitive action of $L$ on them, since $\Gamma$ acts trivially modulo $A$. A permutation centralizing a transitive group is determined by the image of one point. There are at most $t$ such permutations. Finally [finite simple groups are two-generated](https://doi.org/10.1006/jabr.2000.8357), so $|\operatorname{Aut}(S)|\le|S|^2$ by the images of two generators. It follows that
$$
 |\Gamma|\le t|A|^2,\qquad k-1\ge\frac{|A|^{d-3}}{2t}
                  \ge \frac{60^{d-3}}2 .                           \tag{6}
$$

Take $\lfloor k/2\rfloor$ disjoint pairs of coordinates. For each subset of pairs impose equality within the chosen pairs. Call the resulting subgroup $E$. **Its interval of overgroups is Boolean.** To verify this, forget the second member in each imposed tie. The kernel is a product $W$ of one copy of $A$ per tie, and $E$ is a complement. Every overgroup is $E$ times its intersection with $W$. That intersection is $E$-stable and each of its projections is trivial or full by minimal normality of $A$ in $L$. For a full projection, commutators with the copy of $A$ acting diagonally on that pair alone produce the entire individual factor of $W$, since $[A,A]=A$. Thus the intersection is exactly a product of selected factors. This proves the Boolean assertion and $|\mu(E,J)|=1$.

Different choices of ties give different $E$. Hence
$$
 M(J)\ge2^{\lfloor k/2\rfloor}>2B_d,
$$
since $\lfloor k/2\rfloor\ge60^{d-3}/4>1+d(d+1)/2$ for $d\ge4$, while $B_d\le2^{d(d+1)/2}$. This proves both lower bounds in (3).

## 7. Equality and examples

If $M(K)=B_d$ for $d\ge2$, the minimal quotient $J$ above is $C_2^d$, and its kernel lies in every maximal subgroup of $K$. A Sylow two-subgroup maps onto $J$. It must be all of $K$, since otherwise a maximal subgroup containing it also contains the kernel. Conversely for a finite two-group every minimal normal subgroup has order two and is central, by the class equation. Quotienting by such an $A$ leaves the generator count unchanged when $A$ has no complement, and reduces it by one otherwise. Indeed a proper subgroup projecting onto $K/A$ would be a complement. In the complemented case the group is $C_2\times H$ and the generator count rises by one, as a finite two-group $H$ has elementary abelian quotient of rank $d(H)$. To see the latter assertion, every maximal subgroup of a finite two-group is normal of index two by the normalizer property. The quotient by their intersection embeds in a product of $C_2$'s and any set generating that quotient generates the group. The argument for (4), including the zero-complement case, now gives $M(K)=B_d$ by induction on group order. This includes nonabelian two-groups.

For an explicit extremal pair use $E=\mathbb F_2^r$ acting by translations. The Möbius coefficient of a subspace $H$ of codimension $j$ is
$$
 \mu(H,E)=(-1)^j 2^{j(j-1)/2}.
$$
One check uses $\sum_j {r\brack j}_2\,2^{j(j-1)/2}z^j=\prod_{i=0}^{r-1}(1+2^i z)$, where the Gaussian coefficient counts subspaces of codimension $j$. This polynomial identity follows by induction from the subspace recurrence, splitting subspaces according to containment in a fixed hyperplane. Evaluation at $z=-1$ gives the Möbius recurrence on each nontrivial quotient. Evaluation at $z=1$ gives $B_r$.

For each $H$ give the first set $2|\mu(H,E)|/2^j$ copies of the transitive action $E/H$ when $j$ is even, and give the second that number when $j$ is odd. The multiplicity is $2^{(j-1)(j-2)/2}$, always integral. Thus the exact-stabilizer difference is $2\mu(H,E)$. The two sizes are equal and sum to $2B_r$. All proper subgroups have zero fixed-count difference and the full group has difference two. This attains (1).

Finally if $n=B_r$, then (2) and (3) force $d(K)=r$, $|D|=2$ and $M(K)=B_r$. On taking the minimal quotient $K/W=C_2^r$, the $W$-fixed portions $X^W,Y^W$ carry quotient actions with exactly the same top difference and zero difference at each proper quotient-action subgroup. They each have at least $B_r$ elements by the same inversion calculation. Hence $W$ fixes both sets pointwise. No common orbits can be left over, since (2) is an equality. This proves the stated rigidity after restriction.

## 8. Checks and interpretation

[The small-group check](../../certificates/prime-birth/check_joint_fixed_bound.py) starts from multiplication tables, enumerates subgroups in order of generator count, and computes the Möbius function recursively. [Its 27 cases](../../certificates/prime-birth/joint_fixed_groups.csv) include direct products, quaternion groups, generalized dihedral groups, symmetric groups and alternating groups. For example $C_2^3$, the product of the quaternion group with $C_2$ and $C_4^3$ all have three generators and mass 30. The generalized dihedral group on $C_3^2$ also needs three generators but has mass 80. These finite checks do not replace the general argument.

Since $\log_2 B_r=r(r-1)/2+O(1)$, the worst necessary order for systems of size $n$ is about $\sqrt{2\log_2 n}$. Identical fixed singleton states can be added to both systems without changing their first distinguishing order. Thus thresholds in (1) are attained at intermediate sizes as well. The [return tests](networks-that-need-higher-moments.md) describe what this means for observations with only a single bit per trial.
