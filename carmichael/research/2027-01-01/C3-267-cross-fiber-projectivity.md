# C3-267 — Cross-fiber projective rigidity and a quadratic rational-graph lemma

Research note, 1 January 2027. This identifies a limit on coherent four-label overlaps **between two different actual fibers**; it is not a global high-codegree estimate. Throughout a ranges over a dyadic interval of length O(A), m≈M, q=bc≈B², A≲B and A≪q. All fixed rational data in the note have polynomial height in X. The genuine full-k identity gives a|(qm+s), and k=fm+(s/q)(m+f)+1/q, f=1/a.

## Quadratic rational-graph lemma

For any one actual fiber, the number of neighbors with m=N(a)/D(a) for a prescribed rational function represented by numerator and denominator of degrees at most two is O_ε(X^ε). Ignore any poles, or allow at most two exceptional a at points where an unreduced identity vanishes identically. After clearing denominators and polynomial cancellation, if D is nonconstant it is a nonzero integer polynomial coprime over Q to N. A Bézout identity shows the integer D(a) divides a fixed nonzero polynomial-height integer whenever N(a)/D(a) is integral. Divisor bounds and the bounded degree of D give the claim.

Otherwise m=P(a) is a rational polynomial of degree at most two. Let H be the least common positive denominator of its coefficients. At all admitted labels, a divides H(qP(0)+s); this follows by reducing H(qP(a)+s) modulo a. If that integer is nonzero the divisor bound applies. In the exceptional case P(0)=−s/q one has q|H. The integer-coefficient polynomial J=H P is primitive at every prime dividing H. For p^e||H, any allowed a satisfies p^e|J(a). There can be at most two distinct residue classes of such a modulo p^{ceil(e/2)}. Otherwise choose representatives in three different classes and use quadratic Lagrange interpolation for J. Each product of two denominator differences has p-adic valuation at most 2(ceil(e/2)−1)<e, so each interpolation term has all coefficients divisible by p in Z_p. This contradicts primitivity at p. Chinese remaindering shows that all allowed integers lie in at most 2^{ω(H)} classes modulo ∏p^{ceil(e/2)}≥sqrt(H)≥sqrt(q). Thus at most O_ε(X^ε(1+A/sqrt(q)))=O_ε(X^ε) labels occur. The proof includes rational linear and constant polynomials.

## Coherent overlaps between distinct fibers

Fix distinct unordered actual fibers (q,s),(q',s') and three common denominator labels whose triples are noncollinear in both fibers in the earlier sense. Their colors are t,t', where t=(v·qk)/(v·m) and t' is defined analogously with the same nonzero triple normal v annihilating 1,f. Fix an invertible rational Möbius map L(t)=(αt+β)/(γt+δ) of polynomial height, defined at this t, with L(t)=t'.

Consider a fourth common label. Require that the four-point projective maps of the earlier note be nonconstant and finite at the four sample points in each fiber. Require that at least three of the four omitted-triple colors correspond under L, including the fixed anchor triple. Then the two projectivities agree after composition with L at three distinct projective points, hence on the whole rational projective line.

