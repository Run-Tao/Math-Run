# Exact multiplicative centering of the transposed integral quotient

January 2, 2027. Independently audited extension of the reviewed transposed fixed-row and joint a,k band results. Inherits the PR14 integral surface and repaired arithmetic quotient/smooth-prime-pool chain. The novelty is a determinant-one rational basis that centers the k-coordinate EXACTLY even if a varies over its whole dyad. No generic far-k or endpoint claim.

## 1. Exact rational basis: remove horizontal spill without changing arithmetic

Fix actual coprime b,c, q=bc, s=b+c. Retain the full-row graph
  Q=q+s a=Q_c+s x, R=(m q+s)/a, Q R=D k+E,
  D=q², E=s²−q, x=a−a0.
Use the previous notation B0=β+γ, D0=2B0, K=μ−α>0, J=B0+K. Let x have physical width X^u (u<=α) in a positive a-block, and k have width X^v about an integer k0~X^K, 0<=v<=K (a bounded band at v=0). Put
  E0=E+Dk0, R0=E0/Q_c (RATIONAL exactly), Z=(Q/Q_c)R−R0.
Then Z=(D/Q_c)(k−k0) EXACTLY. Thus its scale is J_z=B0+v, with no u+K−β spill. R0~X^J, Q_c~X^B0.

In the original monomial support V(d,n), 0<=m<=n, 0<=h<=d+m, let m0=max(0,h−d), and choose the rational polynomial basis
  g_{h,m}=x^h R^{m0} Z^{m−m0}
          =x^h R^{m0}(R+(s/Q_c)xR−R0)^{m−m0}.           (1)
This is an EXACT determinant-one basis change over Q. In the expansion choose t affine xR terms and s0 constant terms, with t+s0<=m−m0. The resulting exponent pair satisfies h'=h+t,m'=m−s0, and h'−m'<=h−m0<=d, so it lies in the original support. Terms with s0>0 have lower m; terms with s0=0,t>0 have equal m and higher h. Order m increasingly and h decreasingly at fixed m. The change is triangular with diagonal 1 (term all R). The same proof applies to the relation support V(d−ℓ,n−j), using its own m0'.

Although the entries of (1) can be rational, the entire square evaluation determinant equals the original integer monomial determinant EXACTLY (det change=1). Consequently the original arithmetic factor D^{b(d,n)} and the disjoint step/factorial factors remain valid; they are NOT newly asserted for individual rational columns. Auxiliary polynomial relations may always be selected from the original integer monomial space, so leaf height and degree control are unchanged.

On the physical block the archimedean bound on column (1) is O(X^{h u+m0 J+(m−m0)J_z}). The sum of m0 is n(n+1)(n+2)/6 as before. Therefore the local surface root cap is exactly the centered cap in the previous joint-band theorem, now with J_z=B0+v:
  R_s''=max(0,[c_x u+J/6+c_R J_z−c_R D0]/c_f),
  c_x=(θ²+θ+1/3)/2, c_R=θ/2+1/6, c_f=c_x+c_R.       (2)
The original graph refinement primes/Bezout cost are unaffected. Only local blocks are counted.

## 2. Quotient scalar invariant and full compact multiplication argument

Use G(x,y) with y=k−k0, primitive bounded-degree absolutely irreducible, partial degrees i,j>=1, basepoint multiplicity r, ℓ=i−r. Its basepoint is (−Q_c/s,−E0/D), and F=D^j G(x,(Q R−E0)/D)/Q^r is the original integral multiplier, of weights deg_R=j and deg_x−deg_R=ℓ. The relation space is still exactly V'(d−ℓ,n−j). In both original spaces replace the bases by (1), using their own m0. If T,T' are the change matrices (both rational determinant 1), the evaluation matrix becomes Z_eval T and the multiplication matrix T^{-1} U T'. The complementary exterior-power scalar λ is unchanged up to orientation sign: the ambient top exterior volume is multiplied by det(T)=1, and the relation-space top exterior volume by det(T')=1. Equivalently substitute these matrices into the complementary-minor identity. Thus λ retains its exact original integer arithmetic divisor D^{ℓ n(n+1)/2} (and original prime-local divisibility). No primitivity of the rational new matrices is assumed.

Here is the coefficient compactness with rational coordinates, to justify the archimedean multiplication minor. Scale x=X^u ξ, Z=X^{J_z} z, and put c=R0/X^J, δ=X^{J_z−J}, η=s X^u/Q_c. Then
  R/X^J=(c+δ z)/(1+η ξ).
