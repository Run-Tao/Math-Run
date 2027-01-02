# Projective subdiscriminants, high-multiplicity leading roots, and stronger rare-pair height bounds

2 Jan 2027. New structural extension of the independently reviewed full-multiplicity leading coefficient lemma. Applies to arbitrary selected top/taper coefficients, including some partial multiplicities r<j. No new global exponent claim. All constants and degrees fixed; strict exponent inequalities have a fixed margin. This addresses persistent curve heights, not the separate nonpersistent surface barrier.

## 1. Projective coefficient taper

Fix coprime positive a,b, L=a+b,v=ab,D=v²,E=L²−v, and Q=L(c0+x)+v=Q0+Lx. In the actual integral graph QR=Dk+E, write logarithmic scales a~X^α,L~X^β,k≪X^K (K=μ−α>0) and width |x|≪X^u. Let G(x,k) be primitive integral of bounded partial degrees and multiplicity r≥1 at P*=(-Q0/L,-E/D). Let i=deg_x G and C_h(k)=[x^{i−h}]G, 0≤h<min(r,i+1), any nonzero coefficient polynomial. Put ρ=r−h and s=deg C_h; denote k*=−E/D.

Over every local ring Z_(p) with p|L, write W(z,k)=z^i G(1/z,k). Its multiplicity at (z*,k*)=(-L/Q0,-E/D) is r, since the coordinate change is invertible there and multiplication by z^i is a nonvanishing unit at that point over Q. Q0,D are units at p. The Hasse z-derivative W^[h]_z has multiplicity at least r−h: Taylor differentiation subtracts at most h from the total degree and all binomial factors are integral. Evaluating z=0=z*+L/Q0 and k=k*+LT gives the exact coefficientwise divisibility
 C_h(k*+LT)/L^ρ ∈ Z_(p)[T].
This taper holds at every integer center (indeed the modulus L is independent of the center). Since H_actual is the scaled coefficient log-height in radii X^u,X^K,
 ||C_h(X^K k)||≪ X^{H_actual−(i−h)u}.
If s<ρ, invert the variable change T=(k−k*)/L in the above divisibility; coefficients are all still divisible by L^{ρ−s} locally. Thus L^{ρ−s}|content(C_h) globally and
 H_actual ≥ (i−h)u+sK+(ρ−s)β−o(1).
This treats s=0 as well. It is a direct content bound, not a rarity estimate.

Henceforth assume s≥ρ, s≥2 and δ=s−ρ≥0. Let H_actual≤(i−h)u+sK+e for e≥0. Write C=C_h with scaled norm ≪X^{sK+e}. The following statements depend only on the triple (s,ρ,e), not the curve count, width, or full y-degree.

## 2. Integral subdiscriminants and exact p-adic divisibility

For a degree-s polynomial C(k)=A_s ∏_{j=1}^s (k−z_j), roots counted with multiplicity, and 2≤l≤s, define
 Δ_l(C)=A_s^{2(l−1)} Σ_{I⊂{1,...,s}, |I|=l} ∏_{i<j, i,j∈I}(z_i−z_j)^2.
These are integral polynomials in the coefficients, homogeneous degree 2(l−1). Brief elementary justification: the symmetric polynomial in the roots on the right has each separate root exponent ≤2(l−1). The standard elimination of leading lexicographic monomials by products of elementary symmetric polynomials has at most this many elementary factors: for a sorted leading exponent vector λ_1≥...≥λ_s, subtract the product of e_j^{λ_j−λ_{j+1}}, with total number λ_1≤2(l−1). These products preserve the bound on separate variable exponents, so the elimination terminates without exceeding it. Substitute e_j=(−1)^j A_{s−j}/A_s and multiply A_s^{2(l−1)}. In particular Δ_s is the ordinary discriminant (up to the usual sign convention). Translation of k leaves Δ_l unchanged; scaling k→T k multiplies it by T^{(2s−l)(l−1)}. The archimedean estimate therefore is
 |Δ_l(C)| ≪ X^{l(l−1)K+2(l−1)e}.                         (1)

For each p|L let b_p=v_p(L), normalized valuation on an algebraic closure, and shift the roots by k*. Write C(k*+T)=A_s∏(T−y_j), w_j=v_p(y_j), let
 g=v_p(A_s)+Σ_j min(0,w_j),     t_j=min(1,max(0,w_j/b_p)).
For y_j=0 take w_j=+∞, min(0,w_j)=0, t_j=1. The Gauss content valuation is multiplicative over the algebraic valued field: divide each factor by a coefficient of minimal valuation and reduce over the residue field. Since C(k*+T) is p-integral, g≥0. Since C(k*+LT) has content valuation at least ρ b_p by §1, evaluating that multiplicative formula at radius L gives
 g/b_p + Σ_j t_j ≥ ρ.                                     (2)

