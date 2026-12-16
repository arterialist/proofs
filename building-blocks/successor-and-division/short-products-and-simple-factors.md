# A simple prime factor in short products of consecutive integers

**16 December 2026 · Computational research draft.** This records a bounded part of [Erdős problem 137](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/137.lean). It is a separate application of the multiplicity viewpoint in [repeated factors under shifts](repeated-prime-factors-under-shifts.md). The proof relies on Theorems 1.1 and 15.3 of the [OpenAI manuscript on powerful progressions, 14 December, §§15–16](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/The-Erdos-Mollin-Walsh-conjecture-and-gaps-in-powerful-progressions-December-14-2026/paper.pdf), and on the searches documented below. Those theorems are outside the [stated Lean scope for family 385](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/lean/docs/385.md). Neither the external manuscript nor the local completeness argument has been independently certified here. This is a proposed computer-assisted proof with reproducible records. No priority claim is made.

**Claim.** For any block of three, four or five consecutive positive integers, an odd prime divides the product exactly once. Thus the product cannot be powerful at any of these three lengths. The question for arbitrary length is left open.

A positive integer is powerful when every prime in its factorization appears at least twice. The difference between a powerful product and individually powerful terms matters. In three consecutive numbers the two endpoints can share 2. The exclusion of three individually powerful integers alone would leave this case unresolved.

## 1. Reductions to three finite searches

Write $P(j)$ for the product of the primes occurring exactly once in $j$. The height input with step one and parameter $\sqrt3$ in Theorem 15.3, using $n$ for the center, is
$$
A_0\log W_*(n)< C(v_2(n))+Y\log P(n)+\tfrac R2\log P(n^2-1),
$$
where
$$
A_0=2-\frac{19}{6\sqrt3},\quad Y=2-\frac2{\sqrt3},\quad
R=\frac7{\sqrt3},\quad
W_*(n)=n\left(\prod_{p^3\mid n}p\right)^{3.09}
  \left(\prod_{p^m\parallel n,\ m\ge4}p^{m-3}\right)^{1.801}.
$$
The four values of $C$ at valuations $0,1,2,\ge3$ are respectively $15.625,14.22431,13.1952,13.3491$. Below $D$ denotes the squarefree part of $n$, unrelated to the denominator of the input theorem, which is 1 throughout.

**Three terms.** Suppose the product $(n-1)n(n+1)$ has no simple odd prime. Each odd prime divides at most one term. For $4\mid n$ each term is powerful, excluded by the cited Theorem 1.1. For odd $n$ the center is powerful, as is $n^2-1$ since $8\mid n^2-1$. Write $n=b h^2$ with odd squarefree $b$ and $b\mid h$. Thus $W_*(n)\ge n b^{3.09}$. For $2\parallel n$ write $n=2b h^2$ with $h$ odd, $b$ odd squarefree, $b\mid h$. Here $P(n)=2$ and $P(n^2-1)=1$.

**Four terms.** Having established the three-term claim, suppose a four-term product has no simple odd prime. Each overlapping triple has a simple odd prime, and it must divide the omitted endpoint too. The only possibility is 3, shared by the endpoints. The two triples then show that each endpoint is divisible by 3 exactly once. The first number must be $3\bmod9$.

Choose the even middle term $n$. Then $n\equiv4,5\bmod9$ and $3\nmid n$. Every prime greater than 3 in any term occurs to exponent at least two. We have $P(n)\le2$ and $P(n^2-1)=3$. Again $n=D h^2$, $D=b$ or $2b$, with odd squarefree $b\mid h$. For odd $D$, $4\mid n$ and when $v_2(n)\ge4$ there is an extra factor $2^{3.09}$ in the lower bound on $W_*$. For even $D$ take the worse of the available bounds. The prime 3 occurs once in $n+1$ exactly for $n=5\bmod9$.

**Five terms.** Choose a four-term subblock containing all multiples of 3 in the original block. This is possible by their spacing. Its simple odd prime also occurs exactly once in the full block since any prime larger than 3 divides at most one of five consecutive integers.

The resulting upper bounds are as follows. The search takes only $D$ of the indicated form and squarefree.

| Case | $D$ | Strict bound on $n b^{3.09}$ | Inclusive $D$ cutoff | Largest row $a$ |
|---|---|---:|---:|---:|
| Three, odd center | $b$ | $5\cdot 2^{129}$ | 3,100,000 | 2,033 |
| Three, $2\parallel n$ | $2b$ | $23\cdot 2^{120}$ | 2,560,000 | 1,847 |
| Four, odd $D$ | $b$ | $47\cdot 2^{124}$ | 2,050,000 | 5,316 combined |
| Four, even $D$ | $2b$ | $17\cdot 2^{139}$ | 21,200,000 | 5,316 combined |

