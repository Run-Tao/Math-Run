# Exact multiplicative/jet centering and shifted numerator height: unilateral near-k deletion in the true fixed-row graph

January 2, 2027. Independently cross-checked structural proof. This independently supplies the exact coefficient-wedge proof of the multiplicative centering observed by Geometry, including the arithmetic quotient normalization. The genuinely new height input is the reduced NUMERATOR of the shifted rational y-basepoint. Combined, they yield a proved positive near-k pair deletion under the stated inherited analytic chain across the ENTIRE a dyad, not merely the earlier joint near-a/near-k rectangle. No far-k endpoint or new global exponent is asserted. Inherited PR14 analytic determinant/smooth prime-pool ingredients are used with the same review qualification.

## 1. Exact centered polynomial space and weighted coefficient-minor identity

Keep the independently reviewed fixed physical (b,c) graph
  Q=q+s a=Q_c+s x, R=(m q+s)/a, QR=D k+E,
  D=q², E=s²−q, x=a−a₀,
with original coprimalities and full labels. Logs B₀=β+γ, D₀=2B₀, J=B₀+K, K=μ−α. Allow a physical horizontal a block of width O(X^u), 0<u≤α≤β, and k-band of width O(X^v) centered at a positive integer k₀≈X^K, 0<v≤K. (The equality u=α is permitted here; no strict α−u height gain is used.) Let y=k−k₀, E₀=E+Dk₀≈X^{D₀+K}; then QR=D y+E₀ exactly, gcd(E₀,D)=1. Let A_0=β−u≥0 and B_1=K−v≥0 (these are exponents, not a physical label).

For the usual trapezoid V(d,n) with 0≤m≤n, 0≤h≤d+m, multiply each evaluation row by Q^n. Scale x=X^u ξ and y=X^v η. The original column x^h R^m becomes the polynomial in ξ,η
  x^h Q^{n−m}(D y+E₀)^m
    =X^{u h} Q_c^{n−m}E₀^m ξ^h(1+λ ξ)^{n−m}(1+ρ η)^m,
  λ=s X^u/Q_c≈X^{−A_0}, ρ=D X^v/E₀≈X^{−B_1}.
The coefficient at ξ^iη^j in the last displayed factor is
  binom(n−m,i−h)binom(m,j) λ^{i−h}ρ^j
with zero conventions and the binomial factors integral. The ambient rectangular coefficient space has 0≤i≤d+n, 0≤j≤n. Every full coefficient minor is exactly λ^{Σi−Σh}ρ^{Σj} times the corresponding integer binomial minor, apart from the displayed original column scales. In particular the integer minor may VANISH; no assumption that all low-cost minors are nonzero is made.

Here the minimum weighted cost over NONZERO maximal coefficient minors is exact:
  M(d,n)=A_0 S_x+B_1 B_R,                            (1)
