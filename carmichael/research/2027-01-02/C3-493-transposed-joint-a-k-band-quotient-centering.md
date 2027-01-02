# Transposed graph: simultaneous horizontal and k-band centering, retaining the same arithmetic quotient

January 2, 2027. Independently audited extension of the independently reviewed transposed fixed-row theorem. The extra result is a genuine positive JOINT near-label/near-k deletion, not a new global sup-row or signed estimate. The reason this works is that the arithmetic graph and quotient scalar can stay EXACTLY the same while the archimedean basis records a narrower vertical window.

## 1. Physical local rectangle and centered monomial basis

Use the actual fixed b,c graph of C3-487:
  Q=q+s a=Q_c+s x, R=(m q+s)/a, Q R=D k+E,
  D=q², E=s²−q, x=a−a₀,
with all actual unit/positivity/integrality masks, logarithms B₀=β+γ, D₀=2B₀, K=μ−α>0, J=B₀+K. Fix a positive horizontal block of width X^u, u<α, and also a vertical k-band of width X^v about an integer k₀≈X^K (0<v≤K). Take an integer R₀ nearest to (D k₀+E)/Q_c. Thus R₀≈X^J. The exact graph yields, by elementary derivative bounds and R₀ rounding,
  R'=R−R₀=O(X^{J'}), J'=B₀+K_eff,
  K_eff=max(v,u+K−β).
Indeed ∂R/∂k=D/Q≈q, while ∂R/∂a=−s(Dk+E)/Q²≈s X^K. Since u<α≤β and v≤K, J'≤J. In the selected caps v<K we have a strict scale gap. We retain the actual local physical rectangle, not an independent choice of R'.

In the original trapezoid monomial space V(d,n) with h≤d+m, replace at fixed h each column x^h R^m by
  g_{h,m}=x^h R^{m₀(h)}(R−R₀)^{m−m₀(h)}, m₀(h)=max(0,h−d).
This is a global integral unit-triangular change of basis since the powers m start at m₀ and are consecutive. Thus the exact same arithmetic determinant factor D^{b(d,n)} and disjoint factorial/step divisor from PR14 hold for the identical determinant (no new divisibility from centering is claimed). But the archimedean exponent of the column improves to
  h u+m₀ J+(m−m₀)J'.
The total exponent sum S₀=Σ m₀=n(n+1)(n+2)/6 is independent of d. Its leading coefficient for d≈θ n is 1/6. Thus the local two-band root exponent is now
  R_s'=max(0,[c_x u+J/6+c_R J'−c_R D₀]/c_f),
  c_x=(θ²+θ+1/3)/2, c_R=θ/2+1/6, c_f=c_x+c_R.       (1)
The same graph prime refinement and Bézout cost apply: auxiliary relations are in the original monomial space, with unchanged degrees, height bound and arithmetic divisibility. No horizontal or vertical block number is charged in the count of one fixed physical rectangle.

## 2. Persistent quotient with centered complementary minors

Let G(x,y) be a primitive integer bounded-degree absolutely irreducible factor in the local coordinate y=k−k₀. Translation by the integer k₀ preserves primitivity and polynomial height. Put E₀=E+Dk₀, so the original graph is QR=D y+E₀ with gcd(E₀,D)=1 and unchanged rational x-basepoint. For a persistent curve through (−Q_c/s,−E₀/D) of partial degrees i,j≥1, multiplicity r, and ℓ=i−r, keep
  F(x,R)=D^j G(x,(QR−E₀)/D)/Q^r.
All degree, weight, and exact arithmetic scalar facts remain those of PR14 (equivalently use k=y+k₀). In particular the relation space is V'(d−ℓ,n−j), and the complementary scalar λ has D^{ℓ n(n+1)/2} divisibility. Apply the same centered column-basis change on V' with its own m₀'=max(0,h'−(d−ℓ)). Both basis matrices have determinant 1, so the exterior-power λ identity and its arithmetic divisor are unchanged.

For the archimedean coefficient bound, scale x by X^u, R−R₀ by X^{J'}, and columns by X^{h u+m₀ J+(m−m₀)J'}. The normalized basis polynomials are exactly
  x^h(c+δ z)^{m₀(h)} z^{m−m₀(h)}, c=R₀/X^J, δ=X^{J'−J},
where z is the scaled vertical variable. Here c lies in a fixed compact interval bounded away from 0, and 0≤δ≤1. The basis polynomials remain linearly independent even at δ=0: at each h they are fixed nonzero (c+δ z)^{m₀} times consecutive distinct powers of z, and different h are independent. The same holds for the relation basis. Hence both scaled coefficient-basis matrices are uniformly bounded and bounded below on their coefficient spaces by compactness. Multiplication by the normalized nonzero scaled F is injective uniformly on this fixed-degree compact domain, with image in the target evaluation space; the latter uses the exact relation-space property before these invertible scalings. Consequently the maximal multiplication minor lower bound is the same as PR14, but with H_F' the logarithmic coefficient norm of F(X^u x,R₀+X^{J'}z). Scaled evaluation minors remain bounded, giving exactly the old complementary-minor arch argument with these new column weights. This does NOT assume that the unweighted R-shift preserves the maximal weight of the transformed F; the ORIGINAL quotient relation and its two spaces are retained.