The verifiers below use rational enclosures for $1/\sqrt3$ and $\log$ via the expansion of $2\operatorname{arctanh}$. To bound $D$ use $n\ge D b^2$, strengthened to $4Db^2$ for odd $D$ in the four-term case. The other member of each bound is checked by raising to power 100. To avoid fractional powers on the inner loops, for $j=\lfloor\log_2 b\rfloor$ take $l_j=\lfloor1024\cdot2^{0.09j}\rfloor$, checked by integer powers. For a table entry $C$ the relaxed maximum $M=\lfloor1024 C/(l_j b^3)\rfloor$ cannot miss an admissible $n$.

## 2. Quadratic integers and two small ideals

This section gives the changes to the lattice method of §16 of the source manuscript. Work in the maximal order $\mathcal O=\mathbb Z[\omega]$ of $\mathbb Q(\sqrt{-D})$. Set $s=1$ for $D\equiv3\bmod4$ and $s=0$ otherwise. When $s=1$ take $\omega=(1+\sqrt{-D})/2$ and otherwise $\omega=\sqrt{-D}$. Its trace is $s$. Put
$$
g=\begin{cases}2& n\text{ odd and }s=1,\\1&\text{otherwise},\end{cases}
\quad
\beta=\frac{1+h\sqrt{-D}}g,\qquad N(\beta)=\frac{n+1}{g^2}.
$$
In the $g=2$ case $h$ is odd. For even $n$ and $s=1$, $h$ is even. These conditions ensure integrality in all cases.

No rational prime divides $\beta$ as an element of the order. Its trace is 1 or 2, and when the trace is 2 its norm is odd except in the odd-center case $D=1\bmod4$, where the norm is $2\bmod4$. Hence the ideal $(\beta)$ has at most one prime ideal above each rational prime in its norm, of residue degree one. Indeed an inert factor, a conjugate pair, or two copies of a ramified factor would give a rational divisor. The following list removes the possible exceptional exponent one in the norm by an ideal $I$ of norm $e$. Denote $(e,z+\omega)$ by $I(e,z)$.

* Odd center and $D=1\bmod4$ require $I(2,1)$.
* Odd center and $D=3\bmod8$ give odd norm, hence $I=\mathcal O$.
* Odd center and $D=7\bmod8$ allow $\mathcal O$, $I(2,0)$ or $I(2,1)$. After division by 4 an exponent one at 2 is possible, or the whole exponent can be represented by twos and threes.
* For $2\parallel n$ in the three-term problem, take $\mathcal O$.
* For four terms, if $D=1\bmod3$ use $\mathcal O$. For $D=2\bmod3$ take either $I(3,-1)$ or $I(3,1-s)$. Indeed $n=D h^2$ is a unit modulo 3, so these cases are distinguished by $n=4,5\bmod9$ respectively. The displayed choices give the two roots of the quadratic relation for $\omega$ modulo 3, with the sign convention $z+\omega\in I$.

With $I$ chosen appropriately,
$$
(\beta)=I X^2Y^3
$$
for integral ideals $X,Y$. Every exponent at least two is a sum of twos and threes. We do not need to impose squarefreeness of $Y$ on the search.

Choose an ideal $J$ of smallest positive integral norm in the inverse class of $XY$. Write $a=N(J)$. Minimality makes $J$ primitive, hence $J=(a,x+\omega)$ as a lattice. To see the latter assertion, a common divisor of all second coordinates would divide every first coordinate too, by multiplication by $\omega$. The horizontal generator is then $a$ by the index. Translate $x$ so $|u|=|2x+s|\le a$. Conjugating all ideals and elements if necessary makes $u\ge0$ without changing the real target. All choices of $I$ are closed under this operation.

Let $c=N(x+\omega)/a$. This is an integer. Since $(x+\omega)\bar J/a$ is integral in the inverse class, whose minimum is also $a$ by conjugation, we have $c\ge a$. Thus
$$
0\le u\le a\le c,\qquad
4ac-u^2=\begin{cases}4D&s=0,\\D&s=1.\end{cases}
$$
In particular $a\le\sqrt{4D/3}$. The programs enumerate $a,u,c$ in these bounds with $u=s\bmod2$ and reconstruct $D$. For $D=2\bmod4$, $4\mid a$ is impossible because $ac=D+(u/2)^2$.

