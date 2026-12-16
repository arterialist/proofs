# Current RH research status

**17 December 2026 update.** RH has since been proved outside this project. See the [independent checks](https://math.mit.edu/~drew/shortgrh/) and the [December comparison of the proofs](reviews/literature/alpoge-openai-arithmetic-2026-12.md). The historical record below describes what this project's own approach could establish. A missing estimate in that approach is a separate issue. The [new research notes](building-blocks/successor-and-division/README.md) use RH as a theorem.

Updated 24 September 2026. Counting by $n\mapsto n+1$ and multiplicative factorization motivate the arithmetic objects here. The remaining problem is a quantitative bound for their complete signed error. An identity describing that error is not such a bound.

## Checked results and their scope

- [Bounded-height zero exclusion](formalization/BuildingBlocks/RiemannZetaRatioSurplus.lean) proves in Lean that $\zeta(s)\ne0$ when $\operatorname{Re}(s)>1/2$ and $0<\operatorname{Im}(s)\le7.465$. This is formalization progress on a classically known zero-free range.
- The [completed-zeta decomposition](formalization/BuildingBlocks/RiemannZetaPoleDominanceTheorem.lean) and [reflection identities](formalization/BuildingBlocks/RiemannZetaDisplacementReflectionAntisymmetry.lean) are exact identities. They do not establish an additional high-frequency zero-free region.
- [RH criteria and consequences](formalization/BuildingBlocks/RiemannZetaMasterGrandUnification.lean) organize equivalent predicates and conditional implications. The high-frequency Fredholm/trace interfaces still require the decisive estimates as fields. No instance supplying those estimates has been established by these modules.
- The [critical sign criterion](formalization/BuildingBlocks/ActualCriticalSignCriterion.lean) verifies one conditional implication in Lean: eventual nonpositivity of the actual arithmetic observable $W(x)$ implies RH. The [one-sided growth criteria](building-blocks/zeta-and-zeros/actual-critical-growth-criterion-and-lower-excursions.md) (31 October 2026) weaken the premise to $W(x)\le C x^{3/2}\log^2 x$ eventually, for any real $C$ (any majorant whose tail Mellin transform continues past $\operatorname{Re}s=1/2$ works), and show that the mirror premise $W(x)\ge -Cx^{3/2}$ would also imply RH. The same Landau argument, followed to the pole at $s=1/2$, proves unconditionally that $W(x)<-Cx^{3/2}$ for arbitrarily large $x$, for every $C$, and, with the double pole of $\sum_p(\log p)^2p^{-2\sigma}$ at $\sigma=1/2$ formalized, that $\liminf W(x)/(x^{3/2}\log^2x)\le-1/6\le\limsup W(x)/(x^{3/2}\log^2x)$, the exact constant of the RH main term from both sides, and likewise $\liminf (W+\tfrac16x^{3/2}\log^2x)/(x^{3/2}\log x)\le 8/9-\gamma/3\le\limsup$ for the second-order term ($\gamma$ Euler's constant); every zero $\rho=1/2+i\gamma_0$ on the line pushes these two limits apart by at least $|\zeta(1+i\gamma_0)|/|\rho(\rho+1)|$ (`line_amplitude`, using the analytic continuation of the same-prime series across the line in `SamePrimeContinuation`). The criteria hold at every level $\theta\in[1/2,1)$: a one-sided bound $\pm W(x)\le Cx^{1+\theta}$ eventually excludes all zeros with $\operatorname{Re}\rho>\theta$, so a zero at $\beta>1/2$ forces two-sided oscillation of $W$ of exact order $x^{1+\beta}$, with $\limsup W/x^{1+\beta}=+\infty$ and $\liminf=-\infty$ (`sharp_oscillation_of_zero`, by positivity of the Laplace transform on vertical lines), and if RH fails then $W/(x^{3/2}\log^2x)$ is unbounded in both directions (`log_oscillation_of_not_RH`). So the open premise of this criterion is exactly a one-sided upper bound of main-term size; nothing here proves it, and under RH it is expected to hold.
- The bounded-height method has a structural ceiling. It refutes a zero on a band of heights by a majorant of $\operatorname{Im}\Lambda_0(s)/((2\sigma-1)t)$, and $\operatorname{Im}\Lambda_0(s)/((2\sigma-1)t)-1/|s(s-1)|^2=\operatorname{Im}\Lambda(s)/((2\sigma-1)t)$. A refuting majorant can exist only where $\operatorname{Im}\Lambda(\sigma+it)<0$ just right of the critical line, that is, where $\Lambda(1/2+it)$ increases in $t$. The [numerical check](certificates/ratio_deficit_sign_ceiling.py) locates the first turning point near $t\approx15.38$, after the first zero at $14.1347$; past it the method cannot work for any bound, and the current majorant $1/(424t)$ stops at $7.5$. Extending this method above $7.465$ is formalization of a classically known range only.

## Signed prime remainder

The [reciprocal-prime estimate](building-blocks/weil-and-spectral/actual-reciprocal-prime-high-cofactor-saving.md) bounds a small-prime prefix. The [cutoff transfer](building-blocks/weil-and-spectral/actual-proper-cofactor-dirichlet-dual-cancellation.md) controls the omitted cofactor tail and the combined prime row plus truncated proper-cofactor head by $O(T^{-(29-14\lambda)/60})$, for $2<\lambda<29/14$ and the specified cutoff.

For the separate prime row, the [three-dimensional Möbius-tail estimate](building-blocks/weil-and-spectral/actual-mobius-tail-three-dimensional-saving.md) applies Robert and Sargos' monomial exponential-sum theorem to the exact weighted Poisson expansion. Using the theorem in the dual factor orientation moves the controlled cutoff from
\[
H T^{(29-14\lambda)/116}
\quad\text{to}\quad
H T^{(7-3\lambda)/15}
\]
with a fixed power saving. More generally, for every fixed
\(0<\eta<(14-6\lambda)/15\), the cutoff may be taken as
\(HT^{(14-6\lambda)/15-\eta}\), with saving
\(T^{-\min\{(29-14\lambda)/60,\eta/4\}}\).
Equivalently, it writes the prime row as the Möbius tail beyond the larger
cutoff plus a power-decaying error. The farther tail remains uncontrolled.
The [Bourgain and dual-trilinear extension](building-blocks/weil-and-spectral/actual-mobius-tail-bourgain-dual-saving.md)
replaces the Type I third-derivative exponent by Bourgain's exponent pair while
retaining the dual Type II estimate. It moves the analytic endpoint from
\(d_\dagger=(9\lambda-1)/15\) to
\((126\lambda-13)/210\); a fixed-margin cutoff
\(K_B=T^{(84\lambda-9)/140}\) has a power-saving prefix estimate. The
[Bordellès trilinear extension](building-blocks/weil-and-spectral/actual-mobius-tail-bordelles-saving.md)
keeps that Bourgain Type I estimate and replaces Type II by Bordellès's
reciprocal three-variable bound, moving the endpoint to \(4\lambda/7\).
The [Cao--Zhai large-sieve extension](building-blocks/weil-and-spectral/actual-mobius-tail-cao-zhai-large-sieve-saving.md)
uses their stronger estimate on nearly balanced Type II rectangles and the
Bordellès estimate away from balance. This moves the endpoint to
\((3\lambda+1)/6\). The concrete cutoff
\(K_D=T^{(3\lambda+1)/6-1/420}\) has a power-saving prefix estimate, and
the [rectangle-wise Robert--Sargos--Bordellès hybrid](building-blocks/weil-and-spectral/actual-mobius-tail-robert-sargos-bordelles-saving.md)
extends it further. The dual Robert--Sargos estimate controls rectangles near
balance, while Bordellès controls the separated range after an explicit
switch. The [three-factor prefix extension](building-blocks/weil-and-spectral/actual-mobius-k3-bottom-slice-saving.md)
then works inside the same original uncollapsed Vaughan Type II term. For
every fixed \(0<\kappa<(\lambda-2)/5\), it combines an unequal-aspect K=3
expansion with the published free-factor pruning theorem and moves the
complete prefix cutoff to
\[
K_F=T^{3\lambda/5-\kappa}.
\]
The inherited Bourgain Type I estimate remains power saving. The remaining
tail beyond \(K_F\) is the current open term. On each fixed
free-factor slice, the coefficient is
\((\mu*\mu)(q)-2(a*\mu)(q)\), and the cross term is not Bourgain Type I.
The corrected
[balanced-shell recombination](building-blocks/weil-and-spectral/actual-mobius-tail-balanced-hard-shell.md)
instead sums the free factor first: for \(m>U\),
\((a*\mu*1)(m)=a(m)=0\). Only after this exact cancellation does it
repartition the identity \(\mu=(\mu*\mu)*1\) into shells with coefficient
\((\mu*\mu)(q)\). This creates a new complete partition. The square-factor
and truncated-divisor estimates control one balanced region of that new
partition; the complementary regions have not all been bounded, so these
component estimates cannot yet be combined with the old fixed-slice bounds
to move the complete endpoint.

The [long-free-factor reduction](building-blocks/weil-and-spectral/actual-mobius-global-long-free-factor-reduction.md)
controls a larger part of that global partition. At
\(d=2(\lambda+1)/5+\delta\), Robert--Sargos Theorem 3 gives fixed-power
saving whenever
\[
 w\ge 2(4-\lambda)/10+2\delta+\theta,
\]
subject to the explicit nonempty-range and saving margins in the note.
Equivalently, it controls
\(v\le(3\lambda-2)/5-\delta-\theta\). The proof inserts the packet by
bounded-variation partial summation in the unweighted free factor. The
short-free-factor balanced blocks remain open, so this does not move the
complete pointwise endpoint.

At the three-fifths contact, the unconditional
[critical prime-fiber sampling estimate](building-blocks/weil-and-spectral/actual-mobius-critical-prime-fiber-sampling-saving.md)
controls the prime-prime subcomponent of the \(q=q'\) energy by
\(\mathcal E_=\ll T^\varepsilon P Q^4\), a full factor \(Q\) below its
unsaved \(P Q^5\) target. It retains the prime denominator, separated
packet weights, hard endpoints, both nonzero Poisson signs, and the
divisor-square norm of the collapsed coefficient. Cauchy in the coherent
\(q\)-sum spends exactly this gain, and the \(q\ne q'\) nonzero-alias
correlation remains unbounded. More fundamentally, the exact K=3 history
leaves two unweighted integer free factors, not prime variables. Its
one-nonunit histories cancel; the surviving all-unit contact sum has local
coefficient \(1\), and collapsing the two factors gives a restricted divisor
count. Composite values and repeated reduced fractions remain uncontrolled.
The theorem therefore bounds a thin prime-prime subcomponent and does not
move the complete Möbius-prefix endpoint.
The [dual row-entry estimate](building-blocks/weil-and-spectral/actual-mobius-critical-dual-k-row-entry.md)
gives the independent uniform bound
\(\mathcal G(k,k')\ll T^\varepsilon Q^3\sqrt P\) after the complementary
coefficient is removed by \(TT^*\). This improves the direct
\(Q^{7/2+\varepsilon}\) benchmark,
but Schur's test gives \(P^{3/2}Q^3\) and still loses \(\sqrt P\). The
complementary Möbius coefficient has already disappeared from this matrix,
so the lemma does not give \(\rho>0\) or extend the complete prefix. It too
is a prime-prime subcomponent estimate; it does not transfer to the
unrestricted integer free factors in the exact contact sum.

For the unrestricted integer contact, the
[smooth double-\(Q\) Gram estimate](building-blocks/weil-and-spectral/actual-mobius-double-q-dual-spacing-saving.md)
retains the outer product differences through a second Poisson transform.
With \(F=QG/P\), it proves
\[
\frac{|\mathcal J_G^\chi|}{P^3Q^3}\ll_\varepsilon T^\varepsilon
\left(\frac{F}{Q^2}+\frac1{Q^3}\right)
\]
for \(Q\le F\le Q^2T^{-\kappa}\). Exact inversion of
\(\sqrt u-\sqrt{u-g}\), followed by Erdős--Turán and the quadratic
second-derivative estimate, removes the earlier unit-spacing term. This
controls every smooth signed Gram block up to the alias-integrality endpoint
after overlap with the lower full-rank estimate.  For the canonical all-unit
residual, the
[fourfold high-block completion](building-blocks/weil-and-spectral/actual-mobius-double-q-fourfold-resonance-bound.md)
then reverses the alias transform, applies the \(B\)-process in the two
\(PQ\)-variables, and completes the two smooth \(P\)-variables.  For
\(Q^2\le F\le T^{1-\kappa}\), it proves
\[
\frac{|\mathcal J_G|}{P^3Q^3}\ll_\varepsilon T^\varepsilon
\left(\frac Q{P^2}+\frac{PQ^3}{F^2}+\frac1Q\right).
\]
The main ratio is \(Q/P^2=T^{\lambda-2}>1\).  Thus it sharply reduces the
high-block loss but does not control those blocks.  It also identifies the
remaining loss with nonzero product-resonance differences of width \(Q/P\).
The
[average-center sharpness theorem](building-blocks/weil-and-spectral/actual-mobius-high-resonance-count-sharpness.md)
shows that the count itself is best possible uniformly in the center:
coprime determinant families and pigeonholing give some integer
\(N\asymp Q^5\) with \(\gg Q^6/(PF)\) tuples in the two resonance windows.
The exponent ledger is Lean-checked and the counting proof is written.
Thus further gcd, unit-residual, or absolute sparsity refinements cannot
remove the \(Q/P^2\) loss; only cancellation in the actual Fourier kernels
or restricted divisor coefficients can do so.
Since the \(F\)-partition is introduced
after squaring, this result does not yet bound a linear subsum or move the
complete Möbius-prefix endpoint.

The unconditional
[free-factor pruning](building-blocks/weil-and-spectral/actual-mobius-tail-free-factor-pruning.md)
instead keeps the original sum
\(\sum_{r,s>U,t\ge1}\mu(r)\mu(s)L_{rst}(T)\). At
\(D=T^{d_*+\delta}\), its portion \(t\ge T^v\) saves a fixed power whenever
\(v>5\delta\), subject to the explicit hybrid margins, because one grouped
factor has exponent at least \((d+v)/2\). More sharply, a dyadic triple
\(r\asymp T^x,s\asymp T^y,t\asymp T^z\) is power-saving once
\(z+|x-y|>5\delta+8\eta\); the unresolved range is simultaneously close to
\(t=1\) and \(r=s\). In the residual small-\(t\) range,
the part with \((r,s)>T^\gamma\) is power-saving for
\(\gamma>(4-\lambda)/10+\delta\). The surviving block has small free factor,
small common divisor, and includes \(t=1\), \((r,s)=1\),
\(r,s\asymp D^{1/2}\). These reductions do not move the complete endpoint.
On the coprime primitive block, regrouping by \(n=rs\) gives the exact
coefficient \(\mu(n)d_{R,S}(n)\); every factorization in one product fiber
has the same sign, so cancellation must occur between distinct products.
The
[reciprocal short-shift reduction](building-blocks/weil-and-spectral/actual-mobius-reciprocal-short-shift-reduction.md)
expands the primitive \(t=1\) Poisson-mode mean square into its exact
two-point kernel. Its zero-resonance branch is coherent for
\(|h|\lesssim D/T\). Absolute summation bounds this core by
\(T^\varepsilon D^3/N\); on the remaining zero-branch range
\(D/T<|h|\lesssim D^2/N\), the geometric bound
\(D^2/(N|h|)\) gives the same total after harmonic summation. Thus the
entire nearest-integer-zero branch is \(O(T^\varepsilon D^3/N)\).
At the endpoint, the choice
\(\rho=(\lambda-1)/2\) lies above the strict correlation threshold and
below the absolute-bound ceiling by the same margin
\((\lambda+1)/10\). Thus the zero branch needs no Chowla cancellation.
For an integer center, an exact nonzero resonance between
\(n=ga\) and \(m=gb\), with \((a,b)=1\), forces \(ab\mid N\) and
\(g\mid (N/ab)(b-a)\). The divisor bound makes all such exact pairs
negligible; both divisibility statements are Lean-checked. Every nonzero
near-resonance residual is a multiple of \(\gcd(N,ab)\), so the part with
residual smaller than this gcd collapses to the exact branch; both residual
orientations are Lean-checked. After writing
\(N=cN'\), \(ab=cq\), and \(r=cs\) with \(c=\gcd(N,ab)\), the residual
quotient also satisfies \((s,q)=1\); both normalized orientations and the
gcd cancellation are Lean-checked. This unit condition alone supplies no
power saving: for prime \(q\) and \(1\le s<q\), it removes no residuals.
At the critical scales \(N=Q^5\), \(D=Q^3\), and \(L=P\), the current
absolute survivor bound is \(T^\varepsilon P Q^6\), while a usable estimate
must beat \(P Q^5\) by a fixed power of \(T\). The
[survivor audit](building-blocks/weil-and-spectral/actual-mobius-unit-residual-survivor-audit.md)
records the exact sum, exponent window, Kloosterman-fraction comparison, and
fast falsifier. The surviving near-resonance branches remain open, as does any
transfer from integer to prescribed real centers. After normalization,
the diagonal also requires \(\eta<(3\lambda-2)/10\). The finite
expansion, diagonal, reciprocal gap, coherence scale, and zero-branch
exponent margins are Lean-compiled; no estimate for the complete nonzero
resonance contribution is known.
For the exact swapped tail, the
[almost-all-center estimate](building-blocks/weil-and-spectral/actual-mobius-tail-almost-all-center-small-n.md)
uses the 2026 Matomäki--Radziwiłł--Shao--Tao--Teräväinen maximal
short-interval theorem without unioning its exceptional sets. Averaging the
packet center gives cancellation, on average with prefactor
\(T^{\lambda/2-1}\), for outer variables
\(n\le T^z\) when
\(z<\lambda-(2/3-\epsilon)^{-1}\). At \(\lambda=2\) this approaches
\(z<1/2\) and tends to zero outside a relative
\(O((\log T)^{-M})\) exceptional set of real centers. For fixed
\(\lambda>2\), the displayed prefactor grows, so this is only logarithmic
cancellation relative to the absolute bound, not an \(o(1)\) estimate.
The complementary larger-\(n\) range remains uncontrolled.
The [reciprocal center-average estimate](building-blocks/weil-and-spectral/actual-mobius-reciprocal-center-average-saving.md)
works before Vaughan decomposition, so its coefficient is the original
\(\mu(m)\). For a dyadic shell \(m\asymp D\), it proves
\[
 \left(X^{-1}\int_X^{2X}|S_D(N,T)|^2\,dN\right)^{1/2}
 \ll (\log T)^C\left(\sqrt{D/X}+D/\sqrt{TX}\right).
\]
At \(X=T^2\), dyadic summation controls every fixed prefix
\(D\le T^{3/2-\eta}\) for almost all real centers. This extends the
repository's center-averaged prefix beyond its pointwise \(T^{6/5}\)
cutoff, but the transition shell at \(T^{3/2}\), the remaining tail, and
the translation to the prescribed center remain open.
The [critical-window estimate](building-blocks/weil-and-spectral/actual-mobius-critical-window-log-saving.md)
now treats that exact transition shell. Using the maximal untwisted Möbius
estimate stated after MRSTT equation (1.7), it proves for every fixed
\(B>0\)
\[
 X^{-1}\int_X^{2X}|\mathcal S_{T^{3/2}}(N,T)|\,dN
 \ll_B(\log T)^{-B}.
\]
This includes the logarithmic cofactor weight and every prime power. It is
still an almost-all-real-centers result. The complementary shells and the
translation to the prescribed center remain open.
Independently, the
[Selberg mean-square estimate](building-blocks/weil-and-spectral/actual-prime-packet-selberg-almost-all-center.md)
controls the complete prime row, with every \(\Lambda(p^j)=\log p\), over
real packet centers:
\[
 \left(N_0^{-1}\int_{N_0}^{2N_0}|P_1(N,T)|^2\,dN\right)^{1/2}
 \ll \frac{\sqrt{N_0}}T
 \exp\!\left[-c\left(\frac{\log N_0}{\log\log N_0}\right)^{1/3}\right]
 +\frac{(\log N_0)^2}{T}.
\]
At \(N_0=T^2\) this tends to zero outside a stretched-exponentially
sparse set of real centers. For fixed \(\lambda>2\), the prefactor
\(T^{\lambda/2-1}\) grows. The elementary packet upper-bound scale for a
fixed zero with \(\beta<1\) is smaller than this envelope by the power gap
\(T^{\lambda(\beta-1)}\), so the envelope is weaker than RH scale. The
often-quoted stronger Saffari--Vaughan
variance of order \(hX\log^2(2X/h)\) is explicitly conditional on RH and is
not used.
The discarded approximate-functional-equation argument still does not bound
the complete signed zero sum.

The [dual exponent module](formalization/BuildingBlocks/DualDirichletOfflineDecay.lean) proves real-power algebra. A classical bound for one short dual Dirichlet polynomial is distinct from a uniform estimate for the complete arithmetic expression. The [power-model identity](formalization/BuildingBlocks/ActualCofactorSpectralNeutralization.lean) $T^\varepsilon T^{-\varepsilon}=1$ does not establish exact cancellation of actual zeta scattering factors. A fixed positive power $T^\delta$ eventually exceeds $\log T$; it cannot be treated as a logarithmic error by choosing a small fixed $\delta$.

Earlier [microcluster](building-blocks/weil-and-spectral/actual-weil-offline-microcluster-mass.md) and [sampling](building-blocks/weil-and-spectral/actual-annulus-sobolev-zero-sampling.md) estimates constrain selected zero configurations or exceptional sets. They do not exclude an isolated off-line zero.

## Other unconditional bounds

The [full factorial clock](building-blocks/factorial-and-renewal/factorial-full-clock-pnt-subquadratic.md) satisfies $Q_N=o(N^2)$ and $|W_N|=o(N^2)$ by the classical PNT. Its RH consumer needs the much stronger one-sided $W_N\ll_\varepsilon N^{1+\varepsilon}$. The [coarse primitive envelope](building-blocks/prime-distribution/coarse-primitive-chebyshev-envelope-dyadic-falsifier.md) is $S_X\le(91/60)(4\log2-1)^2X^5$ by Chebyshev; the missing exponent is $4+\varepsilon$. These are written classical-input consequences, not new published zeta-frontier bounds.

## Displacement correction

With $s=\sigma+it$, $d=\sigma-1/2$, and $\Lambda(s)=\pi^{-s/2}\Gamma(s/2)\zeta(s)$,

$$
D_\sigma(t)=\frac{2d(1/4-d^2)}{|s(s-1)|^2}+2d\Re\Lambda(s)-t\Im\Lambda(s).
$$

For fixed $0<d<1/2$, its leading coefficient is positive: $t^4D_{1/2+d}(t)\to2d(1/4-d^2)$. The negative coefficient reported earlier resulted from using the wrong theta weight. Eventual positivity for a fixed real part is not positivity everywhere and does not exclude zeros.

Further progress requires an independently proved estimate for the actual signed expression. Conditional results should state their inputs directly in the result and its source file.
