# How many prime directions does counting need?

**16 December 2026 · Research draft for independent review.** This is an arithmetic optimization problem suggested by [the original intuition](../../ORIGINAL_IDEA.md). Its reduction to ordinary weighted primes uses a classical unconditional short-interval theorem. The sharper asymptotic is equivalent to the Riemann hypothesis, now proved. See [Sutherland’s checks of the shortened proof](https://math.mit.edu/~drew/shortgrh/) and the [separate OpenAI verification](https://math.mit.edu/~drew/erh/). No independent verification of the new arguments, Lean formalization or priority claim is implied.

## 1. The question

At each step of counting, put down a clock that shows the remainder of a hidden number on division by the step number. The smallest number of steps that returns all the clocks through $x$ to their starting positions is
$$
L(x)=\operatorname{lcm}(1,\ldots,\lfloor x\rfloor).
$$
Its natural logarithm $\psi(x)=\log L(x)$ records the total information gained about a uniform hidden number modulo $L(x)$. A prime $p$ contributes $\log p$ at $p,p^2,p^3,\ldots$. See [the clock proof](counting-projection-and-tensors.md).

Try to reproduce this record with fewer prime directions. At each prime choose a nonnegative integer $m_p$ **once**. Zero drops that direction. A positive value counts that many copies of its contribution, at the prime and at every later power. The reconstructed total is
$$
\widehat\psi(x)=\sum_{p^j\le x}m_p\log p.
$$
In terms of integers the same rule is a map $F$ given by $F(p)=p^{m_p}$, extended by multiplication. It preserves products, gcds and least common multiples. We are testing the accuracy of $\log F(L(x))$ along the entire path of counting.

For $x\ge1$ put
$$
H(x)=\frac{\sqrt{x\vee8}}{\log(x\vee8)},\qquad x\vee8=\max(x,8).
$$
The harmless fixed beginning makes $H$ nondecreasing. At cutoff $X$ let $C(X)$ be the **fewest distinct primes retained** by any choice satisfying
$$
|\widehat\psi(x)-\psi(x)|\le H(x)\quad(1\le x\le X).
\tag{1}
$$
Only integer cutoffs need checking. The original choice $m_p=1$ is always feasible. A new choice is allowed for different horizons $X$, but within one horizon the same labels must work at all earlier times. This counts retained directions. Storage in bits, the cost of constructing the list, and prediction with no access to primes are separate questions.

## 2. Results

**Theorem 1.** Without using RH,
$$
\boxed{\displaystyle C(X)=\frac12\sum_{p\le X}\frac{(\log p)^2}{\sqrt p}
          +O(\log^4(2X)).}
\tag{2}
$$
A single infinite list meets (1) everywhere and attains this estimate for its number of distinct directions through every $X$. The lower bound works even for nonnegative real weights in place of $m_p\log p$.

**Theorem 2.** The following statement is equivalent to RH, hence holds by the proved theorem.
$$
\boxed{\displaystyle C(X)=\sqrt X(\log X-2)+O(\log^4(2X)).}
\tag{3}
$$
Even allowing $O_\epsilon(X^\epsilon)$ in place of $O(\log^4(2X))$ for every fixed $\epsilon>0$ gives an equivalent statement. The first-order asymptotic $C(X)\sim\sqrt X\log X$ uses just the prime number theorem after (2). The sharp content is in the accuracy, including the second term.

For $X=268{,}435{,}456$ an integer-arithmetic check gives
$$
\boxed{\quad 280{,}952\le C(X)\le285{,}555.\quad}
\tag{4}
$$
There are 14,630,843 primes through this cutoff. Thus one admissible list uses about 1.95% of them, and uses less than 1.017 times the minimum number. The check covers **every** prefix. It is a finite certificate and does not establish the asymptotic by extrapolation.

The problem has two other readings.

* Equation (1) means that the reconstructed total recovers $(\psi(x)-x)/\sqrt x$ to within $1/\log x$ for all $x\ge8$. The accuracy is finer than the scale of the fluctuations whose exponents RH determines.
* In a class of maps $F$ preserving products and least common multiples, images of distinct primes must be pairwise coprime since $F(p)F(q)=\operatorname{lcm}(F(p),F(q))$ for $p\ne q$. Conversely such images give a map preserving both operations. Taking $\log F(p)$ as the nonnegative weight proves the same asymptotic (2) for the smallest number of nontrivial images of primes even if images can use new prime factors. The finite lower bound in (4) uses the integer-copy restriction $F(p)=p^{m_p}$.

## 3. Any admissible list needs this many directions

It is convenient to write $w_p=m_p\log p$, permitting arbitrary $w_p\ge0$ for this section. Let
$$
D(x)=\widehat\psi(x)-\psi(x),\qquad
B(x)=\sum_{p\le x}(w_p-\log p).
$$
Exact reuse of the same weight at powers gives the two inverse identities
$$
D(x)=\sum_{j\ge1} B(x^{1/j}),\qquad
B(x)=\sum_{j\ge1}\mu(j)D(x^{1/j}),
\tag{5}
$$
where terms with argument below 2 vanish. This is ordinary Möbius inversion using $\sum_{j\mid k}\mu(j)=\mathbf1_{k=1}$.

By (1), throughout the horizon
$$
|B(x)|\le5H(x).
\tag{6}
$$
For $x<64$ there are at most five terms. For $x\ge64$ the first term costs $H(x)$ and the others together at most $(\log_2 x-1)H(\sqrt x)$. The ratio to $H(x)$ is at most $1+2(\log_2 x-1)x^{-1/4}<5$, by maximizing the elementary function on $x\ge64$.

At a prime $p$ the jump in $D$ is $w_p-\log p$, so $w_p\le2H(p)+\log p$. Use the decreasing weight $g(t)=1/(2H(t)+\log t)$. The number of positive $w_p$ is at least
$$
\sum_{p\le X}w_p g(p)=\sum_{p\le X}(\log p) g(p)+O(\log(2X)).
\tag{7}
$$
Indeed (6), partial summation and $H(t)g(t)\le1/2$ bound the error by a constant times $1+\int_2^X -g'(t)/g(t)\,dt$. Replacing $g(p)$ by $1/(2H(p))$ in the last prime sum costs
$$
O\left(1+\sum_{p\le X}\frac{(\log p)^2}{H(p)^2}\right)=O(\log^4(2X)),
\tag{8}
$$
using $\pi(t)\ll t/\log t$ on dyadic intervals. This proves the lower bound.

## 4. A construction including all the repeats

We need a supply of fresh primes. The classical [Huxley short interval result](https://portal.mardi4nfdi.de/wiki/Primes_in_short_intervals_%28scientific_article%3B_zbMATH_DE_number_3865398%29), or the stronger [Guth–Maynard estimate](https://arxiv.org/abs/2405.20552), gives
$$
\theta(p+2p^{2/3})-\theta(p)\gg p^{2/3},\qquad
\theta(x)=\sum_{r\le x,\ r\ {\rm prime}}\log r .
$$
Here $2/3>7/12$. For the backward interval formulation take the right endpoint $p+2p^{2/3}$ and length equal to its $2/3$ power. This estimate uses no assumption about zeta zeros on the critical line.

For every sufficiently large prime $p$ let $y_p$ be the first later prime for which $\theta(y_p)-\theta(p)\ge4H(p)$. Then
$$
y_p\le p+2p^{2/3}<p^2.
$$
All repeated events $r^j$ with $j\ge2$ in $(p,y_p]$ come from primes already treated. The rule uses a finite look ahead in the ordinary prime sequence to set $y_p$. Its choices of multiplicities are never revised.

Start with one copy of every prime up to a sufficiently large constant. At a subsequent prime $p$ let
$$
G_p^+=\sum_{p<r^j\le y_p,\ j\ge2}(w_r-\log r)_+,\qquad
G_p^-=\sum_{p<r^j\le y_p,\ j\ge2}(\log r-w_r)_+,\qquad
G_p=G_p^++G_p^-.
$$
Here $t_+=\max(t,0)$. These two reserves pay for the possible upward and downward jumps of $D$ at **all** the repeats before $y_p$. Write $d_*=D(p^-)-\log p$, the provisional error if this prime is omitted.

* When $d_*\ge-H(p)+G_p^-$ put $m_p=0$.
* Otherwise put
$$
m_p=\left\lfloor \frac{H(p)-G_p^+-d_*}{\log p}\right\rfloor.
\tag{9}
$$
This raises the error as high as whole copies allow while leaving room for the positive jumps.

### Feasibility

As long as (1) has held at the earlier primes, $|w_r-\log r|\le2H(r)$. Between $p$ and $p+2p^{2/3}$ there are $O(p^{1/6}+1)$ squares, $O(1)$ cubes and at most one $j$-th power for each $j\ge4$ at large $p$. Hence
$$
G_p\ll(p^{1/6}+\log p)H(2\sqrt p)=o(H(p)).
\tag{10}
$$
This uniform bound makes it possible to start the procedure at one fixed threshold. In particular $2H(p)> G_p+\log p$ from then on. A selection in (9) has $m_p\ge1$ and satisfies
$$
H(p)-G_p^+-\log p < D(p)\le H(p)-G_p^+,
\qquad
2H(p)-G_p-\log p<w_p\le 2H(p)+\log p.
\tag{11}
$$
The upper bound on $w_p$ follows from feasibility just before $p$. A prime where $m_p=0$ leaves $D(p)\ge-H(p)+G_p^-$. This last bound holds after a selection too.

The lower side of the band is protected to the next ordinary prime by $G_p^-$, since $H$ is nondecreasing. Before the first selection after initialization, the upper side is automatic as long as all repeat weights are at most their ordinary values. After a selection at $p$, the upper side is protected until $y_p$ or the next selection, whichever is earlier. Indeed all fresh omissions decrease $D$, and $G_p^+$ covers the positive repeats. A new selection **must** occur by $y_p$, because otherwise
$$
D(y_p)\le H(p)-4H(p)=-3H(p)<-H(y_p),
$$
contrary to the lower bound, as $H(y_p)/H(p)\to1$. Equivalently this is a first-failure argument. A failed lower bound between primes is excluded by the previous reserve, and a failed upper bound would require having skipped every opportunity through the deadline of the last selection. The first selection itself must eventually occur since the ordinary prime weights have divergent sum growing faster than $H$. This establishes (1) at every time.

### Counting how much the reserves cost

For the constructed list let $C_*(X)$ count the selected primes. Since $w_p\gg H(p)$ on selected primes, (6) and $\theta(2P)\ll P$ show there are $O(P/H(P))$ selections in $(P,2P]$. By (11),
$$
C_*(X)=\sum_{p\le X}\frac{w_p}{2H(p)}
 +O\left(1+\sum_{\substack{p\le X\\m_p>0}}\frac{G_p+\log p}{H(p)}\right),
\tag{12}
$$
with the finitely many initial terms treated separately. The part from $\log p$ in a dyadic interval costs $O(P\log P/H(P)^2)=O(\log^3 P)$.

A repeated event is charged to only $O(1)$ selected primes in $(P,2P]$. To prove this, take successive selections $p<q$ at large comparable sizes. By (11), $D(p)=(1+o(1))H(p)$ and the provisional value at $q$ is at most $-(1-o(1))H(q)$. Also $q\le y_p$ and (10) controls all intervening repeats. Thus $\theta(q)-\theta(p)\ge H(p)$ eventually. Every selection charging an event at $t$ satisfies $\theta(t)-\theta(p)\le4H(p)+\log y_p$ by minimality of $y_p$. The asserted bounded overlap follows from spacing in $\theta$.

The total absolute jump from all repeats up to $3P$ is $O(\sqrt P)$. Indeed
$$
\sum_{r^j\le 3P,\ j\ge2}|w_r-\log r|
\le\sum_{j\ge2}\left(\widehat\psi((3P)^{1/j})+
 \psi((3P)^{1/j})\right)\ll \sqrt P
$$
by (1) and $\psi(t)\ll t$, truncating at $\log_2(3P)$. It follows that the $G_p$ part in one dyadic interval is $O(\sqrt P/H(P))=O(\log P)$. Finally (6) and partial summation replace $w_p$ by $\log p$ in the main sum of (12) with error $O(\log X)$. Summing over the dyadic intervals proves (2).

## 5. Exactly where the Riemann hypothesis enters

For $x\ge2$ define $f(x)=\log x/(2\sqrt x)$. Then
$$
\frac12\sum_{p\le X}\frac{(\log p)^2}{\sqrt p}
=\int_{2^-}^X f(t)\,d\theta(t),\qquad
\int_2^X f(t)\,dt=\sqrt X(\log X-2)+O(1).
$$
By RH, $\theta(t)-t=O(\sqrt t\log^2 t)$. This follows from the [verified Schoenfeld bound on $\psi$](https://math.mit.edu/~drew/shortgrh/) and $\psi(t)-\theta(t)\ll\sqrt t$. Partial summation and $f'(t)\ll t^{-3/2}\log(2t)$ give an error of $O(\log^4(2X))$ in replacing $d\theta$ by $dt$. This proves (3).

Conversely the weakened formula with $O_\epsilon(X^\epsilon)$, together with the unconditional (2), gives $\int_{2^-}^X f\,d(\theta-t)=O_\epsilon(X^\epsilon)$. By partial summation against $1/f(t)=2\sqrt t/\log t$, eventually increasing, one has $\theta(X)-X=O_\epsilon(X^{1/2+\epsilon})$ for every $\epsilon>0$. This is the classical equivalent of RH. For example add back the higher powers at cost $O(\sqrt X)$, then take the Mellin transform of $\psi-X$. It excludes zeros to the right of $1/2$ via the logarithmic derivative, and the functional equation handles the left side. No RH input was used to pass from the optimization problem to that bound.

The role of the exponent $1/2$ in this formulation is particularly simple. At prime $p$ a direction can contribute about twice the permitted error without crossing both sides of its band. Choose the band a logarithmic factor below $\sqrt p$. When counting how many such contributions are needed, each ordinary prime is therefore weighted by approximately $(\log p)^2/(2\sqrt p)$. This removes a factor $\sqrt p$ from the growth of a prime fluctuation. A fluctuation with a larger exponent would leave a positive power in the cost error. The standard symmetry of zeta alone would still allow that.

## 6. How sparse can a list be at the square-root scale?

There is a sharp distinction between bounded normalized error and normalized error tending to zero. Suppose an infinite list with fixed nonnegative weights reused at all powers satisfies $\widehat\psi(x)-\psi(x)=o(\sqrt x)$. Then its support must satisfy
$$
\frac{\#\{p\le x:w_p>0\}}{\sqrt x}\longrightarrow\infty.
\tag{13}
$$
Indeed the jump bound gives $\max_{p\le x}w_p=o(\sqrt x)$ by separating a finite initial set. By (5), $B(x)=o(\sqrt x)$, since the terms with $j\ge2$ cost at most $O(x^{1/4}\log x)$. Thus the sum of the retained weights at the primes is $\sim x$ by the prime number theorem. Dividing by the maximum proves (13).

Conversely the divergence in (13) can be arbitrarily slow. For definiteness take any positive, eventually nondecreasing $L_0(x)$ with $L_0(x)\to\infty$, $L_0(cx)/L_0(x)\to1$ for each fixed $c>0$, and $\sqrt x/L_0(x)$ eventually nondecreasing. Set $H_0(x)=\sqrt x/L_0(x)$ with a positive nondecreasing initial extension. Then a single integer-copy list can achieve
$$
|\widehat\psi(x)-\psi(x)|\le H_0(x),\qquad
C_*(x)\sim\sqrt x\,L_0(x).
\tag{14}
$$
To see this, $L_0(x)=x^{o(1)}$ by telescoping its ratios under doubling. The look ahead of §4 still works since $H_0=x^{1/2+o(1)}$, so (10) is $O(p^{5/12+o(1)})=o(H_0(p))$. Also $H_0(y_p)/H_0(p)\to1$ by monotonicity and comparison to fixed multiples. Formula (11) gives $w_p=(2+o(1))H_0(p)$ at every selection. By (5), $\sum_{p\le x}w_p\sim x$. Thus
$$
C_*(x)\sim\sum_{p\le x}\frac{w_p}{2H_0(p)}\sim\sqrt x\,L_0(x).
$$
For the last equivalence on $[\delta x,x]$ use upper and lower step sums on fixed subdivisions after division by $x$, using the monotonicity of $H_0$ and the asymptotic for the weight sum. The limiting integral is $\int_\delta^1 t^{-1/2}dt/2$. The dyadic intervals below $\delta x$ contribute $O(\sqrt{\delta x} L_0(x))$ by monotonicity of $L_0$. Now let $\delta$ decrease to zero. Given any proposed divergent factor one can fit a function $L_0$ below it eventually. For example on the log scale choose successive levels $1,2,3,\ldots$ so late that the proposed factor stays above the next level, spacing starts at least four units apart, and interpolate linearly between levels. This has the required slow variation and monotonicity of $H_0$.

## 7. Finite certificate and a separate lower bound

The following checks concern the integer-copy restriction and $H$ from §1. They do not use the short-interval theorem, RH, abc, or a list of zeta zeros.

| Cutoff | Ordinary primes | Certified minimum at least | Working list |
|---:|---:|---:|---:|
| 65,536 | 6,542 | 1,924 | 2,573 |
| 262,144 | 23,000 | 4,693 | 5,577 |
| 1,048,576 | 82,025 | 11,106 | 12,382 |
| 4,194,304 | 295,947 | 25,578 | 27,410 |
| 16,777,216 | 1,077,871 | 57,701 | 60,235 |
| 67,108,864 | 3,957,809 | 128,113 | 131,519 |
| 268,435,456 | 14,630,843 | 280,952 | 285,555 |

**Lower bound.** At a prime $p\ge23$ the integer label is at most $1+\lfloor 2\sqrt p/(\log p)^2\rfloor$ by the jump bound. Use any nondecreasing integer upper bounds $k(p)$ on these capacities with $k(p)\log p<4096$. For the displayed cutoffs the capacities themselves work. The expression decreases to $e^4$ before increasing, but its floor is zero from 23 through 55. Set $g(p)=1/(k(p)\log p)$ on these primes. It decreases, $H(p)g(p)\le1/2$, and $g(23)/g(p)<4096/3$.

Partial summation of $B$ on the ordered primes from 23 through the last prime $\le X$ gives
$$
C(X)\ge \sum_{23\le p\le X}\frac{m_p}{k(p)}
\ge\sum_{23\le p\le X}\frac1{k(p)}-24
\tag{15}
$$
for an optimizing list. Indeed (6) bounds both endpoint terms together by 5, including the one at the previous prime 19. The interior cost is at most $(5/2)\sum_{p<q\ {\rm consecutive}}(1-g(q)/g(p))$, bounded by $(5/2)\log(4096/3)$. The sum with the endpoint terms is less than 24. The number of retained primes is integral, so round the bound up. [The independent Python check](../../certificates/prime-birth/tagged_prime_lower.py) uses rational series bounds for the logarithm and exact fractions to sum by capacity intervals. At the largest cutoff the harmonic sum in (15) is about $280{,}975.52054$.

**Upper bound.** The [list generator](../../certificates/prime-birth/tagged_prime_count.cpp) uses floating point. It initializes all primes through 1,024 with one copy, truncates the look ahead at the horizon and implements the selection rule. The [separate verifier](../../certificates/prime-birth/tagged_prime_verify.cpp) accepts an arbitrary proposed list. It reconstructs every prime and higher power with its own sieve. It checks both sides of (1) by integer arithmetic at every event, which suffices since $D$ is constant between events while $H$ is nondecreasing. It also verifies the lower bound (15).

The log routine uses $n=2^k u$ with $1\le u<2$ and $z=(u-1)/(u+1)$. Then
$$
\log u=2\sum_{j=0}^{20}\frac{z^{2j+1}}{2j+1}+\text{remainder},\qquad
0\le\text{remainder}\le\frac{2(1/3)^{43}}{43(1-1/9)}<2^{-62}.
$$
Internal units are $2^{-62}$. The logarithm of 2 is rounded down with the constant independently checked in Python. The fixed-point $z$ loses less than one internal unit, the fixed-point $z^2$ less than two. Induction bounds the error of every stored odd power by two units, since the next costs at most $2/9+2/3+1<2$. Including the divisions and factor of two, the 21 terms lose less than 126 units. Together with $k\le30$ and the remainder the total loss is less than 1,024 internal units. Thus the returned integer $\ell$ satisfies
$$
\ell\le 2^{52}\log n\le\ell+2.
$$
For a multiple $(m_p-1)\log p$ the verifier accumulates center $(m_p-1)(\ell+1)$ with radius $|m_p-1|$ in these coarser units. At $n=p^j\ge8$ multiply the absolute upper bound for the accumulated error by $j(\ell+2)$ and compare with $\lfloor2^{48}\sqrt n\rfloor\,2^{56}$. The square-root bound is checked by squaring. This proves the required inequality with outward rounding. All earlier discrepancies in the candidate must be exactly zero. Optional plotting data use floating point only after the corresponding check.

For the lower bound the verifier computes $k(p)$ by rounding the square root up and the log down and taking the running maximum. It replaces each reciprocal by its floor in units of $2^{-32}$. The independent Python computation gives the same sum of floors, $1{,}206{,}780{,}665{,}183{,}609$ units at the largest cutoff. The two methods give the same integer lower bound.

### Reproduction from the repository root

Use a C++17 compiler supporting 128-bit integers and keep assertions enabled. The saved [run record](../../certificates/prime-birth/tagged-prime-results.txt) includes the SHA-256 of the largest generated list with LF line endings. A different floating-point implementation can in principle produce a different admissible list. The integer verifier determines acceptance.

~~~sh
work=$(mktemp -d)
src=certificates/prime-birth
clang++ -std=c++17 -O3 -ftrapv "$src/tagged_prime_count.cpp" -o "$work/count"
clang++ -std=c++17 -O3 -ftrapv "$src/tagged_prime_verify.cpp" -o "$work/check"
"$work/count" 268435456 > "$work/list.txt"
"$work/check" 268435456 < "$work/list.txt"
python3 "$src/tagged_prime_lower.py" 268435456
~~~

The figures in (4) refer to the log-LCM record, with repeated powers and the tolerance in (1). The [other whole-prime experiment](whole-primes-all-powers.md) uses unit selections, a different target and a different way of reweighting the selected events.
