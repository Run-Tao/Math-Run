# Linear-in-degree projective coefficient height via per-factor deficit allocation

2 Jan 2027. New stronger structural theorem generalizing C3-431/C3-435 and the complementary D-jet, with no need to force a repeated root or enumerate degree/factor/point centers. It is degree-uniform even when the degree grows with X. It does not by itself remove the nonpersistent surface barrier; its motivation is to combine with a genuinely short-height auxiliary relation from a weighted kernel lattice.

Use a,b positive coprime, a<b, L=a+b,v=ab,D=v²,E=L²−v,Q=L(c0+x)+v, QR=Dk+E. Let α,β,γ,μ,K=μ−α>0,u (0<u<γ) denote dyadic log-X ranges as usual. For precision write β_L=log_X L,D_X=log_X D, which differ from β,D0=2α+2β by O(1/log X). Fix a target z. All strict exponent margins below uniform in a box. No upper bound on the coefficient polynomial degree is needed for the main rarity statement. Mahler measure is used exactly (not fixed-degree norm equivalence).

## 1. General modulus-factor cheapness lemma

Let modulus M≥2 integer, λ=log_X M, rational k0 integral at every p|M. Let nonzero C∈Z[k] degree s≥1 have shifted divisibility
 C(k0+MT)/M^ρ ∈ Z_(p)[T] for all p|M
with integer ρ≥1 (δ=s−ρ, possibly negative). In the physical L-jet M=L,k0=k*=-E/D, variable scale X^K. In the D-jet use M=D,k0=x*=-Q0/L, variable scale X^u instead. State general variable scale X^t≥1. Suppose
 log_X Mahler(C(X^t k)) ≤ s t+e.
Write C=c_g∏_i F_i^{m_i}, F_i primitive irreducible over Z, degrees d_i≥1 with Σ m_i d_i=s. Set f_i=log_X Mahler(F_i(X^t k))−d_i t≥0 (nonzero integral leading coefficient). Thus exact Mahler multiplication gives log_X|c_g|+Σ m_i f_i≤e.

For each p|M write b_p=v_p(M) and a_{i,p}=content valuation of F_i(k0+MT). The invertible local translation by k0 preserves primitivity; scaling by M shows 0≤a_{i,p}≤d_i b_p. Let τ_{i,p}=d_i b_p−a_{i,p}≥0. From shifted C content and multiplicativity,
 Σ_i m_i τ_{i,p} ≤ δ b_p+v_p(c_g).
Allocate scalar content per factor:
 c_i:=∏_{p|M} p^{m_i τ_{i,p}}  (positive integer),   g_i=log_X c_i.
Then ∏ c_i divides |c_g| M^δ. If δ<0 the latter is indeed an integer since the deficit inequality implies M^{−δ}|c_g. Consequently
 Σ_i (g_i+m_i f_i) ≤ e+δλ.
There is some irreducible factor satisfying the exact average bound
 g_i/m_i+f_i ≤ d_i η,   η:=(e+δλ)/s.                   (1)
If e+δλ<0 no such C is possible. No enumeration of degrees, factors or the c_i is made.

If η is strictly below (λ−t)/2, the cheap factor in (1) is rational linear. Indeed, for any nonlinear factor of degree d=d_i≥2, multiplicity m=m_i, normalize F_i(k0+MT) by p^{−a_i,p}; its discriminant is locally integral. Discriminant scaling and the allocated scalar give
 v_p(disc F_i)≥(d−1)(d b_p−2τ_{i,p}),
 M^{md(d−1)} | disc(F_i)^m c_i^{2(d−1)}.              (2)
The integer on the right is nonzero because irreducible F_i over characteristic zero is separable. The elementary root bound
 |disc P|≤2^{d(d−1)} Mahler(P)^{2(d−1)}
for arbitrary degree d follows by |z_i−z_j|≤2 max(1,|z_i|)max(1,|z_j|) and the product formula for Mahler. Apply it to F_i(X^t k) and undo variable scaling. By (1),
 |disc(F_i)^m c_i^{2(d−1)}|
 ≤ 2^{md(d−1)} X^{md(d−1)(t+2η)}.
