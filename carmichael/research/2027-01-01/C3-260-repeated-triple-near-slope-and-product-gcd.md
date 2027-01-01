# C3-260 — Actual repeated-triple deletions by reciprocal slope and product gcd

## 1. Deleting duplicate ordinary triples with nearby reciprocal sums

Joint geometry/energy arithmetic result, 2027-01-01. It applies to the actual coprime factor-pair sample in the surviving low-primitive-gcd sector. It bounds occurrences of a triple that have a nearby *different* companion row, not all occurrences of that triple at distant rows. The global exponent does not change.

**Set-up.** A row consists of an unordered actual factor pair (b,c) with q=bc≈Q, s=b+c≈B, gcd(q,s)=1, B comparable to C and Q≈B². Sorting the pair prevents the two orderings from being treated as distinct rows. Write x=s/q=1/b+1/c and ρ=A/B. At each edge a≈A, m≈M and k≈K=M/A are positive integers with
    aqk = (q+a s)m+a+s.
Consequently k/m−1/a=x+(1+s/a)/(q m). Let R₀=C(1+ρ⁻¹)/(QM) for a sufficiently large fixed dyadic constant. Work in boxes where R₀=o(M⁻²) and BR₀=o(K⁻¹); this holds on the adjacent 0≤δ≤1/10 and historical T35 rays below. All integer quantities have polynomial height in X.

**Farey exclusion and divisors.** Let two distinct rows share a label a with |x₁−x₂|≤c/M², where c>0 is a sufficiently small dyadic constant. Since different k_j/m_j have separation ≥1/(m₁m₂) and the correction terms are O(R₀), necessarily k₁/m₁=k₂/m₂. Hence |x₁−x₂|≤R₀. Write m_j=d_j m₀ where d₁,d₂ are coprime. The same equality gives k_j=d_j k₀ with the same positive integer k₀. Thus d_j divides gcd(m_j,k_j). Write Δ=s₁q₂−s₂q₁. Clearing denominators gives exactly
    a[Δ d₁d₂ m₀+q₂d₂−q₁d₁]=q₁s₂d₁−q₂s₁d₂.
The right-hand side cannot vanish. If it did, d₁/d₂=x₁/x₂. The left fraction, unless one, differs from one by at least 1/d₂≫1/K; the right fraction differs from one by O(BR₀)=o(1/K). Equality would therefore imply d₁=d₂, x₁=x₂. Reduced s_j/q_j and the actual factor-pair shape then imply identical unordered rows, contrary to the hypothesis. Therefore if both edges have gcd(m_j,k_j)≤G, each choice of (d₁,d₂) leaves only divisor-many possible a. The number of common labels with these gcd caps is ≪X^ε G². In particular an ordered triple of distinct such common labels costs ≪X^ε G⁶ per pair of distinct nearby rows.

**Elementary actual row-pair energy.** An anchored row has x-distance ≤R₀ from another only if |Δ|≪Q²R₀. Given the anchor (q,s), writing Δ=s q'−s' q, the second actual pair satisfies
    (s b'−q)(s c'−q)=q²+sΔ.
The right side is nonzero on actual samples: a vanishing factor would require s|q, contradicting gcd(s,q)=1 and s>1. Every signed integer divisor of this polynomial-height integer gives at most one b' (and complementary c'), so there are ≪X^ε partners per Δ. There are O(Q) anchors. The resulting near-pair/triple mass is ≪X^ε Q(1+Q²R₀)G⁶.

**Sharper actual row-pair energy.** O. Robert and P. Sargos, “Three-dimensional exponential sums with monomials”, J. reine angew. Math. 591 (2006), Theorem 2, (5.1)–(5.2), author PDF https://perso.univ-st-etienne.fr/rool6510/robert-2006-crelle.pdf#page=12 ; publisher DOI https://doi.org/10.1515/CRELLE.2006.012 . Their bound for four integers in (N,2N] with |n₁^α+n₂^α−n₃^α−n₄^α|≤δ N^α is ≪N^ε(N²+δ N⁴), for α fixed, α not 0 or 1. Take α=−1 and δ=N R₀ to obtain ≪X^ε(B²+B⁵R₀) when all four range in the same dyadic interval around B. If b and c live in different comparable dyadic intervals, partition the differences 1/b−1/b' and 1/c'−1/c into bins of width R₀; only neighboring bins interact. Cauchy–Schwarz over each of the three bin offsets bounds the total by three times the geometric mean of the two difference-bucket energies. Each such sum of squared bin masses is bounded by the same-interval theorem, with N=B or C. Actual mask restrictions only decrease this majorant. The (ordered) distinct near-pair/triple mass is therefore ≪X^ε(B²+B⁵R₀)G⁶.