The normalized basis (divide by X^{h u+m0 J+(m−m0)J_z}) consists of
  ξ^h (c+δ z)^{m0} z^{m−m0}/(1+η ξ)^{m0}.              (3)
Multiply all ambient basis functions by (1+η ξ)^n and relation basis functions by (1+η ξ)^{n−j}. This yields polynomial coefficient spaces of uniformly bounded degree (n fixed in the curve count). On the actual positive a-block Q/Q_c~1, and η is bounded since u<=α<=β. The parameters c lie in a fixed positive compact interval, δ∈[0,1], η∈[0,O(1)].

These cleared normalized bases are linearly independent on the entire compact parameter set. If δ>0, the invertible rational change R/X^J=(c+δ z)/(1+η ξ) and the determinant-one basis (1) prove independence. More explicitly, after this change the factors in (3) are nonzero scalar multiples of the triangular basis ξ^h R^{m0}((1+η ξ)R-c)^{m−m0}; the same ordering proof applies for arbitrary real c,η. If δ=0, group by the power z^{m−m0} (for each h this power uniquely determines m). After dividing the common denominator, the ξ-functions are ξ^h/(1+η ξ)^{m0(h)}. At η=0 these are distinct monomials. At η≠0, the terms h>d have distinct pole orders h−d at ξ=−1/η, with nonzero numerators there, so their coefficients vanish successively in any linear relation; the remaining h<=d are independent monomials. The relation basis argument is identical. Hence both polynomial coefficient matrices are uniformly bounded and bounded below by compactness, including every limiting degeneracy of the parameters.

The scaled multiplier after clearing a denominator power j is especially simple:
  F_tilde=(1+η ξ)^j F(X^u ξ, R(ξ,z))
         =D^j Q_c^{−r}(1+η ξ)^{j−r}
              G(X^u ξ, (Q_c/D) X^{J_z} z).
Indeed Q R−E0=Q_c Z by the exact center. The last second-coordinate coefficient is X^v times a bounded factor bounded away from zero. Multiplication by (1+η ξ)^{j−r} is uniformly injective in fixed degree, so
  H_Ftilde>=H_v+j D0−r B0−o(1),
where H_v is a lower logarithmic coefficient norm of G(X^u ξ,X^v z). There is no horizontal height spill.