Fix a subset I of l roots sorted by w_1≤...≤w_l (renumbered within I). A nonzero squared Vandermonde term has valuation at least
 2(l−1)v_p(A_s)+2 Σ_{j=1}^l (l−j) w_j
 ≥ 2(l−1)g+2 b_p Σ_{j=1}^l (l−j)t_j.
For the second inequality, negative root valuations are absorbed by subtracting their sum over all s roots in the definition of g (each weight l−j≤l−1); nonnegative w_j≥b_p t_j. If a subset includes a zero difference its term is zero and the assertion automatic; at most one w_j=∞ in a nonzero term, with coefficient zero in the sorted sum. No cancellation assumption is needed.

Set R=max(0,l−δ). By (2), omitting s−l terms each at most one leaves g/b_p+Σ_{I}t_j≥R. The minimum of (l−1)g/b_p+Σ_j(l−j)t_j subject to this constraint, g≥0,0≤t_j≤1, is at least R(R−1)/2: allocate R units to the cheapest distinct weights 0,1,...,R−1; the unlimited g variable has highest weight l−1. Alternatively sum the lower bounds R−q for mass at weights ≥q, 1≤q≤R−1, since there are only q cheaper weights, each capacity one. Hence every Vandermonde term has valuation at least b_p R(R−1). Taking the sum and all primes gives the exact global integer divisibility
 L^{max(0,l−δ)·max(0,l−δ−1)} | Δ_l(C).                    (3)
For l=s this strengthens the naive L^{(s−1)(2ρ−s)} divisibility by δ(δ−1) in the exponent when that latter exponent is positive. It is valid at arbitrary prime powers and for singular C.

Combining (1),(3), Δ_l(C)=0 if
 l(l−1)K+2(l−1)e < (l−δ)(l−δ−1)β,                       (4)
with l≥δ+2. A sufficient uniform criterion for ALL l≥q (q integer, δ+2≤q≤s) is
 β>K,    q(β−K)>2δβ+2e.                                 (5)
Indeed after division by l−1 the exact right factor is l−2δ+δ(δ−1)/(l−1), and the final nonnegative term may be dropped. No extrapolation of finite-field equidistribution; these are deterministic divisibilities.

If C has t distinct roots with multiplicities m_1,...,m_t, exactly
 Δ_t(C)=A_s^{2(t−1)} (∏ m_j) ∏_{i<j}(z_i^{distinct}−z_j^{distinct})²≠0
for t≥2. Therefore vanishing Δ_l for all l≥q implies t≤q−1, regardless of possible cancellations in smaller subdiscriminants. Some root then has multiplicity
 m≥M:=ceil(s/(q−1)).

## 3. Nonlinear high-multiplicity factors are excluded

Factor C=c_g∏F_i^{m_i} over Z, primitive irreducible F_i degree d_i, including scalar content c_g≠0. At p|L let a_i be coefficient-content valuation of F_i(k*+LT). Translation by k* preserves local primitivity; scaling by L shows 0≤a_i≤d_i b_p. The nonnegative deficits τ_i=d_i b_p−a_i satisfy exactly
 Σ_i m_i τ_i ≤ δ b_p+v_p(c_g).
For a factor F of degree d≥2 and multiplicity m≥M, normalization of its shifted polynomial by p^{−a_F} and ordinary discriminant scaling gives
 v_p(disc F) ≥ (d−1)(d b_p−2τ_F).
Multiplying by m and using the deficit inequality gives
 v_p(disc(F)^m c_g^{2(d−1)}) ≥ (d−1)(md−2δ)b_p.
Consequently, if md>2δ,
 L^{(d−1)(md−2δ)} | disc(F)^m c_g^{2(d−1)}.              (6)
The right side is nonzero for an irreducible characteristic-zero polynomial.

By fixed-degree Mahler equivalence and multiplicativity, if |c_g|≈X^g0 and ||F(X^K k)||≈X^{dK+f}, then g0≥0, f≥0 up to bounded-factor slack, and g0+m f≤e+o(1). Thus
 |disc(F)^m c_g^{2(d−1)}|
 ≪ X^{(d−1)(md K+2mf+2g0)+o(1)}
 ≤ X^{(d−1)(md K+2e)+o(1)}.
Since d≥2, a sufficient strict condition that contradicts (6) for EVERY high-multiplicity nonlinear factor is
 M(β−K)>δβ+e.                                          (7)
This also entails md>2δ. The high-multiplicity root forced by §2 must under (7) be rational. Let its primitive factor be r1 k+s1 with r1>0, multiplicity m≥M. The other factor G1 is primitive degree s−m, which may include other rational/nonlinear factors.

## 4. Count L directly rather than enumerate scalar content