The ideals $XJ^3\bar I$ and $Y\bar J^2 I$ are principal by the two class relations. Choose generators $t,v$. Their mixed product generates the ideal of $a^6 e^2\beta$. Multiplication of $t$ by a unit and $v$ by its inverse allows exact equality. Thus we search
$$
t\in J^3\bar I,\quad v\in\bar J^2 I,\quad
t^2v^3=a^6 e^2\beta,\quad
q_t=\frac{N(t)}{a^3e},\quad q_v=\frac{N(v)}{a^2e},\quad
q_t^2 q_v^3=\frac{n+1}{g^2e}.
$$
All mixed products of two elements of the first lattice and three of the second lie in $a^6e^2 I$. After division by $a^6e^2$ their real part for $s=0$, or trace for $s=1$, is integral. The target up to sign is 1 except for four terms with $s=1$, where the trace target is 2. Both generating vectors must be primitive in their lattices, since a nontrivial integer divisor of the coordinates would make the target divisible by a square or cube.

## 3. The finite enumeration

The code forms the two lattices by multiplying ideal generators. The index is known, and that integer times $\mathcal O$ is contained in the ideal. The Euclidean algorithm on the second coordinates keeps one lift of their gcd, reducing its first coordinate modulo the index. The first horizontal step equals the index divided by that gcd. Gauss reduction gives a basis in which the normalized norm is
$$
Q(j,l)=A j^2+Bjl+C l^2,\qquad C\ge A\ge-B\ge0.
$$
The programs check the determinant and discriminant. In the even-center code the mixed products are divided in two stages using $(J^3\bar I)(\bar J^2 I)=a^2eJ$.

The smaller norm $m$ is at most $\lfloor ((M+1)/(g^2e))^{1/5}\rfloor$. For this bound the fifth root is corrected by integer comparisons. Enumerate $(1,0)$ and all $l>0$ with $(4C-A)l^2\le4m_{\max}$, scanning $j$ both ways from the vertex $-Bl/(2A)$. This covers primitive vectors up to sign by completing the square. Search both orderings, using the long degree $r=3$ when $t$ is short or there is a tie and $r=2$ when $v$ is strictly shorter. The long norm bound may be rounded up to a power of two by rounding the numerator up and $m$ down in the inequality $m^{5-r}q^r\le(M+1)/(g^2e)$. The last comparison uses the actual integers.

The short norm is coprime to $D$. It is odd when the center is even, or when $e=2$ in the odd-center cases, or when $D=3\bmod8$ and the center is odd. In the $2\parallel n$ case with $r=2$, $m-1\equiv D\bmod8$ since $h$ is odd. The four-term case requires $(m,6)=1$. For $r=3,e=1$ the equation modulo 9 requires $m\equiv\pm2\bmod9$ since a unit cube is $\pm1$ and only 4 of the two residues $\pm5$ is a square. When $r=2,e=3$, reduction after division by 3 gives $m=2\bmod3$. For $r=2$ we have $n=e m-1\bmod8$. This is 0 or $D\bmod8$ for even $D$, and 0 modulo 4 for odd $D$.

For a fixed short vector the real part or trace on the other lattice gives an integral binary form of degree $r$ with integral mixed coefficients **before** binomial multipliers. Start with the reduced basis rays $u,v$ of this other lattice, including their sum, splitting the half-plane up to sign into the three cones between $u,u+v,v$ and between $u,-v$. Each cone has determinant of absolute value one in lattice coordinates and nonnegative norm polarization by reduction. Recursively inserting the sum of the endpoint rays covers every primitive interior vector. This follows from subtractive Euclid on its positive coefficients in the cone. The sum has least interior norm, so stop when that norm exceeds the upper bound. The mixed coefficients on child cones follow by multilinearity.

If the mixed coefficients have one weak sign, the form cannot attain absolute value 1 in the interior. If only one endpoint coefficient were nonzero, it would be a power of a linear form, impossible since the real part of a nonzero complex scalar times a nondegenerate complex linear form to degree $r$ has $r$ distinct real projective roots. An interior mixed coefficient has binomial multiplier at least two. For target 2 a solution with one weak sign is possible only at the sum of the two rays. Indeed equality with positive integer coordinates either uses both endpoint terms of size one or a mixed term involving both coordinates. The program checks that sum in the trace-2 case.

The search runs used Apple clang with signed overflow traps, assertions, 64- and 128-bit signed arithmetic and checked 256-bit unsigned arithmetic. There is no cut on the depth of the cone recursion. The arithmetic choices and all the pruning conditions are part of the computational claim and should be independently reviewed.

