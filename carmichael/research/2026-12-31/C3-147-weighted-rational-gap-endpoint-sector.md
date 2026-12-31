# Endpoint rational-gap sectors from the existing V2.1 resultant

Independently AI-cross-audited application note, 31 December 2026. The underlying resultant is **not new**: manuscript V2.1, Section 6 (lines 227–241 in C3-Manuscript-v2.1-58-over-169.tex), already uses the same positivity and fixed-line divisor argument for exceptional lattice lines. This note states its unconditional rational-gap application and a weighted cover. C3-95 and C3-103 treat large gcd/norm witnesses involving prescribed forms/gaps rather than these small absolute gaps.

Let a<b<c positive integers be pairwise coprime, m,k positive with
    abc k=m(ab+bc+ca)+a+b+c,
and use ordered dyadic scales a~A,b~B,c~C,m~M, ABCM³≤X. Put s=b+c,h=ak−m>0,L=1+a²k,Q=bc+a s. Then h Q=L s+a, k≪M/A. All coefficients and choices below have polynomial height X^{O(1)}.

**Fixed rational-gap bound.** Fix positive integers q,ℓ≤X^{O(1)} and an integer d=q c−ℓ b. For fixed a,k,d, at most X^ε actual tuples exist. Indeed b=(q s−d)/(q+ℓ), c=(ℓ s+d)/(q+ℓ), so
    (q+ℓ)² Q=qℓ s²+[(q−ℓ)d+a(q+ℓ)²]s−d².
Modulo Q we have L s≡−a. Multiplying by L² gives Q dividing the positive integer
    R=L² d²+a L(q−ℓ)d+a² L(q+ℓ)²−a² qℓ
     =(L d+a(q−ℓ)/2)²+a²(L−1/4)(q+ℓ)²>0.
Thus divisor-many Q, at most two s per Q by the degree-two equation (coefficient qℓ>0), then b,c,h,m are uniquely recovered if integral and valid. This argument neither requires nor proves primality.

Consequently for fixed q,ℓ and |q c−ℓ b|≤D (D≥0), the box count is ≪_ε X^ε M(D+1): there are ≪M choices of (a,k) and O(D+1) integers d. If D≲(ABC)^{1/3}, this is the desired endpoint bound X^{1/3+ε}. In particular at B≈C and A<B by a fixed power, the ordinary near-diagonal sector c−b≲(AB²)^{1/3} is genuinely smaller than the old BM cap. At the T35 box it removes gaps ≤T^{14/3} up to constants, but generic gaps ∼T⁵ remain.

**Weighted union of rational sectors.** Put G=(ABC)^{1/3}, R=C/B≥1, η>0 fixed. For any Q0≤(G/R)^{1/2}, consider tuples for which some q≤Q0 and ℓ≥1 satisfy
    |q c−ℓ b|≤D_q=G/(R q^{2+η}).
The number of relevant ℓ for each q is O(R q +D_q/B+1); since G≤C (A≤B≤C), D_q/B≤C/(R B q^{2+η})=1/q^{2+η}, so O(Rq) labels suffice. Summing the preceding bound gives
    N ≪_ε X^ε M Σ_{q≤Q0} R q(D_q+1)
      ≪_{ε,η} X^ε M [G Σ q^(−1−η)+R Q0²]
      ≪ X^{1/3+ε}.
This covers exceptionally close rational ratios, approximately |c/b−ℓ/q|≤G/(C q^{3+η}); the exact condition is the integer gap above.

**Scope and remaining work.** The major-arc union is a strict genuine subregion of live boxes, not a global endpoint proof. Generic Dirichlet approximation q≤Q would give |q c−ℓ b|≲B/Q, but summing all labels costs ≲M C Q; no endpoint saving. Any deterministic line cover of the entire B×C rectangle needs ≫C lines (each positive-slope primitive line contains O(B) points), so this divisor bound alone cannot save from BM when C≥B. A successful continuation needs arithmetic concentration/weighted incidence on the actual solution set, or a separate saving on the complementary ratios. No originality is claimed for the resultant identity itself.