**Scales and what can be deleted.** The independent high-gcd edge deletion allows G≈max(1,ρ⁻¹/³) for the residual graph, with any required subpower slack absorbed in X^ε. On adjacent A=T^(3−δ), B=C=T³, M=T^(4+δ/3), Q≈T⁶, we have R₀≪T^(−10+2δ/3). The elementary mass is ≪X^ε T^(8+8δ/3) for δ≥0, below the benchmark A M³/Q=T⁹ when δ<3/8. The sharper mass is ≪X^ε T^(6+2δ) for δ≤1/10. On the historical box A=T⁴, B=C=T⁵, M=T⁷, Q≈T¹⁰, one has R₀≪T⁻¹⁶ and G≈T^(1/3), yielding ≪X^ε T¹² by the sharper energy versus A M³/Q=T¹⁵. Each triple occurrence admitting at least one close distinct companion (with the three labels in common and gcd-capped edges on both sides) contributes at least one to the bounded pair/triple mass. Those occurrences can be charged at endpoint cost. The surviving occurrences of any one repeated ordinary triple consequently have mutual x-separation >c/M². Neither source proves that the remaining far-apart companions are sparse.

## 2. A codegree bound for two actual rows with a large common product divisor

2027-01-01. This applies at any angular separation and for arbitrary overlap among the common labels a. It handles a set of far-separated repeated ordinary triples, not the generic small-gcd case.

Write the row labels as unordered pairs with q_j=b_j c_j≈Q and s_j=b_j+c_j≈B, gcd(q_j,s_j)=1 and q_j≥cB². Suppose a≈A is a common neighbor with positive m_j≈M and exact k_j. At either row the m-only relation gives
    m_j ≡ −a⁻¹−s_j⁻¹ (mod q_j),
since a and s_j are units. The exact high-digit equation gives a | q_j m_j+s_j, by reducing aq_j k_j=(q_j+a s_j)m_j+a+s_j modulo a.

For two different rows put g=gcd(q₁,q₂), Δ=s₁q₂−s₂q₁. Distinct unordered actual rows have Δ≠0: equality would equate the reduced fractions s_j/q_j, and the pair (s,q) specifies b,c up to permutation. Each shared neighbor then has d=m₁−m₂ in the same residue class s₂⁻¹−s₁⁻¹ modulo g, independent of a. Also a divides q₁q₂d+Δ; this integer is nonzero since |Δ|≪BQ<q₁q₂ for all sufficiently large B, while if d=0 that integer is Δ. As |d|≪M, each row pair therefore has at most O_ε(X^ε(1+M/g)) shared labels. This uses unique m,k for each actual a,row in the stated boxes (or counts distinct a only).

For g≥D≥1 the number of such ordered row pairs is ≪X^ε Q²/D: sum O((Q/t)²) over D≤t≪Q, overcounting all q_j multiples of t, and for each q_j there are divisor-many actual factor-pair labels. Cubing the common-neighbor bound and allowing order gives
    repeated triple mass ≪ X^ε (Q²/D)(1+M/D)³.
If D=(Q³/A)^(1/4)≤M, this is ≪X^ε A M³/Q, the ordinary triple benchmark. In the adjacent box (A,B,M,Q)=(T^(3−δ),T³,T^(4+δ/3),T⁶), D=T^((15+δ)/4), less than M. In the historical T35 box (T⁴,T⁵,T⁷,T¹⁰), D=T^(13/2)<T⁷. One may charge each triple occurrence admitting at least one distinct common-triple companion with gcd(q₁,q₂)≥D to this pair/triple mass. This complements the near-reciprocal-slope deletion. Most distinct q_j can have small gcd, and this does not imply a comparable bound for those pairs.

**Independent review:** the close-row Farey and divisor arithmetic passed independent arithmetic review; the primary Robert–Sargos reciprocal spacing input and mixed-scale Cauchy reduction were checked in the geometry/energy lanes. The large product-gcd estimate passed Review14. Coordinating mathematical review passed. No human peer review; distant small-product-gcd common triples remain open.