Assume M>δ and e/M<2α, with strict margins. The local content valuation of r1(k*+LT)+s1 is min(b_p,v_p(r1−a²s1)): if p|r1, primitivity makes this zero, and otherwise the coefficient of T has valuation b_p while v(r1k*+s1)≡r1−a²s1 mod L (v unit). Other primitive factor G1 has content ≤(s−m)b_p by local primitivity, so exact taper divisibility implies
 L^{m−δ} | c_g (r1−a²s1)^m.                             (8)
Write U=log_X max(r1,|s1|X^{−K})≥0 and g0 as above. Mahler multiplication gives g0+m U≤e+o(1). The condition e/M<2α ensures r1<a² for large X, so A=r1−a²s1 is a nonzero integer of polynomial height.

The usual scalar enumeration would count c_g as well. Instead factor the candidate modulus itself:
 G0=gcd(L,|A|^m), M0=L/G0, κ=m−δ≥1.
Then G0 divides |A|^m and (8) entails M0^κ|c_g. Indeed for each p, writing b=v_p(L), w=v_p(A), (8) says κ b≤v_p(c_g)+m w. If b>m w then κ(b−m w)≤v_p(c_g)−(κ−1)m w≤v_p(c_g); otherwise the residual valuation is zero. This does NOT require squarefreeness.

Fix a,r1,s1 and the dyadic size g0 of |c_g|, but not c_g itself. Divisor-many values of G0 and at most X^{g0/κ+ε} values of M0 suffice. Meanwhile the count of r1,s1 is ≪X^{2U+K+ε}. Therefore all possible exceptional pairs (a,b) with ANY selected low-height polynomial on ANY center have exponent
 α+K+max_{g0+m U≤e, g0,U≥0}(2U+g0/(m−δ))
 = α+K+e·max(2/m,1/(m−δ))
 ≤ α+K+e·max(2/M,1/(M−δ)).
Count full genuine labels on these pairs by k and divisor Q|Dk+E>0; c,m_parameter then fixed from the graph up to divisor-many choices. The resulting all-label count is
 X^{α+2K+e·max(2/M,1/(M−δ))+ε}.                          (9)
No factor or block occupancy multiplier occurs. Dyadic subdivisions and choice of m have only X^ε cost since degrees, coefficient polynomial heights and parameters are bounded. A positive exponent margin below any target z lets this whole set be discarded; outside it, H_actual>(i−h)u+sK+e for the selected coefficient. For finitely many types and h the exceptional union remains harmless. This is a uniform arithmetic lower-height theorem, not just a pointwise root estimate.

## 5. Consequences independent of numerical fraction fitting

Let λ=β−K>0 and W=z−α−2K>0. For full taper multiplicity δ=0, q=2 forces one distinct root if e<λ; thus C=c_g(r1 k+s1)^s, and the rarity exponent is α+2K+2e/s rather than α+2K+e. More generally choose any q∈[2,s], M=ceil(s/(q−1)); sufficient inequalities are
 e<q λ/2, e<M λ, e<2α M, e<W M/2.
The last ensures (9) is below z. Choosing q=ceil(sqrt(s)) and M≥sqrt(s) gives a conservative uniform choice e=(sqrt(s)/4) min(λ,W,2α). This grows with the square root of the coefficient degree while remaining an actual all-label exceptional-pair count, unlike the former degree-independent increment. It is available for all full taper multiplicities, including h>0 and degree s=ρ<j.

For partial δ>0, the same result applies for q≥δ+2 when (5),(7),(9) and e/M<2α hold. For instance if δβ≤sqrt(s) λ/8, choose q=ceil(sqrt(s)), M≥sqrt(s), and e=(sqrt(s)/8) min(λ,W,2α). Then q≥δ+2, qλ>2δβ+2e, Mλ>δβ+e, M>δ, and 1/(M−δ)≤2/sqrt(s), 2/M≤2/sqrt(s). Thus rarity exponent ≤α+2K+W/4<z. This is a nontrivial partial-multiplicity regime, not merely r=j. The sufficient constants are intentionally conservative.

In the simpler δ=1 and q=s case, disc forcing (4) reads sK+2e<(s−2)β. With M=2, condition (7) becomes e<β−2K. This recovers the repeated linear rarity exponent α+2K+e (L divides c_g A²). No assertion for the low type s=3,ρ=2 at the balanced endpoint: already 3K=β makes its discriminant threshold fail at e=0. For δ large relative to degree, or λ≤0 or W≤0, the stated mechanism is not guaranteed. This is a precise restriction rather than an unproved blanket extension to all persistent types.

The independent surface-only barrier from C3-137 and Codex29 remains; even these stronger height estimates do not by themselves reach 1/3. The growth bound is meaningful as a uniform mechanism; new work must address factor tracing/nonpersistent counting or direct incidence, not tune another exponent fraction.


Audit status (2 Jan 2027): Independent internal mathematical examination of §§1–5 and root cross-check completed with no confirmed gap in the stated fixed-degree regimes. This is not external peer review or a global endpoint proof.