Let H_eff be a lower logarithmic norm bound of G(X^u x,X^{K_eff} y). The actual scaled substitution is
  y → Q(X^u x) X^{J'}z/(D X^{K_eff})
       +[Q(X^u x)R₀−E₀]/(D X^{K_eff}).
The coefficient of z at x=0 is bounded above and away from zero since J'=B₀+K_eff. The constant shift is bounded by the rounding of R₀; the linear coefficient of the shift is O(X^{u+K−β−K_eff})≤O(1). Thus all coefficients lie in a uniform compact family of injective polynomial substitutions, giving
  H_F'≥H_eff+jD₀−rB₀−o(1).
This is the important reason for the effective vertical height K_eff rather than automatically using the narrower true k-band v.

In the difference of the two spaces, the exponent sum of m₀ is S₀−S₀' = j n²/2+O(n); the other R exponent difference is therefore (ℓ+j(2p−1))n²/2+O(n), for d=floor((p−1)n). Keeping the old smooth prime pool (polynomial heights, original curve F and units, and λ arithmetic divisor) yields the exact persistent local cap
  P'=[((2p−1)ℓ+jp²)u+jJ+(ℓ+j(2p−1))J'
       −(2p−1)(H_eff+jD₀−rB₀)−ℓ D₀]/(ℓ+jp)².        (2)
Everything here is in the fixed row, for actual full labels in a fixed local rectangle.

The asymmetric height estimates (4)–(7) of the previous note are unchanged after replacing K by K_eff. The new y-basepoint −E₀/D still has reduced denominator D; all rational-root derivative divisibilities and the x-basepoint/height iteration use only this fact. The x equality gain remains α−u, and the iterated gain r(α−u). The constant denominator linear-y graph has the same cap max(0,K_eff−γ) (using actual v would only improve it). Fixed coordinate, off-basepoint, nonconstant denominator graph and ordinary degree-22 tail all remain valid with local y width X^v. No curve cap assumes arbitrary independent k/R masks.

Thus for a bounded-degree factor maximum P_c', and the same root-refinement framework, the number of genuine full neighbours in one horizontal-width X^u and k-width X^v rectangle is
  ≪ X^{ε+R_s'+max(R_s',P_c')}.                         (3)
The global sup-row count would multiply by both block numbers; we DO NOT do that.

## 3. Concrete joint near-pair sector and exact analytic height certificate

At the hardest cap in Z units take u=12, v=3, θ=4/5, p=3/2. Then K_eff=3, J'=35 (since u+K−β=2), c_x=133/150, c_R=17/30, c_f=109/75, and (1) has numerator 28/75, giving R_s'=28/109. Formula (2) simplifies exactly to
  P'=(64r+6j−5ℓ−2H_eff)/(ℓ+3j/2)².
We prove P_c'≤18/25 with the existing height estimates, without finite enumeration.

If f=j:
- n₀<2r: H_eff≥3j+24r+20, numerator≤16r−40−5ℓ; use the maximum (16r−40)/(9r²/4)≤32/45<18/25.
- n₀>2r: H_eff≥3j+24r+12, ℓ≥r+1, numerator≤11r−29. Positive cases r≥3 and denominator≥25r²/4 give ≤44/(25r)<18/25.
- n₀=2r: H_eff≥3j+24r+min(17,r), ℓ≥r. For 2≤r≤17 numerator≤9r, denominator≥25r²/4, giving ≤36/(25r)≤18/25. For r=1 numerator≤9, denominator≥16 using j≥2. For r>17 numerator≤11r−34 and denominator≥25r²/4.

If f<j, lower f to r, j≥r+1:
- n₀<2r: H_eff≥27r+20, numerator≤10r+6j−40−5ℓ≤16j−50. Positive parts divided by 9j²/4 have maximum 256/(9·50)<18/25.
- n₀>2r: H_eff≥27r+12, ℓ≥r+1, numerator≤5r+6j−29≤11j−34, denominator≥(2+3j/2)². This ratio is <18/25 for all j≥2 by the quadratic inequality (negative discriminant).
- n₀=2r: H_eff≥27r+1, ℓ≥r, numerator≤5r+6j−2. If r=1, independent H_eff≥3j+32 makes the numerator nonpositive. For r≥2 the ratio (5r+6j−2)/(r+3j/2)² decreases in r (derivative sign −5r−9j/2+4); set r=2 and j≥3. Then (6j+8)/(2+3j/2)² decreases in j giving ≤104/169<18/25.

The linear-y and divisor-coordinate caps are zero, and degree-22 tail is at most 12/22. Hence (3) is at most
  X^ε Z^{28/109+18/25}=X^ε Z^{2662/2725}<X^ε Z¹.
Each genuine first full label with its k value has at most O(1) adjacent rectangles of these side lengths containing a second actual label with
  |a₂−a₁|≲Z^12 AND |k₂−k₁|≲Z^3.
Sum the local bound over the actual N₁≪X^ε BM=Z^33 first neighbours. This proves the genuine full pair deletion
  L₂(joint near rectangle) ≪ X^ε Z^{34−63/2725}.
No vertical block or horizontal block count is charged: each actual first neighbour chooses its own O(1) adjacent rectangles. Both labels are FULL solutions, and all mutual gcd masks are permitted. The fixed strict margin persists on an open cap neighbourhood by the same finite-type continuity, and formulae (1)–(3) yield the scale-adaptive criterion elsewhere. This extends the already reviewed single horizontal near gap Z^10 to much larger a gaps when k-difference is bounded by Z³. It is not a bound on all k-near/far-a pairs, nor on generic far/far pairs, and gives no endpoint claim.

Independent internal Review passed Sections 1–3, including the mixed scaled basis compactness, exact shifted height and type inequalities. Scope: both genuine full labels, joint near rectangle, inherited PR14 analytic chain, no global signed estimate.