where S_x=Σ_V h and B_R=Σ_V(m−max(0,h−d)). Proof follows. At λ=ρ=1, translate X'=1+ξ, Y'=1+η. The column span is exactly the span of X'^i Y'^j with 0≤i≤d+n, 0≤j≤n, i+j≥n: at fixed m, powers (X'−1)^h are consecutive, then multiply X'^{n−m}Y'^m. Thus it is the rectangular polynomial space with its entire jet of total degree <n at (X',Y')=(0,0) vanishing. Its dimension N=(n+1)(d+1)+n(n+1)/2 is precisely the column count, and the complementary jet dimension is f=n(n+1)/2.

A chosen set I of N coefficient rows in ξ,η has nonzero maximal minor exactly when projection onto these coefficients is injective on the column span. In turn this is equivalent to the n-jet map at (ξ,η)=(−1,−1) being injective on the complementary monomial span J (f monomials). On exponent points (i,j) of J, that jet matrix is, up to signs, evaluations of binom(i,r)binom(j,t) with r+t<n. Reflect exponent coordinates to p=d+n−i, z=n−j; this invertible affine change preserves the whole space of polynomials of total degree <n. Use its falling-factorial basis binom(p,r)binom(z,t). A nonzero determinant has at least one permutation whose entries are all nonzero, and hence the corresponding reflected nodes have p≥r and z≥t. Consequently Σ_J p≥S and Σ_J z≥S with S=n(n−1)(n+1)/6. Both bounds are attained simultaneously by the reflected lower triangle p+z<n, whose falling factorial matrix is triangular in total-degree order with diagonal ones. For any A_0,B_1≥0 this maximizes the complement's original weight A_0 Σi+B_1 Σj and minimizes the selected weight. The selected set in the original rectangle is i+j≤d+n. Put m=n−j: then i≤d+m exactly, so Σ_I i=S_x. For each fixed i, summing n−m over max(0,i−d)≤m≤n equals summing m−max(0,i−d). Hence Σ_I j=B_R. This proves (1), including the nonvanishing of the attaining minor.

Cauchy–Binet now bounds the original surface determinant's arch logarithm by
  u S_x+J S_R−(K−v)B_R+O(n³+n² log n)                 (2)
in base-X exponent units (the final error is divided by log X). More explicitly, the row multipliers contribute nN B₀ to both sides and cancel, while the coefficient-minor weight subtracts (1) after the λ^{-h} column factors. For n allowed to grow polynomially, binomial entries are ≤2^{2n}, number of coefficient minors is exp(O(n²)), and evaluation of monomials of degree O(n) at bounded ξ,η costs exp(O(nN)); thus all combinatorial/constant errors have logarithm O(n³+n² log n), lower order in the surface comparison against n³ log X. For fixed n the largest coefficient minor also has a matching lower bound up to uniform constants: the attained binomial determinant is a nonzero integer, and λ,ρ have the stated comparable scales. Equivalently the Euclidean coefficient exterior volume of these polynomial columns has logarithm
  n N B₀+u S_x+J S_R−(K−v)B_R+o(1)                  (3)
for fixed n, in base-X units.

The exact integer evaluation determinant has NOT changed. Its full D arithmetic factor and factorial/step divisor on disjoint prime supports are still the original PR14 proof. In (2), S_R−B_R=Σ max(0,h−d)=n(n+1)(n+2)/6. Thus with c_x,c_R,c_f as usual, the genuine centered root exponent is
  R_s=max(0,[c_x u+J/6+c_R J_z−c_R D₀]/c_f),
  J_z=B₀+v.                                        (4)
There is no horizontal spill into J_z; this is the exact coefficient-wedge counterpart of Geometry's determinant-one rational basis x^h R^{m₀} Z^{m−m₀}, Z=QR/Q_c−E₀/Q_c. The same auxiliary degree/refinement framework applies to the original (x,R) space.

## 2. Centered complementary quotient via orthonormal coefficient volumes

Let the primitive persistent factor G(x,y) have partial degrees i,j≥1, multiplicity r at (−Q_c/s,−E₀/D), and ℓ=i−r. The original relation polynomial is F(x,R)=D^j G(x,(QR−E₀)/D)/Q^r. The relation space V'=V(d−ℓ,n−j) is unchanged, as are the exact integral complementary-minor arithmetic divisor of λ and the repaired local smooth prime-pool argument. In particular the arithmetic exponent contains ℓ n(n+1)/2 times D₀.

Let B and B' denote the scaled polynomial coefficient matrices of the ambient columns multiplied by Q^n, and the relation columns multiplied by Q^{n−j}, respectively. These are precisely the two spaces in §1, with the SAME λ,ρ,E₀,Q_c parameters and their own d,n values. Let B=O C and B'=O' C' be real orthonormal column bases with square invertible coefficient changes, so |det C|=vol(B), |det C'|=vol(B'). (Use Euclidean coefficient norm, bounded-degree norm equivalence.) The original multiplication matrix U satisfies the exact polynomial identity
  B U = H_pol B', H_pol=D^j Q^{j−r} G(X^u ξ,X^v η).