This contradicts (2) as soon as λ−t−2η>log_X 2. In any fixed positive margin region this holds for all large X, uniformly in EVERY d,m. In particular, the conclusion does NOT require disc(C)=0, C to have a repeated factor, or any fixed-degree coefficient norm constants.

For the resulting primitive linear factor F(k)=r1 k+s1, r1>0, write U=log_X max(r1,|s1|X^{−t})≥0. Its exact Mahler gives f=U, and (1) becomes
 g/m+U≤η,                                              (3)
where g is the allocated log-content. The definition of c_i ensures the full local shifted degree-one content is recovered by c_i, regardless of δ or the other factors. This is the key replacement of a high-multiplicity-root argument by weighted-average content cheapness.

## 2. L-side all-center rare pairs

Take M=L,t=K,k0=-E/D. For the primitive linear factor, local content valuation after shift equals min(b_p,v_p(r1−a²s1)): if p|r1 then s1 is a unit; otherwise the coefficient of T has valuation b_p, and v(r1k*+s1)≡r1−a²s1 mod L with v unit. Define A=r1−a²s1. Since c_i has valuation m(b_p−content), (2)'s degree-one analogue is simply
 L^m | c_i A^m.
If η≤η0<2α with fixed margin, A≠0 since r1≤X^U≤X^η0<a². Put G0=gcd(L,|A|), M0=L/G0. The preceding local formula gives M0^m=c_i (in particular M0^m|c_i), hence M0≤X^{η0−U} by (3).

For fixed a,r1,s1 and dyadic U, choose divisor-many G0|A and at most X^{η0−U+o(1)} values of M0. A is nonzero of polynomial size independently of the curve degree, since η0 bounded. Count r1,s1 by X^{K+2U+ε}, a by X^α. Thus total pair exponent ≤α+K+η0+U≤α+K+2η0. Count ALL labels by k and divisor Q|Dk+E>0, obtaining
 # genuine labels on all exceptional (a,b)-pairs ≪_ε X^{α+2K+2η0+ε}.      (4)
No m, c_i, s, other factor, original scalar content, coefficient, or center enumeration is needed; only O(log X) dyads in the bounded U. In particular (4) is uniform over arbitrarily growing degrees and any union of selected coefficient polynomials obeying the surplus condition.

Suppose η0 is a fixed positive value or affine box exponent with strict margins
 η0< min{ (β−K)/2, 2α, (z−α−2K)/2 }.
If a selected coefficient C has degree s≥1 and taper multiplicity ρ≥1 as above, every pair admitting ANY C with
 log_X Mahler(C(X^K k)) ≤ sK+s η0−(s−ρ)β_L
lies among the exceptional pair family (4), negligible below target z. Outside that family the reverse strict bound holds. The gain is LINEAR in s when ρ=s, or whenever δ/s is bounded below η0/β_L by a fixed margin. This treats simple/squarefree C as well, not merely repeated leading root cases. For δ<0 it strengthens the direct content gain (ρ−s)β_L by sη0. Degree-zero coefficients retain the direct content bound.

For leading coefficient C=[x^i]G, exact multivariate Mahler Jensen gives
 Mahler(G(X^u x,X^K k)) ≥ X^{i u} Mahler(C(X^K k)):
integrate the univariate x Mahler measure at each k on the unit circle, whose leading coefficient is a lower bound. Thus for full leading degree s=ρ=r=j,
 H_M(G)> i u+jK+jη0
outside the rare pairs, with H_M the log-X scaled multivariate Mahler measure. This implies the same lower bound for the coefficient L2 norm (Mahler≤L2 by Jensen). For taper coefficients C_h=[x^{i−h}]G, allow the exact binomial loss log_X binom(i,h), since for each k the absolute h-th coefficient from the top is bounded by binom(i,h) times the univariate x Mahler measure (root elementary symmetric sum). In particular the coefficient-level theorem is completely degree-uniform, and for h fixed or s comparable to i this binomial loss is controlled explicitly; no silent absorption into X^ε.

