# C3-265 — Complete-k slopes across the triples of one actual fiber

Research structural note, 1 January 2027. This concerns the projected rational slope W/r used in the ordinary denominator-triple gap modulus. It proves sparse single-color extensions *within* a fiber and an exact cross-ratio identity. It does not bound a global count across different fibers.

## 1. Definitions

Fix an actual fiber (b,c), q=bc, s=b+c, λ=s/q, μ=1/q. Each neighbor has a positive denominator a, its short integer m and its full integer digit k. Write f=1/a. The exact formula is
    k=f m+λ(m+f)+μ.
Denote the fiber degree by R. The a labels are all distinct, and the m labels are all distinct: at fixed m, the necessary congruence a(ms+1)≡−s mod q has a unit coefficient and a unique residue a, since gcd(s,q)=1 and the a range has length less than q.

For a triple of distinct neighbors, let v be any nonzero rational three-vector annihilating both (1,1,1) and (f₁,f₂,f₃); it is unique up to nonzero scaling. If v·m≠0, its projected slope or “color” is
    t=q (v·k)/(v·m)=W/r.
This agrees with the normalized direction W and r of the gap-modulus note, and is independent of the scaling of v. Excluded triples v·m=0 are precisely the (f,m)-collinear triples. There are only O_ε(X^ε R²) of them in a fiber: at a fixed pair with distinct m, the line m=B+C/a has C≠0 and clearing denominators forces a to divide a fixed nonzero integer. All labels and constants recovered from a fixed number of witnesses have polynomial height. For an ostensibly arbitrary real t, the estimates below are vacuous unless it occurs; when it occurs it is a ratio of polynomial height.

## 2. Quantitative single-color sparsity

At most O_ε(X^ε R²) ordered triples in this fiber have any specified t. Indeed put α=(t−s)/q. The color equation and exact full digit give
    v·((f−α)m)=0.
This says that (f,(f−α)m) is collinear on the triple. Once two neighbors are fixed, their distinct f coordinates specify a line, so each possible third satisfies
    (f−α)m=B+C f,
where B,C are fixed rationals of polynomial height. If α≠0 this is (1−αa)m=Ba+C. Aside from the one possible pole, this nonconstant rational linear-fractional function takes integer values at divisor-many integers a: after clearing denominators it is (A₁+B₁a)m=C₁a+D₁, so the integer A₁+B₁a divides B₁D₁−A₁C₁≠0. If the function is constant there is at most one non-pole neighbor because the m values at this fiber are distinct. If α=0 then m=Ba+C. The reduced denominators of both B,C divide the nonzero difference of the pair's a labels, of magnitude less than q. Hence C≠−s/q, since s/q is in lowest terms. The full k identity gives a|(qm+s), so clearing denominators in m=Ba+C shows that a divides a fixed nonzero integer (the numerator after multiplying qC+s by a common denominator of B and C). This again gives divisor-many choices. Pair selection proves the claim.

## 3. Four-label projective transfer

Choose four distinct neighbors with all four triples noncollinear in (f,m), and denote by tᵢ the color of the triple omitting the i-th label. Put
    ωⱼ=1/∏_{ℓ≠j}(fⱼ−fℓ),
    M_h=Σⱼ ωⱼ fⱼ^h mⱼ,    K_h=Σⱼ ωⱼ fⱼ^h kⱼ   (h=0,1).
The elementary Lagrange identities Σωⱼ fⱼ^h=0 for h=0,1,2 show that the vector ωⱼ(fⱼ−fᵢ) over j is an allowable normal with i-th component zero. Consequently
    tᵢ=q (K₁−fᵢ K₀)/(M₁−fᵢ M₀).
The four denominators are nonzero by hypothesis. If this linear-fractional map is nonconstant, it takes the four distinct fᵢ to four distinct tᵢ and preserves their cross-ratio; for example,
    (t₁−t₃)(t₂−t₄)/[(t₁−t₄)(t₂−t₃)]
     =(f₁−f₃)(f₂−f₄)/[(f₁−f₄)(f₂−f₃)].
This identity itself is linear algebra, not an independent stochastic constraint.

If the map is constant, all four colors coincide. Fixing three of the four neighbors fixes that common t; fixing a pair among them then permits divisor-many fourth neighbors by the same affine-line argument of Section 2. Therefore the number of ordered four-tuples with all triples noncollinear and a constant projective map is O_ε(X^ε R³). Four-tuples containing a collinear subtriple also cost O_ε(X^ε R³) by Section 1. Thus high-degree fibers have a positive proportion of four-tuples on which the nonconstant projective transfer holds. The corresponding statement in the other incidence direction is separate: for a fixed denominator triple and a single t, the true-pair gap-modulus section controls the number of actual (b,c) in the large effective-gap-modulus sector. Neither one-color bound may be summed as if different colors or fibers were independent.
**Independent review:** Review14 independently passed the single-color divisor bound, the Lagrange-weight cross-ratio identity and the degenerate quadruple deletion; coordinating checks passed. Not a global aggregate or human peer review.