Since j≥r, the multiplier is a polynomial. Consequently U_s=C U C'^{-1} is its multiplication matrix in the orthonormal polynomial bases. After normalization by the nonzero coefficient norm of H_pol, multiplication is uniformly bounded below on the fixed-degree coefficient spaces: the possible normalized multipliers and orthonormal basis frames lie in compact sets, each nonzero polynomial multiplier is injective, and the product remains in the target span by the exact identity, also in any limit. Thus some maximal minor of U_s is ≳ ||H_pol||^{b'} with b'=dim V'. The norm lower bound is
  log_X ||H_pol||≥H_v+jD₀+(j−r)B₀−o(1),
where H_v is a lower coefficient-height exponent of G(X^u x,X^v y). Multiplication by the fixed-degree scaled Q with bounded coefficients and constant term bounded away from zero preserves this lower bound by the same compact injectivity.

For N−b' actual evaluation rows (N=dim V), the normalized evaluation of O at bounded ξ,η has uniformly bounded minors. If λ_original is the complement scalar of Z,U, transforming evaluation by diag(Q_i^n) and column basis C^{-1}, and multiplication by C U C'^{-1}, gives scalar
  λ_scaled=λ_original · (∏_i Q_i^n) · det C'/det C
up to sign. The complementary-minor identity and preceding lower minor bound thus give the arch upper bound
  log_X |λ_original| ≤ log_X vol(B)−log_X vol(B')
        −n(N−b')B₀−b'[H_v+jD₀+(j−r)B₀]+o(1).
Substitute (3) in each volume. The common row-multiplier terms simplify to j b' B₀, leaving exactly
  u(S_x−S_x')+J(S_R−S_R')−(K−v)(B_R−B_R')
      −b'[H_v+jD₀−rB₀]+o(1).
This expression is the same centered complementary-minor arch comparison as the previous checked joint-band note, now with J_z=B₀+v independent of u. All arithmetic λ statements refer to the original integer relation matrix, so rational/orthonormal transformations do NOT assert any new integral row/column factors. The smooth residue-class Hensel step still uses the original F(x,R), original scalar and original coordinates, with polynomial heights and the same finite smooth prime pool.

Taking the exact degree-sum differences as in PR14, the persistent curve cap is therefore
  P=[((2p−1)ℓ+j p²)u+jJ+(ℓ+j(2p−1))J_z
       −(2p−1)(H_v+jD₀−rB₀)−ℓ D₀]/(ℓ+jp)².          (5)
Here p>1 is the fixed rational shape parameter. The two full spaces and their DIFFERENCE are handled by exact volume identities, not by subtracting two one-sided estimates of unknown coefficient ranks.

## 3. New additional numerator height at a shifted basepoint

The full shifted basepoint y_* =−E₀/D has reduced numerator E₀≈D X^K, not merely denominator D. Write G=Σ_h P_h(x)y^h, and specialize at x_* =−Q_c/s. Since irreducible G has both positive degrees, G(x_*,Y) is nonzero. Let e be its least nonzero y-degree, and f the greatest. Multiplicity r of the full two-dimensional basepoint implies multiplicity at least r of the nonzero root −E₀/D of this specialization after removing Y^e. Because s^i G(x_*,Y) is an integral polynomial and gcd(E₀,D)=1, the primitive linear factor (D Y+E₀)^r divides s^i G(x_*,Y)/Y^e in Z[Y] (Gauss lemma). Its nonzero constant coefficient is s^i P_e(x_*). Hence
  E₀^r | s^i P_e(x_*),  |s^i P_e(x_*)|≥E₀^r.          (6)
We do NOT cancel any powers of s from this divisibility: E₀ need not be coprime to s.

As |x_*|≈X^β and u≤α≤β, evaluation of the scaled coefficient norm of P_e costs at most deg(P_e)(β−u)≤i(β−u), plus iγ from clearing coordinates by s^i. Thus
  H_v≥ e v+r(D₀+K)−i(B₀−u) ≥ r(D₀+K)−i(B₀−u).      (7)
Together with H_v≥i u, this is a new height bound when the basepoint numerator is large. The slopes and shifted y radius do not impose an extra magnitude assumption on the physical points. The earlier denominator and iterated height estimates also remain available but are not needed for the following cap.

The linear-y constant denominator graph cap is still max(0,v−γ): D divides its constant denominator and s divides the x-leading coefficient by the basepoint evaluation, and local interpolation is identical. Nonconstant denominator graphs and off-basepoint factors give divisor-many as before. Fixed-coordinate actual fibres also give divisor-many, and non-rational factors have finitely many intersections. The uniform ordinary large-degree tail is not required below because the bound from (7) works for ALL finite degree types of the leaf refinement (bounded degrees depending on epsilon as usual).

## 4. Full horizontal dyad and k-gap Z²: exact analytic certificate

At the hardest cap (all logs now in Z units), α=u=13, β=15, γ=17, B₀=32, D₀=64, K=5, J=37. Set v=2, J_z=34, θ=4/5, p=7/4. Then c_x=133/150, c_R=17/30, c_f=109/75 and the root numerator in (4) is 52/75, so R_s=52/109. The entire horizontal dyad is one block, or O(1) fixed blocks of width X^α; there is no horizontal subdivision factor. Formula (5) becomes
  P=[80r+(29/16)j+(5/2)ℓ−(5/2)H_v]/(ℓ+7j/4)².
By (7) and integrality,
  H_v≥max(13(r+ℓ),50r−19ℓ).                          (8)
We prove P≤1/2 for every i,j,r with j≥2, r≥1, ℓ=i−r≥0, r≤j. Put t=ℓ/r,z=j/r≥1. Multiply the bound for P by r. If t≤37/32, use trailing height in (8):
  rP≤(-45+50t+(29/16)z)/(t+7z/4)² .
This increases with t on t≤37/32 (derivative numerator 90−50t+(671/8)z>0). If t≥37/32, use integrality height:
  rP≤(95/2−30t+(29/16)z)/(t+7z/4)² .
Where positive it decreases with t. Thus always
  max(0,rP)≤(205/16+(29/16)z)/(37/32+7z/4)².         (9)
This decreases for z≥1. Its value at z=1 is 1664/961, so for r≥4, P<1/2. If r=3,j≥4 use z≥4/3 (giving P≤46784/112225); if r=2,j≥4 use z≥2 (giving P≤8416/22201); if r=1,j≥3 use z≥3 (giving P≤18688/42025). These are all <1/2.

The only small cases left have (r,j)=(1,2),(2,2),(2,3),(3,3). Positivity of both numerator choices in (8) forces
  (45r−29j/16)/50 < ℓ < (95r/2+29j/16)/30.
Thus the only ℓ and exact resulting P upper bounds from (8) are
  (r,j,ℓ)=(1,2,1): 23/54;
  (2,2,2): 109/242;   (2,2,3): 69/338;
  (2,3,2): 247/841;   (2,3,3): 167/1089;
  (3,3,3): 109/363;   (3,3,4): 447/1369.
All are <1/2. This is an analytic all-degree proof, not a finite upper-degree assumption.

Therefore local full-neighbour occupancy in the full horizontal dyad and one k-band of width O(Z²) is
  ≪ X^ε Z^{R_s+max(R_s,1/2)}
   = X^ε Z^{213/218}.
For every genuine first full neighbour, its second labels with |k₂−k₁|≲Z² lie in O(1) such bands, with arbitrary a₂ within the entire dyad (O(1) horizontal blocks). Sum over actual first labels via N₁≪X^ε BM=Z³³. The genuine ordered-pair contribution is
  L₂(|k₂−k₁|≲Z²) ≪ X^ε Z^{34−5/218}.                 (10)
This includes the far-a sector; it is not the previous joint rectangle with |Δa|≤Z¹². It is a positive deletion on actual BOTH-full pairs, any mutual gcd, and can be removed before the signed far-k pair study. The finite degree leaf refinement and strict margins imply the same condition on a sufficiently small open neighbourhood of the cap logs with v=2/99 in X units and u=α. For general boxes (4)–(8) supply a uniform scale-adaptive sufficient criterion. No new global bound follows without the remaining actual far-k signed/positive estimate.

Two separate internal hostile audits passed Sections 1–4, including weighted coefficient-minor minimum, both quotient volume normalizations, numerator-height divisibility without cancellation of s, and exact cap arithmetic. The small-k sector is proven under the inherited chain; no far-k or global endpoint is inferred.