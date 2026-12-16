# Many arithmetics with one count

**17 December 2026 · Research draft for review.** This proposes an improvement to the exponent in [Pavlenkov's November paper, Theorem 1.1 and §4](https://arxiv.org/pdf/2611.37453). It uses his square-root construction and selection map, together with RH, a mean-square estimate and a geometric bound on collisions between choices. We use RH as established, relying on [Sutherland's verification report](https://math.mit.edu/~drew/shortgrh/). The argument here has not been independently reviewed or formalized. No priority claim is intended.

## 1. The result in words

Give me any finite stretch of the ordinary number line. I can keep every number in it, keep all the nontrivial zeta zeros forever, and still have a continuum of choices of different building blocks after that stretch. In each case the number of products up to any cutoff stays extremely close to the usual count. I can even make the coefficient in the error bound as small as requested.

There are three limits to this statement. The building blocks may be real numbers. The bound on the error grows with the cutoff. And the zeta **functions** are different even though their zeros agree in the open right half-plane.

The exponent on the logarithm in the error bound matters. The smaller it is, the less room for a different arithmetic. Pavlenkov obtained about $0.993$ without RH. We obtain about $0.841$ using RH. His revised conjecture concerns little-oh of the power about $0.631$. This result does not settle it.

## 2. Statement

Write $P$ for the ordinary primes. A discrete Beurling system $Q$ here is a strictly increasing list of real numbers above 1 tending to infinity. Write $\pi_Q(x)$ for the number of these generators through $x$, $N_Q(x)$ for the number of formal products through $x$ including 1, and $Z_Q(s)$ for the Dirichlet series of those products. Put
$$
\lambda=\frac{5+\sqrt{17}}4=2.2807764\ldots,\qquad
a=\frac{3-\lambda}{2},\qquad m=\lambda-2,\qquad
\beta=\frac{\log 2}{\log\lambda}=0.84067168\ldots.
$$
The identities and inequalities we need are
$$
2\lambda^2-5\lambda+1=0,\qquad m=1-2a,\qquad m+a=\lambda m,\qquad
0<m<.30<1/3<a<1/2,\qquad\lambda^2>5. \tag{1}
$$

**Theorem 1.** For every $c>0$ and every $B>1$, there are continuum many systems $Q$ with the following simultaneous properties.

1. Below and including $B$ both the generators and the products are unchanged. All formal products in each system have distinct numerical values.
2. For every $x\ge1$,
$$
 |N_Q(x)-\lfloor x\rfloor|\le c(\log x)^\beta,\qquad
 |\pi_Q(x)-\pi(x)|\le 1. \tag{2}
$$
Eventually the latter signed difference takes only the values $-1$ and $0$, each infinitely often.
3. The quotient $Z_Q/\zeta$ is holomorphic and nonzero on $\Re s>0$, with value 1 at $s=1$. In particular all zeros, with multiplicity, and the pole with its residue are unchanged there.
4. All systems omit the same ordinary prime $p>B$. In each we replace a sequence of other ordinary primes $r_j$ by $\sqrt{r_j}$ and make no other changes. Two different sequences eventually share no primes. In particular all systems have the same limiting correlation at every **rational** scale in the [scale comparison](the-tensor-in-the-counting-errors.md). At a suitable square root of a prime, any two differ in correlation by more than $1/2$.

The proof constructs the sequences with
$$
\prod_{j\ge1}(1+r_j^{-1/2})=\frac{p}{p-1},\qquad
r_{j+1}\asymp\frac{r_j^\lambda}{(\log r_j)^4}\quad(j\ge2). \tag{3}
$$
The case of an arbitrary prescribed positive log product is given in §8.

## 3. The prime input

We record the precise mean-square input and include a derivation to keep track of logarithmic losses. For $Y$ large and $1\le h\le Y/2$ it is enough to have the following slightly lossy Selberg bound under RH, with $\psi$ the von Mangoldt sum,
$$
 \int_{Y/2}^{3Y}|\psi(y+h)-\psi(y)-h|^2\,dy
 \ll Y h(\log Y)^3. \tag{4}
$$
Use the classical truncated explicit formula, as in [Montgomery and Vaughan, §13.1, proof of Theorem 13.5](https://personal.science.psu.edu/rcv4/personal/Publications/MNTI/17.0_pp_419_451_Conditional_estimates.pdf#page=5). For $y\asymp Y$ we may take a common truncation height $T\asymp Y$, giving
$$
 \psi(y)-y=-\sum_{|\gamma|\le T} y^{1/2+i\gamma}/(1/2+i\gamma)+O((\log Y)^2).
$$
The nearest prime-power correction at this height is covered by the error, also at jumps. For any subset of these zeros, including multiplicities, we have
$$
 \int_{Y/3}^{4Y}\left|\sum b_\gamma y^{i\gamma}\right|^2dy
 \ll Y(\log Y)^2\sum |b_\gamma|^2.
$$
Indeed the kernel is bounded by a constant times $Y/(1+|\gamma-\gamma'|)$ and has row sums $O(Y\log^2 Y)$ by the classical $O(\log(2+|v|))$ zero count per unit interval at height $v$.

For $|\gamma|\le Y/h$ integrate the derivative over $[y,y+h]$ before applying Cauchy–Schwarz and the last estimate. The cost is $O(h^2\log^2 Y\cdot (Y/h)\log Y)$. For the higher ordinates bound the sums at the two endpoints separately. Their cost is $O(Y^2\log^2Y\cdot(h/Y)\log Y)$ by the same zero count. The formula error contributes $O(Y\log^4Y)$, sufficient for $h\ge\log Y$. For smaller $h$ the trivial bound $O((1+h)\log Y)$ on the pointwise error gives (4). Only polynomially growing $h$ will be used.

Set
$$
 H=H(Y)=Y^a(\log Y/32)^2,\qquad
 Z=Z(Y)=Y^3/H^2=Y^\lambda/(\log Y/32)^4. \tag{5}
$$
The constant 32 just makes small numerical illustrations easier. Consider any $H$-separated set of points $u$ in $[Y,2Y]$, each with an associated interval $I_u\subset[u,u+C H]$ of length at least $c_0 H$ for fixed positive constants $C,c_0$. Except for
$$
 O\big(Y(\log Y)^3/H^2\big)=O(Y^m/\log Y) \tag{6}
$$
of the points, all intervals contain at least $c_1 H/\log Y$ primes, with $c_1>0$ sufficiently small.

Indeed each too-sparse interval contains windows $(y,y+h]$ with $h=c_0H/4$ for a set of starting points of measure at least $h$. Prime powers of exponent at least two contribute $O((\log Y)^2)$ there, since $H=o(\sqrt Y)$ and at most one power occurs per exponent for large $Y$. The prime contribution is at most $h/3$ on choosing $c_1$ small, so the integrand in (4) is $\gg H^2$. The intervals overlap a bounded number of times by separation. This proves (6).

## 4. How one choice produces the next

As in [Pavlenkov, equations (4.1)–(4.5)](https://arxiv.org/pdf/2611.37453#page=6), use
$$
 f(u)=\log(1+u^{-1/2}),\qquad
 T_u(r)=f^{-1}\big(f(u)-f(r)\big),\qquad r>u.
$$
For a remaining log product $f(u)$ choose a prime $r$ and the new remainder is $f(T_u(r))$. At the scale $Y$ keep $u\in[Y,2Y]$. The desired interval $I_u$ consists of all real $r>u$ with $Z\le T_u(r)\le 2Z$. Since
$$
 f'(x)=-1/(2W(x)),\qquad W(x)=x(\sqrt{x}+1),
$$
we have uniformly
$$
 r-u\asymp Y^{3/2}/\sqrt Z=H,\qquad
 |I_u|\asymp H,\qquad |T_u'(r)|\asymp (Z/Y)^{3/2}. \tag{7}
$$
For the length estimate use $f(Z)-f(2Z)\asymp Z^{-1/2}$. These estimates first follow from $r/u=1+o(1)$, itself a consequence of $f(Z)=o(f(u))$. In particular two distinct integers chosen at the same point give new targets more than $L H(Z)$ apart for any fixed $L$ and all sufficiently large $Y$, since $3(\lambda-1)/2>\lambda a$.

What is needed beyond the single-choice construction is control of coincidences **between different points**.

## 5. A geometric bound for coincidences

**Lemma.** Fix a constant $L\ge1$. Let $u,v\in[Y,2Y]$ be distinct, $|u-v|\ge H$. The number of ordered integer pairs $(r,s)\in I_u\times I_v$ with
$$
 |T_u(r)-T_v(s)|\le L H(Z)
$$
is $O_L(1+H/Y^{1/3})$.

**Proof.** Put $\delta=|u-v|/Y$ and
$$
 g(r)=f^{-1}\big(f(r)+f(v)-f(u)\big).
$$
This function maps $I_u$ onto $I_v$, because it preserves the remaining log product. The coincidence condition implies
$$
 |s-g(r)|\le\eta,\qquad
 \eta=C_L Y^{3/2} Z^{-3/2}H(Z)
 =Y^{(3-\lambda^2)/2+o(1)}=o(1/Y). \tag{8}
$$
Indeed first compare $f(T_u(r))$ with $f(T_v(s))$, then invert near $v$. The strict inequality $\lambda^2>5$ matters here.

On all of $I_u$ we have $|g(r)-r|\asymp |u-v|$ by the mean value theorem applied to $f$. Exact differentiation gives
$$
 g'=\frac{W(g)}{W(r)},\qquad
 g''=g'\frac{W'(g)-W'(r)}{W(r)}.
$$
Consequently $g'-1$ has fixed sign and magnitude $\asymp\delta$, and $g''$ has fixed sign and magnitude $\asymp\delta/Y$. The bounds hold even at the smallest allowed $\delta$.

There cannot be three collinear admissible integer points. There is at most one $s$ per $r$ by (8). For any two the slope differs from 1 by $\asymp\delta$, since $\eta=o(\delta)$ and integer horizontal distances are at least one. The slope is a ratio of integer differences, so these distances must be $\gg1/\delta$. For three collinear points with increasing abscissas $r_1,r_2,r_3$, the error of linear interpolation of $g$ at the middle point would then be at least
$$
 c_2(\delta/Y)(r_2-r_1)(r_3-r_2)\gg 1/(Y\delta),
$$
whereas collinearity and (8) bound it by $2\eta$. This is impossible.

Partition $I_u$ into intervals of length at most $D=bY^{1/3}$ with a sufficiently small fixed $b>0$. The area of a triangle on any three admissible points in one piece is $O(D^3/Y+D\eta)$ by subtracting the tangent line. This is less than $1/2$. Integer vertices give area an integer multiple of $1/2$, so the three would be collinear. There are therefore at most two per piece, proving the lemma.

## 6. Keeping many choices forever

Take $p$ a sufficiently large ordinary prime and begin with $t=(p-1)^2$, so $f(t)=\log(p/(p-1))$. Use a first, wider step with $Y_2=t^{9/5}$. The interval $T_t(r_1)\in[Y_2,2Y_2]$ has length $\asymp t^{3/5}$ and $r_1-t\asymp t^{3/5}$. By the ordinary prime estimate $\psi(y)=y+O(\sqrt y\log^2 y)$ under RH, this gives $\gg t^{3/5}/\log t$ primes. Higher powers are negligible even by their total count through $2t$. Different primes give targets separated by $\gg t^{6/5}$ by differentiation. In particular we may select $\lfloor Y_2^m\rfloor$ targets separated by $L H(Y_2)$ for any fixed $L$, using $m<1/3$. Also $\sqrt{r_1}>p$ for $p$ large.

Now put $Y_{j+1}=Z(Y_j)$ for $j\ge2$. Fix $L$ greater than twice the constant $C$ in the containment in §3 as applied to (7). This makes the candidate intervals of separated parents disjoint. At level $j$ each live prefix of length $j-1$ has a distinct target in $[Y,2Y]$, where $Y=Y_j$, and these targets are $LH(Y)$-separated. Allocate
$$
 d(Y)=\lfloor c_1 H(Y)/\log Y\rfloor
$$
child labels per prefix. A bad parent as in (6) loses all its labels. At a good parent use any $d(Y)$ distinct candidate primes, one per label. Remove **both** members of every pair of children whose targets are at distance at most $LH(Z)$. There are no such pairs within one parent by (7). This maintains separation at the next level.

Here are details ensuring that cumulative losses are small even through infinitely many levels. Let $C_j$ be the total number of prefixes **without** losses, so that
$$
 C_2=\lfloor Y_2^m\rfloor,\quad
 C_{j+1}=C_j d(Y_j),\qquad
 \tfrac12 Y_j^m\le C_j\le Y_j^{.30}. \tag{9}
$$
The bounds follow by induction. For the lower bound, $Y^m d(Y)/Z^m\gg(\log Y)^{1+4m}$ by (1). For the upper bound, $.30+a<.30\lambda$. All constants are fixed independently of the starting $p$.

On the space of all infinite sequences of labels put uniform independent choices at each level, including the initial label. Only previously live prefixes can be newly lost. Bad parents at this step cost probability $O(Y^m/(C_j\log Y))=O(1/\log Y)$. The lemma bounds the extra probability lost to coincidences by
$$
 O\left(\frac{C_j^2(1+H/Y^{1/3})}{C_jd(Y)}\right)
 =O(Y^{.30-1/3}\log Y). \tag{10}
$$
Both bounds are summable with sum tending to zero as $p$ grows, since $\log Z>2\log Y$ for all sufficiently large $Y$. Thus for $p$ large more than half the probability survives forever. A positive-measure closed subset of this product of finite discrete spaces has continuum cardinality. For example one can recursively find two disjoint deeper positive-measure cylinders within each surviving positive-measure cylinder, since singletons have measure zero.

Distinct surviving paths use disjoint primes after their first difference. At the same generation this follows from disjoint intervals, and distinct generations have disjoint prime ranges. At each step the new target $u_j$ satisfies
$$
 f(u_j)=f(t)-\sum_{i<j} f(r_i),\qquad Y_j\le u_j\le2Y_j.
$$
As $j$ increases the right side tends to zero. Also $r_j\asymp Y_j$ for $j\ge2$. This proves (3).

## 7. What an observer sees

The scales have the uniform growth bounds
$$
 \log Y_j\asymp \lambda^{j-2}\log p,\qquad
 \log\sqrt{r_j}=b_p\lambda^{j-2}+O_p(j)\quad (j\ge2), \qquad b_p>0. \tag{11}
$$
Indeed, writing $y_j=\log Y_j$ gives $y_{j+1}=\lambda y_j-4\log(y_j/32)$. For $p$ large, $2y_j<y_{j+1}<\lambda y_j$. Divide by $\lambda^{j-1}$ and sum. The limiting normalized value differs from $y_2$ by $O(1+\log y_2)$, with tail after rescaling $O(j+\log y_2)$. Since $r_j/Y_j$ stays between fixed positive constants, $b_p$ is common to all paths from this $p$.

For any one path, delete $p$ and replace $r_i$ by $q_i=\sqrt{r_i}$. Squaring and unique factorization show that all formal products are distinct. The Euler quotient is
$$
 (1-p^{-s})\prod_i(1+q_i^{-s}),
$$
a locally normally convergent nonvanishing product on $\Re s>0$, equal to 1 at one by (3). The count of generators changes by
$$
 -{\bf1}_{p\le x}+\sum_i {\bf1}_{q_i\le x<r_i}.
$$
We have $p<q_1<q_2<r_1<r_2$ for $p$ large by the first step. Also $q_{i+1}>r_i$ for $i\ge2$, uniformly for sufficiently large $p$, since $\lambda>2$. Only the first two intervals overlap.

Write $\alpha=1-1/p$. For $q_k\le x<q_{k+1}$, with $q_0=1$, expansion by parity of the exponents gives
$$
 N_Q(x)=\sum_{S\subseteq\{1,\ldots,k\}}
 \left(\left\lfloor\frac{x}{u_S}\right\rfloor-
 \left\lfloor\frac{x}{p u_S}\right\rfloor\right)
 =\alpha x\prod_{i\le k}(1+1/q_i)+O(2^k),\qquad u_S=\prod_{i\in S}q_i.
$$
The missing linear contribution is at most $x\sum_{i>k}1/q_i=O(1)$ uniformly, by (11) and the first step. For $x\ge p$, (11) gives $2^k\ll(\log x/\log p)^\beta$ with an absolute implied constant. Below $p$ the count is exactly $\lfloor x\rfloor$. Taking $p$ large proves (2) and the finite agreement.

The [tensor rule](the-tensor-in-the-counting-errors.md) applies since (11) implies $\log q_j-\sum_{i<j}\log q_i\to+\infty$. A rational scale depends only on the common deletion. At a prime $r$ replaced in one path and retained in another, the respective correlations for $\sqrt r$ are $(1+1/r)/2$ and zero. This proves the theorem.

The [two-sided oscillation and Gaussian limit argument](the-size-and-distribution-of-counting-errors.md) also applies. In place of the bounded remainder in the formula for $\log q_i$ there, (11) gives $O_p(i)$. The separation estimate (4) in that proof is unchanged, as are the order of the prefix products and all subsequent arguments. Thus both signs of the error reach the order $(\log X)^\beta$ up to $X$ for each fixed system. This is the actual order of these examples.

## 8. Other targets and the role of branching

In (3) one can replace $p/(p-1)$ by **any** prescribed constant $A>1$, with the primes all above any prescribed bound. As in Pavlenkov's Proposition 4.3, begin beyond a sufficiently large threshold and use consecutive ordinary primes until the next one would make the sum of $f(r)$ reach or exceed $\log A$. Such a next prime exists by the divergence of the sum of reciprocals of primes. The positive remainder equals $f(t)$ with $t$ at least that next prime. Apply the wide first step and the same argument to this arbitrary large real $t$. The growth law holds after the finite prefix. The small uniform coefficient and prime-count conditions in (2) used the special starting target.

Why keep so many choices? At one scale we have room for about $Y^a$ choices per good target, up to logarithms. Facing $Y^{1-2a}$ possible bad targets at the next scale measured in its own units, we aim to maintain the exponent $m=1-2a$ at every level. This needs $m+a\ge \lambda m$. Equality gives (1). In fact the number of distinct surviving prefixes entering level $j$ in this construction is $Y_j^{m+o(1)}$. It is between $C_j/2$ and $C_j$, and (9) gives $\log C_j-m\log Y_j=O_p(j^2)$ on iteration since the error at each step is $O(\log\log Y_j)$. This balance is a limit of the counting argument. It supplies no universal obstruction to a better construction.

## 9. Finite examples with exact bounds

The [finite checker](../../certificates/prime-birth/many_prime_paths.py) uses only standard Python. Run `python3 certificates/prime-birth/many_prime_paths.py`. It checks the exponent inequalities and illustrates two levels with $p=101$ and rounded band endpoints $Y_2=15848932$, $Y_3=366435295565222100$. The first level tests 159 integers and has 15 prime choices. The second tests 1,521 integers across the first choices and has 86 prime children. The real targets at the second level are separated by more than $92\,565\,681\,427\,651$.

For two paths it certifies an additional step. The triples of primes are

| $r_1$ | $r_2$ | $r_3$ |
|---:|---:|---:|
| 10477 | 19225981 | 371608932331953713 |
| 10429 | 23606309 | 385873010990125993 |

Integer square roots give rigorous rational enclosures for the products. The two largest primes have multiplicative-order certificates using factorizations of $r_3-1$. In each case the remaining target $u_4$ is larger than $4.49\cdot10^{39}$. For the **finite** system stopping at this triple the slope is $1/(1+1/\sqrt{u_4})$. Up to $x=10^{19}$ the slope loss times $x$ is less than one. Furthermore
$$
 |\,\lfloor y\rfloor-\lfloor y/p\rfloor-\alpha y\,|\le 1-1/p
$$
by reducing $\lfloor y\rfloor$ modulo $p$. There are eight subset terms. Hence the difference from $\lfloor x\rfloor$ is an integer strictly between $-9$ and $9$, so has magnitude at most eight **at every cutoff through $10^{19}$**.

The finite examples keep all the zeros in the open right half-plane, but their slopes differ slightly from one. The computation makes no claim that these small prefixes meet the large-scale thresholds in the infinite tree proof. It neither proves the theorem nor needs the existence of any continuation for the finite bound.