## 4. Output and checks

All three searches finished. The logs contain one summary per value of $a$ and all candidate records.

| Case | Rows | Reduced ideals | Ideal and twist pairs | Short-vector calls | Raw hits | Distinct centers |
|---|---:|---:|---:|---:|---:|---:|
| Odd center | 2,033 | 467,132,956 | 746,592,978 | 17,078,267,341 | 188 | 54 |
| $2\parallel n$ | 1,847 | 210,463,814 | 210,463,814 | 2,352,055,898 | 23 | 12 |
| Four terms | 5,316 | 4,037,758,730 | 6,727,900,003 | 49,657,356,614 | 16 | 5 |

In both three-term searches every distinct center has an odd prime of exponent one in $n-1$. For four terms the other unchecked members are $n-1$ and either $n+2$ or $n-2$. Each of the five distinct centers has a prime of exponent one greater than 3 in the block. In increasing order of center the witnesses are $227,79,17,13,7$. The verifiers check these directly. The one large primality check for $201994208413931878801$ in the second run uses a Lucas certificate with a complete factorization of the predecessor. Other witnesses use trial division.

| Case | Search | Record | Witnesses | Verifier |
|---|---|---|---|---|
| Odd | [C++](../../certificates/prime-birth/odd_powerful_product.cpp) | [Rows](../../certificates/prime-birth/powerful-product-records/three.log.txt) | [List](../../certificates/prime-birth/powerful-product-records/three.witnesses.txt) | [Python](../../certificates/prime-birth/odd_powerful_verify.py) |
| Twice odd | [C++](../../certificates/prime-birth/twice_powerful_product.cpp) | [Rows](../../certificates/prime-birth/powerful-product-records/twice.log.txt) | [List](../../certificates/prime-birth/powerful-product-records/twice.witnesses.txt) | [Python](../../certificates/prime-birth/twice_powerful_verify.py) |
| Four | [C++](../../certificates/prime-birth/four_powerful_product.cpp) | [Rows](../../certificates/prime-birth/powerful-product-records/four.log.txt) | [List](../../certificates/prime-birth/powerful-product-records/four.witnesses.txt) | [Python](../../certificates/prime-birth/four_powerful_verify.py) |

The even searches share [the lattice arithmetic](../../certificates/prime-birth/powerful_lattice.hpp). From the repository root the inexpensive checks are

~~~sh
src=certificates/prime-birth
records="$src/powerful-product-records"
python3 "$src/odd_powerful_verify.py" "$records/three.log.txt"
python3 "$src/twice_powerful_verify.py" "$records/twice.log.txt"
python3 "$src/four_powerful_verify.py" "$records/four.log.txt"
~~~

They verify the arithmetic and the listed candidates, including row order and the reported divisors. The row summaries cannot by themselves prove that nothing was skipped. To rerun the searches with Boost headers installed at the indicated location, use the following. Adjust the compiler and include path as needed. The full runs require substantial CPU time.

~~~sh
work=$(mktemp -d)
src=certificates/prime-birth
for name in odd twice four
do
  /usr/bin/clang++ -std=c++20 -I/opt/homebrew/include -O3 -march=native \
    -ftrapv -Wall -Wextra "$src/${name}_powerful_product.cpp" -o "$work/$name"
  python3 "$src/${name}_powerful_direct.py" "$work/$name" 46
  python3 "$src/${name}_powerful_run.py" "$work/$name" "$work/$name-run" -j 2
  python3 "$src/${name}_powerful_verify.py" "$work/$name-run/all.txt"
done
~~~

The production four-term run used workers from both ends of the same row ranges, with identical checks and a final ordered merge. The procedure above reproduces the rows in ascending order. The direct small tests require NumPy. At $nb^3\le2^{46}$ the [odd](../../certificates/prime-birth/odd_powerful_direct.py), [twice](../../certificates/prime-birth/twice_powerful_direct.py) and [four-term](../../certificates/prime-birth/four_powerful_direct.py) direct enumerations matched the lattice outputs on respectively 14, 2 and 1 distinct candidates. A [separate geometry check](../../certificates/prime-birth/powerful_geometry_checks.py) on temporary copies with weaker restrictions gave 657 odd and 88 four-term matches, exercising classes and twists absent in the final candidate lists. Its parameters were the compiler above, sanitizer mode, $D\le12000$ and 30 bits. The test copies are separate from the production binaries.