## 3. D-side all-center rare pairs, no large-multiplicity restriction

For the complementary taper A_h(x)=[k^{j−h}]G, projective Hasse y-jet at y=1/k supplies
 A_h(x*+DT)/D^ρ ∈ Z_(p)[T] (p|D), ρ=r−h, x*=-Q0/L.
Use §1 with M=D,t=u. Let η0<min{(D0−u)/2, α+β, (z−γ−K)/2} with strict margin. If
 log_X Mahler(A_h(X^u x)) ≤ s u+s η0−(s−ρ)D_X,
the cheap linear factor is r1 x+s1, primitive, r1>0, m≥1, and g/m+U≤η0 with U=log_X max(r1,|s1|X^{−u}). Put t1=s1−r1 c0, so the absolute linear form is r1 c+t1 and |t1|≪X^{U+γ}, uniformly across centers. At p|D, its shifted content is min(v_p(D),v_p(Lt1−v r1)), using L a unit. The c_i allocation restores full linear content:
 D^m | c_i (L t1−v r1)^m.
If t1=0 then primitivity forces r1=1; D=v² implies v^m|c_i and g/m≥α+β−o(1)>η0, impossible. Otherwise t1 is a nonzero polynomial-height integer.
Put G0=gcd(v,|t1|), M0=v/G0. For p|v with b=v_p(v), w=v_p(t1)<b, the valuation of Lt1−v r1 equals w exactly. From D^m divisibility,
 2m b≤v_p(c_i)+m w  ⇒  2m(b−w)≤v_p(c_i).
If w≥b no residual valuation. Thus M0^{2m}|c_i; M0≤X^{(η0−U)/2}. Fix r1,t1 (count X^{γ+2U+ε}) and U dyad; choose G0|t1 divisor-many, residual M0 as bounded, then v=G0M0 has divisor-many possible a,b. No pre-fixed a or center. Count all genuine labels by k and divisor Q. Hence
 # exceptional genuine labels ≪_ε X^{γ+K+2η0+ε}.                         (5)
Uniform in arbitrary degrees, even simple factor, without the previous restriction m≥2δ: the borrowed D^δ content has already been charged inside the linear degree surplus sη0−δD_X. Full selected dual multiplicity δ=0 gives linear-in-s gain; partial δ positive bounded proportion of s is also covered. For the actual retained region μ≥γ, the dual base exponent γ+K≤α+2K leaves at least as broad a rare-pair budget as the L-side. t1=0 is explicitly excluded by η0<α+β, not by assuming a generic root location.

## 4. Scope and useful quantitative distinction

The previous subdiscriminant theorem gave degree-growing √s surplus with high repeated multiplicity; this new averaged content proof gives sη0 surplus, even when C is squarefree. It allows uniform growing-degree height reasoning because discriminant constants cost only log_X 2 per root-pair unit and Mahler norm is exact. It does not rely on a global factor count or degree-dependent divisor bound. Only the cheap linear root is counted, and its coefficients and modulus residual remain polynomially bounded independently of degree.

At the balanced endpoint box, L-side η0 can be any fixed value <1/21 (λ_L=β−K=2/21, rare budget 1/3−α−2K=2/21); D-side full selected multiplicity allows η0<1/14 (rare budget 1/3−γ−K=1/7). These are illustrations of open structural regions, not another LP optimization. The L critical family still needs more height than this at full width to reach zero curve cost; D-side top A degree 2r at multiplicity r has too large δ=r for the displayed sufficient surplus. Crucially the independent nonpersistent/refinement surface barrier remains. The next task is to establish genuinely short-height auxiliary relations in the weighted integral kernel lattice and use the new linear degree gain; mere rank deficiency is insufficient.


Independent internal mathematical cross-check completed in full within the stated conditions. No external human review or proof of the global 1/3 endpoint.