Here is the resulting linear statement. In the two-dimensional quotient of Q⁴ by the span of the two columns 1,f, the projected columns of (m',q'k') are a single nonzero scalar κ times the projected columns of (γqk+δm, αqk+βm). This follows by evaluating all linear functionals annihilating 1,f: two full-rank ratio maps represented by linear pairs define the same Möbius map only when their two matrices differ by a common scalar. Hence
    m'=κ(γqk+δm)+B+C f,
    q'k'=κ(αqk+βm)+D+E f.
All five coefficients are fixed from the three baseline labels, independently of the fourth. Indeed their normal does not annihilate γqk+δm because γt+δ≠0. Applying that normal determines κ from the first relation; then the two affine coefficients in each relation are determined by two distinct f values, with consistency on the third guaranteed by the matching baseline color.

On substituting qk=(qf+s)m+s f+1 and q'k'=(q'f+s')m'+s'f+1, one obtains P(f)m=G(f), with deg G≤2 and, up to the fixed nonzero κ factor,
    P(f)=(q'f+s')[γ(qf+s)+δ]−α(qf+s)−β.
If P is not identically zero this is a rational function of a of numerator and denominator degrees at most two, with at most two pole/indeterminacy exceptions. The quadratic graph lemma bounds the possible fourth labels by O_ε(X^ε).

The only case with P identically zero is γ=0, αq=δq', β=δs'−αs, giving the intrinsic affine map L_nat(t)=s'+(q'/q)(t−s). Here the first relation says m'=κ₀ m+B+C f. The remaining equation after substitution has degree at most two in f and vanishes at the three anchor labels, so it vanishes identically. Its quadratic coefficient forces C=0. If B≠κ₀ s/q−s'/q', the two divisibilities a|(qm+s), a|(q'm'+s') imply that a divides a fixed nonzero polynomial-height integer after a rational linear combination and coefficient clearing. If B=κ₀ s/q−s'/q', then m'+s'/q'=κ₀(m+s/q). Writing κ₀=l/k in lowest terms, two baseline labels with their distinct m and m' values give |k|,|l|≪M. But k s'/q'−l s/q is an integer, forcing q/gcd(q,q') | l and q'/gcd(q,q') | k. Thus this final exception cannot occur whenever max(q,q')/gcd(q,q') exceeds a sufficiently large constant times M.

Conclusion: for two actual fibers with sufficiently small product gcd, a fixed common baseline triple and a fixed matching rational projectivity admit only divisor-many fourth extensions with three matched finite colors in generic four-tuples. For a non-intrinsic projectivity the small-gcd requirement is unnecessary. In particular the identity transformation between genuinely distinct unordered fibers is non-intrinsic. The projectivity can vary with the fourth label; the result alone gives no bound on all non-coherent overlaps. It is not legitimate to assume independent colors or force matching colors from common denominator labels.
**Independent review:** Review15 passed the fixed-projectivity extension theorem and its exact small-product-gcd hypothesis; Review14 independently checked the quadratic rational-graph lemma. Coordinating review passed. The intrinsic map exception requires the stated stronger product-gcd condition, not merely every previously surviving row. No general color-matching or aggregate claim.


## Stronger polynomial-graph corollary using both integer levels

The graph lemma above actually holds for any fixed rational graph with numerator and denominator degrees at most **four**. More generally a fixed polynomial m=P(a) of any fixed degree d≥1 gives at most O_{d,ε}(X^ε(1+A/q^{2/d})) neighbors; a rational function with nonconstant denominator after cancellation remains subject to the stronger divisor bound regardless of the fixed degree. These statements are only for polynomial-height rational graphs, not arbitrary implicit curves.

Only the exceptional case P(0)=−s/q needs strengthening. In it the exact second digit is also polynomial in the same argument:
    K(a)=(P(a)+s/q)/a+(s/q)P(a)+1/q,
with degree at most d, taking integral values k at the neighbors. If p₁ denotes the coefficient of a in P, then K(0)=p₁−s²/q²+1/q. For every prime ℓ^e||q the quantity −s²/q² has valuation −2e. Either p₁ already has denominator exponent at least 2e, or the other two terms cannot cancel that valuation in K(0). Therefore the joint denominator H of *all* coefficients of P and K is divisible by q². For each ℓ^h||H, one of HP and HK is an integer-coefficient polynomial with an ℓ-unit coefficient. Every admissible a is its root modulo ℓ^h. If d+1 such inputs represented distinct classes modulo ℓ^{ceil(h/d)}, then every Lagrange denominator, a product of d differences, would have valuation at most d(ceil(h/d)−1)<h. Interpolation would make all coefficients ℓ-divisible, a contradiction. The permitted a occupy at most d^{ω(H)} CRT classes modulo ∏ℓ^{ceil(h/d)}≥H^{1/d}≥q^{2/d}. Counting in an interval of size O(A) proves the claim, and for d≤4 we have A≲sqrt(q)≤q^{2/d}. Degree zero is already covered by injectivity. This corollary is not needed for the cross-fiber quadratic elimination above.

Independent internal audit: the cross-fiber projectivity argument (including the intrinsic-map exception) and the quartic-graph extension were each independently checked. No claim of external peer review or literature novelty.

**Addendum review:** Review15 and coordinating review verified the joint denominator q² and degree-d root class estimate. The result remains restricted to a prescribed rational graph.


## A three-label test for the natural color transform

On one sorted triple with noncollinear m-values let α_f=(t_f−s_f)/q_f. In the gap notation a₂−a₁=hx, a₃−a₂=hy, gcd(x,y)=1, the full-k projection gives
    α_f=[yD₁−(x+y)D₂]/[a₁yD₁−a₂(x+y)D₂].
The denominator is nonzero. This is an invertible linear-fractional function of the ordinary projective direction [D₁:D₂], since a₁≠a₂ and x,y>0. If α_f=α_g, then D_f and D_g are parallel. Suppose they differ. As noncollinear m-rows they are not parallel to F, so their translated directions D_f+F and D_g+F are distinct. The earlier angular determinant estimate and direct expansion give simultaneously
    Q²/d ≲ |det(D_f+F,D_g+F)|=|det(F,D_g−D_f)| ≪ M/A,
where d is the denominator of F. Since d≤O(A³), this is impossible whenever A²M/Q² is sufficiently small, in particular on the balanced/adjacent and historical hard rays. Hence equal α forces exactly the same difference row D. Conversely equal D gives equal α. Each D occurs for divisor-many actual fibers. This establishes a sparsity test at the level of the shared triple itself, without choosing a fourth label or assuming pairwise product coprimality. It does not bound the number of distinct normalized slopes; indeed large codegree requires many such slopes.


**Removal of the intrinsic exception on the hard scales.** When A²M/Q² is sufficiently small, the hard-scale three-label test above strengthens the theorem for the intrinsic L without any restriction on gcd(q,q'). A matched anchor under L_nat has α_f=α_g, hence D'=D. In the only potentially non-divisorial case of the intrinsic comparison m'=κ₀m+B, the anchor forces κ₀=1 and B is an integer. Equality B=s/q−s'/q' is then impossible for different unordered fibers: both reduced fractions lie strictly between zero and one, so an integer difference forces equality, then q=q', s=s', and the same unordered factor pair. All other B were already covered by the fixed nonzero divisor. Thus the fourth-extension bound holds for every pair of distinct unordered fibers on the hard scales. The three-color matching and fixed-projectivity requirements remain essential.

**Addendum review:** Review14 independently verified the determinant product divisibility, parallel-row contradiction and removal of the intrinsic exception, and coordinating review passed. Hard-scale condition A²M≪Q² is essential. No general matching or aggregate proof.


## Entire affine-projectivity family: The entire affine-projectivity family
Fix two distinct actual rows and the retained common baseline triple. Let ν be its primitive normal annihilating the two columns 1,f. Both ν·m and ν·m' are nonzero. Define λ=(ν·m')/(ν·m) and rational B0,C0 by the affine baseline identity m'−λm=B0+C0 f. These coefficients are uniquely determined by the three anchors, and of polynomial height.

For a fourth common label with both four-color projectivities nonconstant and finite at the four sample points, let L be their unique matching Möbius map, if present, between the four omitted-triple colors. In the quotient by 1,f, the column pair (m',q'k') is a scalar multiple of (γqk+δm, αqk+βm) when L(t)=(αt+β)/(γt+δ). This is the linear dual formulation of equality of projective ratios on at least three distinct points.

If L is affine (γ=0), the first column gives m'=λm+B0+C0/a at the fourth as well: taking the anchor normal determines its coefficient λ, and the two distinct anchor f-values determine B0,C0. Importantly this relation is independent of the affine slope or intercept of L.

If C0≠0, after clearing a fixed common denominator H, the identity H a m'=Hλ a m+H B0 a+H C0 gives a|H C0. This is nonzero of polynomial height, hence divisor-many possible a. If C0=0, the anchored difference vectors are parallel, so Section 1 gives λ=1. Then B0 is integer from anchor m,m'. At every fourth satisfying the relation, a divides qq'B0+q s'−q's, obtained by subtracting q'(qm+s) from q(q'm'+s'). That fixed integer is nonzero, because its vanishing would imply B0=u−u', impossible for distinct reduced fractions whose difference has modulus less than one. Thus the whole affine family together gives Oε(X^ε) fourth extensions per baseline and row pair; no affine-map catalogue or row-gcd mask is needed.

## Fixed-pole families: Fixed finite image of infinity, but other Möbius parameter arbitrary
Let t=(ν·qk)/(ν·m), t' similarly, and let D0,E0 be the uniquely determined rational baseline affine coefficients in q'k'−λ t'm=D0+E0 f. Retain λ,B0,C0 from Section 2. Suppose a fourth extension has a non-affine matched map with finite b=L(∞)=α/γ. Eliminate qk between the two quotient column relations to obtain q'k'−b m'=λ(t'−b)m+(D0−b B0)+(E0−b C0) f at all four labels. The coefficient of m comes from the baseline normal, so this relation depends only on b, not the other free map parameter.

Substitute the exact q'k' identity and multiply by a:
q'm'+(s'−b)a m'−λ(t'−b)a m=(D0−bB0−1)a+(E0−b C0−s').
By a|q'm'+s', clearing a fixed common denominator gives a dividing the cleared numerator of E0−b C0. For any fixed b of polynomial height with E0−b C0≠0, we therefore have Oε(X^ε) fourth extensions collectively across all maps with this image of infinity.

If C0≠0 there is exactly one candidate exceptional b=E0/C0; if C0=0 but E0≠0 none. In the remaining C0=E0=0 baseline case, the parallel-D obstruction gives λ=1,m'=m+B0 on anchors, and q'k'−t'm is constant there. Thus the three (m',k') pairs are collinear in the primed row. Such triples can be predeleted at cost Oε(X^ε R²) in any row of degree R: two distinct m' values determine k'=r m'+w, and the actual identity (r−u'−f)m'=u'f+1/q'−w makes m' a prescribed rational function of a of degree at most one. The quadratic rational-graph lemma proves divisor-many labels (pole at most one), independently of coefficients of polynomial height. Constant m' is excluded by injectivity. So in any sufficiently large fiber, retain ≫R³ triples avoiding this second collinearity as well, with the usual small-fiber deletion.

Apply the fixed-image argument with the rows reversed to fix c=L^{-1}(∞), obtaining at most one exceptional finite c for the retained baseline. Specifying both finite b,c, and a finite matching anchor t→t', determines a unique invertible projectivity (assuming nonempty matches; t≠c and t'≠b). The earlier fixed-map quadratic graph lemma then handles the possible double-exception case. Arbitrary varying b,c are not counted. The affine family from Section 2 handles the infinity case without fixing parameters.

**Addendum review:** all-affine families and fixed finite image/preimage of infinity, with their exceptional collinearity deletions, passed independent inspiration and coordinating review. Arbitrary varying non-affine maps remain uncontrolled.