In the multiplication identity, cleared denominators are consistent: F_tilde times a cleared normalized relation vector has denominator-renormalizing exponent j+(n−j)=n on the ambient side. Thus the coefficient matrix of multiplication in these cleared normalized bases is precisely the original centered-basis matrix with the ambient column weights and inverse relation column weights. Its image lies in the ambient cleared space by the original exact relation. Uniform coefficient conditioning of the two bases, and injectivity of multiplication by the normalized nonzero fixed-degree polynomial F_tilde, give a uniform lower bound on a maximal multiplication minor after dividing by X^{b'(H_Ftilde−o(1))}. This is exactly the compactness argument of the prior quotient theorem, here carried out with polynomial cleared coordinates. The evaluation minors are uniformly bounded after normalization on Q/Q_c~1 (do not add denominator factors to the actual evaluation determinant; clearing is solely an internal coefficient-space norm comparison).

The exponent sums differ exactly as before: total m0 difference j n²/2+O(n), centered exponent difference (ℓ+j(2p−1))n²/2+O(n), horizontal difference ((2p−1)ℓ+jp²)n²/2+O(n). Together with λ's unchanged arithmetic scalar divisor and the same PR14 smooth-prime-pool point count, this proves the local persistent curve exponent
  P''=[((2p−1)ℓ+jp²)u+jJ+(ℓ+j(2p−1))J_z
        −(2p−1)(H_v+jD0−rB0)−ℓD0]/(ℓ+jp)².            (4)
All height inputs of the previous transposed theorem hold with K replaced by v (physical k width). The shifted y-basepoint has reduced denominator D because E0≡E mod D; the derivative root divisibilities and x-height iteration depend only on that denominator, not the magnitude of y*. In particular the equal/iterated x gains are α−u and r(α−u); at u=α these are zero and the elementary height bound remains valid. Off-basepoint and fixed-coordinate divisors, linear-y constant denominator D|d0 and s|lc P, and ordinary large-degree tail max(u,v)/22 remain exactly the same. In the positive a dyad, u=α is permissible (one full block): the x-basepoint magnitude remains ~X^β, coefficient bounds only need u<=α<=β, and the positivity and Q~q hypotheses hold. Alternatively take u=α−arbitrarily small fixed ζ and absorb the X^ζ horizontal block count; the strict cap margin below survives.

Hence true full-neighbour occupancy in a fixed horizontal block and k-band is
  ≪ X^epsilon X^{R_s''+max(R_s'',P_c'')}.              (5)
This remains conditional on the previously reviewed PR14 determinant/refinement chain, not a new global C3 proof.

## 3. A unilateral k-near sector at the cap

In Z^99 units take u=13=α (entire positive a dyad), v=1, θ=4/5, p=3/2. Then J=37,J_z=33. Exact arithmetic in (2): c_x=133/150,c_R=17/30,c_f=109/75, numerator 19/150, giving R_s''=19/218.
Formula (4) is
  P''=(64r+(17/4)j−5ℓ−2H_v)/(ℓ+3j/2)².
We bound P_c''<=3/4 using all six height cases, with v=1,u=13. As usual handle only positive numerators.

If f=j:
- n0<2r: H_v>=j+26r+19, numerator <=12r+(9/4)j−38−5ℓ <= (57/4)j−38. Denominator >=9j²/4, maximum <=(57/4)²/(9*38)<3/4.
- n0>2r: H_v>=j+26r+13, ℓ>=r+1, numerator <=7r+(9/4)j−31 <= (37/4)j−31. Denominator >=9j²/4, maximum <=(37/4)²/(9*31)<3/4.
- n0=2r: H_v>=j+26r, ℓ>=r, numerator <=7r+(9/4)j and denominator >=(r+3j/2)². Maximum over real r>=0 is 49/(33 j), attained at r=6j/7; j>=2 gives 49/66<3/4.

If f<j, lower f to r and j>=r+1:
- n0<2r: H_v>=27r+19, numerator <=10r+(17/4)j−38−5ℓ <=(57/4)j−48. Denominator >=9j²/4 gives maximum <=(57/4)²/(9*48)<3/4.
- n0>2r: H_v>=27r+13, ℓ>=r+1, numerator <=5r+(17/4)j−31 <=(37/4)j−36. Denominator >=9j²/4 gives maximum <=(37/4)²/(9*36)<3/4.
- n0=2r: H_v>=27r, ℓ>=r, numerator <=5r+(17/4)j. For r=1 use the independent H_v>=j+32, giving numerator <=(9/4)j−5ℓ and ratio <=1/j<=1/2. For r>=2, j>=3, the ratio (5r+17j/4)/(r+3j/2)² decreases in r (derivative sign −5r−j); setting r=2 gives (10+17j/4)/(2+3j/2)² decreasing in j>=3, at j=3 at most 91/169<3/4.

The degree-22 tail gives 13/22<3/4, linear-y and other divisor caps zero. Thus (5) is at most X^epsilon Z^(19/218+3/4)=X^epsilon Z^(365/436)< X^epsilon Z. The strict margin holds for neighbouring logs and, if desired, u=α−small fixed ζ with horizontal block count X^ζ absorbed in the margin.

Each actual first full neighbour at fixed (b,c) has its k value in only O(1) length-Z bands containing any second full neighbour with |k2−k1|≲Z (all a anywhere in the dyad). Sum this local fibre cap over the actual N1≪X^epsilon BM=Z^33 first neighbours. The resulting genuinely unilateral near-k pair sector satisfies
  L2(|k2−k1|≲Z) ≪ X^epsilon Z^(34−71/436).
No restriction on |a2−a1|, and no count of global k bands is incurred. All actual mutual gcd masks may be retained. This is conditional on the same PR14 chain; it does NOT control generic far-k pairs or prove the endpoint. More generally (2),(4),(5) yield scale-adaptive near-rectangle caps. Independent internal hostile review passed Sections 1–3, including rational determinant-one complementary scalar invariance, compactness at δ=0, and all six cap inequalities. Scope is actual both-full pairs with small k gap, not generic far-k or the endpoint.


## 4. Stronger shifted-height cancellation and unilateral k gap Z² (independently reviewed)

The large magnitude of the shifted y-basepoint supplies a genuine new lower height, not only its denominator. We give a proof avoiding any assumption gcd(E0,s)=1 (which need not hold).

Let c_h=P_h(x*) and f=max{h:c_h≠0}, n_f=deg P_f. The nonzero polynomial P(Y)=Σ c_hY^h has multiplicity r at y*=−E0/D, where |y*|~X^K because k0~X^K and E/D is bounded. The reciprocal polynomial W(z)=z^f P(1/z) has root z*=1/y* of the same multiplicity (nonzero). Taylor-expand W at z*: W(0)=Σ_{l>=r} W^[l](z*)(−z*)^l, where brackets are Hasse coefficients. Expanding those derivatives gives an exact linear combination of c_h z*^{f−h} with h<=f−r and coefficients bounded in terms of the fixed degree. As W(0)=c_f≠0, for some h<=f−r,
  |c_h| ≫ |c_f| |y*|^{f−h}.
The denominator rational-root bound from the previous transposed theorem gives D^r | s^{n_f} c_f; this is legitimate since gcd(D,s)=1, independent of gcd(E0,s). Thus |c_f|≫X^{r D0−n_f γ}. On the other hand the scaled coefficient norm bounds
  |c_h|≪X^{H_v−h v+i(β−u)}
because |x*|~X^β and deg P_h<=i. Since f−h>=r and K>=v, comparison proves the new uniform lower height
  H_v >= f v + r D0 − n_f γ − i(β−u) + r(K−v) − o(1).     (6)
No false numerator divisibility after clearing unequal coefficient denominators is used. This is a genuine archimedean consequence of the exact shifted rational multiplicity together with the old leading-coefficient denominator bound.

Now at cap keep u=13, θ=4/5,p=3/2 and take v=2 (k band width Z²). Then J_z=34, Rs''=52/109. The local curve numerator in (4) is 64r+25j/4−4ℓ−2H_v. We prove P_c''<=1/2 with all cases. For n_f=2r, (6) gives H_v>=2f+31r−2ℓ while the old elementary height gives H_v>=2f+26r. For n_f<2r, (6) gives H_v>=2f+31r+17−2ℓ while the old refined height gives H_v>=2f+26r+19. Combine by the maximum in each case. For n_f>2r retain the old height H_v>=2f+26r+13 and ℓ>=r+1.

If f=j:
- n_f=2r: if the new bound dominates, numerator<=2r+9j/4 directly; otherwise ℓ>=5r/2 from comparing heights and gives the same numerator bound. Denominator >=(r+3j/2)^2. The ratio (2r+9j/4)/(r+3j/2)^2 decreases in r>=1 (derivative sign −2r−3j/2), and at r=1 decreases in j>=2, so <=(2+9·2/4)/16=13/32<1/2.
- n_f<2r: if the new bound dominates, numerator<=2r+9j/4−34; otherwise ℓ>=(5r−2)/2 yields the same bound from the old height. Since r<=j, positive parts divided by 9j²/4 have maximum <=(17/4)^2/(9·34)<1/2.
- n_f>2r: old height gives numerator<=12r+9j/4−26−4ℓ<=8r+9j/4−30<=(41/4)j−30. Positive parts divided by 9j²/4 have maximum <=(41/4)^2/(9·30)<1/2.

If f<j, lower f to r, j>=r+1:
- n_f=2r: combining new and old bounds as above, numerator<=−2r+25j/4. For r=1 independently H_v>=2j+32 gives numerator<=9j/4−4ℓ and ratio <=1/j<=1/2. For r>=2, denominator >=(r+3j/2)^2; the function (−2r+25j/4)/(r+3j/2)^2 decreases for positive numerator and r>=2, since derivative numerator is 2r−31j/2<0 by r<j. At r=2, j>=3, the ratio (−4+25j/4)/(2+3j/2)^2 decreases in j (derivative sign 49/2−75j/8<0), giving <=59/169<1/2.
- n_f<2r: same combination yields numerator<=−2r+25j/4−34, positive parts bounded by (25/4)^2/(9·34)<1/2 after dividing by 9j²/4.
- n_f>2r: old height yields numerator<=10r+25j/4−26−4ℓ<=6r+25j/4−30 <=(49/4)j−36. Positive parts divided by 9j²/4 have maximum <=2401/5184<1/2.

Use ordinary fixed total degree >=26 rather than 22 as the large-degree tail, giving max(u,v)/26=13/26=1/2. The remaining type bounds were proved for ALL i,j, hence this larger fixed cutoff is harmless. Linear-y/divisor cases unchanged. Consequently P_c''<=1/2, and local occupancy <= X^epsilon Z^(52/109+1/2)= X^epsilon Z^(213/218). Multiplying the local-neighbour bound by the actual first-incidence count BM=Z^33 and using O(1) adjacent length-Z² k bands for each first actual label gives
  L2(|k2−k1|≲Z²) ≪ X^epsilon Z^(34−5/218)
with NO restriction on a gap. Same inherited PR14 conditional scope and strict cap-neighbourhood margin. This strengthens §3, but the large complementary |Δk| sector remains open. Independent internal hostile audit passed the reciprocal-polynomial shifted-height gain, degree-26 tail, all type inequalities and actual pair transfer. No global bound follows.
