# Low-denominator rational t arcs for the reciprocal-center energy

1 January 2027. Unconditional restricted positive count for primitive or unfiltered integer centers. No general centered-variance estimate or new global exponent.

## 1. Integer divisor bound in an inverse-slope interval

Let a~A, b,c relevant comparable scale B, ρ=A/B≤1, m~M, k~K=M/A, and form the positive centers
    n=a m+1, h=a k−m>0, ξ=h/n~1/B, t=n/h~B.
Keep any desired primality/unit/primitive/gcd restrictions, or omit them in the upper bound. Uniformly h~Mρ and n~AM. The ξ bins of width Δ0≈1/(B² M) correspond under inversion to t intervals of length O(1/M); we use only centers in fixed t~B ranges. All variables and cutoffs are of polynomial height in X.

Fix positive integers r,v with r/v~B. Suppose |t−r/v|≤c/M for a fixed constant c. Then
    e=v n−r h
is an integer with |e|≪vρ. Substitution gives exactly
    (a v+r)m=a r k−v+e.
Multiply the right side by v and reduce modulo a v+r using a v≡−r. Hence
    a v+r divides r² k+v²−v e.
The latter integer is positive and of polynomial height: r≈Bv, k≥1, and |e|≪vρ≤O(v) make r²k dominate any subtraction. For fixed r,v,k,e there are only X^ε divisors, each giving at most one a; the displayed linear equation then fixes m. Thus the number of centers, with their original (a,m,k) multiplicities, lying in this interval is
    ≪ε X^ε K (1+vρ).                                    (1)
No primitive hypothesis on (r,v) or on (h,n) is needed; imposing such hypotheses can only decrease this count.

More generally in a rational interval |t−r/v|≤1/(vF)+c/M, the same proof gives |e|≪Mρ/F+vρ and occupancy ≪ X^ε K(1+Mρ/F+vρ). For instance ordinary Dirichlet approximation with F≈sqrt M yields a uniform bin occupancy upper bound of order X^ε K(1+ρ sqrt M), which is much too large to prove the desired variance by itself. This observation is optional and is not a coverage theorem at the endpoint scale.

## 2. Energy on the narrow low-denominator rational arcs

Let the touched bins be those ξ-bins intersecting the inverse image of any t-interval |t−r/v|≤c/M with v≤V and r/v in a fixed comparable B-range. Each rational interval has inverse image of length O(1/(B² M)), and hence touches O(1) bins. Every center within a touched bin is in a t-interval about that rational of width O(1/M), by enlarging the constant c uniformly. Thus (1) bounds the complete occupancy of each touched bin, not just its centers lying exactly in the arc. At denominator v there are O(B v) possible integer numerators r. The union may overcount freely: sum over all rational intervals and their O(1) bins, even if a bin is counted repeatedly. Write C_I for the occupancy of bin I.

The total uncentered squared occupancy on this touched-bin set obeys
    Σ_{I touched} C_I²
       ≪ε X^ε B K² Σ_{v≤V} v (1+vρ)²
       ≪ε X^ε B K² (V²+ρ² V⁴).                         (2)
This is an upper bound with all original (a,m,k) multiplicity and all gcd values. It is independent of the same-approximate-slope diagonal argument.

On the live adjacent ray A=T^(3−δ), B=T³, M=T^(4+δ/3), 0≤δ≤.1, the target reciprocal-center variance budget is Lρ^(−1/3)=M²ρ^(2/3), L≈A M²/B. Choose
    1≤V≤B^(1/4)ρ^(1/6).
The second term of (2) is M² V⁴/B≤M²ρ^(2/3) exactly. The first is M² V²/(Bρ²), also at most the target since V²≤B^(1/2)ρ^(1/3) and B^(1/2)ρ^(7/3)≥1 in the adjacent range. Thus (2) is endpoint-compatible. If using a centered density μ_I of size O(J), J=AM/B²=Kρ², its additional squared contribution on these bins is at most O(J² BV²), absorbed by the first term because J≤O(K). The inequality |C_I−μ_I|²≤2C_I²+2μ_I² then gives the corresponding centered deletion; alternatively one can simply retain the uncentered bound (2) for the positive cross-sample Cauchy step.

This does not control generic bins away from all these narrow low-denominator arcs, and the Dirichlet-width extension in Section 1 is not strong enough to make them cover at the required variance budget. There is no global center variance theorem or exponent improvement.

## Provenance and scope comparison

C3-224 concerns a relaxed m-only inverse congruence with multiplicative-character large sieve; C3-236 averages its modular center over all center residues. C3-223 estimates near-rational radial quadratic carrier labels after the compact high-frequency saddle, not the original real t=n/h of an actual full-k center. The present elementary divisor identity and the resulting original-center bin deletion are different restrictions. No general claim of new mathematical literature is made.

Independent arithmetic and review14 checks PASS the integer identity, positivity and unique divisor completion, reciprocal-bin enlargement and union counting, both energy exponents, and the centered mean term. Coordinating check also passed. No external human review.

## Actual-sample observation
For a true row gcd(q,s)=1 and s≈B. If v<s is a reduced denominator, distinct fractions q/s and r/v differ by at least 1/(s v). The exact actual center obeys q/s−n/h=a/(s h)=O(1/M). Thus for any fixed bin/neighbor enlargement of order 1/M, no actual reciprocal-pair probe can lie in such an arc around a rational with v≤c M/B, with c sufficiently small and the dyadic constants fixed. On the stated adjacent ray the V in this note is much less than M/B. The restricted energy bound is therefore useful for the unrestricted continuum center variance, while the actual sampled estimate can omit these low-denominator bins outright. This does not prove a minor-arc or full sampled variance bound.
