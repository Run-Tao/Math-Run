# C3-250 — A stronger pair-lcm heavy-fiber deletion for the actual m-only triple route

Status: deterministic elementary two-neighbor lcm count, independently audited. It materially strengthens the previous pair-lcm separation A Q/M, by discarding fibers dominated by such pairs. It does not estimate the generic high-lcm triple sector and does not establish the endpoint.

## 1. Fixed-pair geometry

Use actual coprime ordered b,c, q=bc~Q=BC, s=b+c~B, B~C, a~A≤O(B), m in a fixed positive interval of scale M≪Q. An m-only neighbor satisfies
    gcd(a,q)=1, m+bar a≡−bar s (mod q).
Write Λ=Q/M, J=A/Λ≥c>0, and ρ=A/B. For fixed q,s,a the m label is unique.

As in the previous low-lcm triple argument, one may keep one neighbor from each rational resonance class D=m a s/(a+s) in each fiber, losing at most X^ε, since a fixed positive rational D=P/R gives a|(P s). Alternatively one may discard equal-D pairs and the corresponding exceptional triples in high-degree fibers. Fix two distinct retained neighbors with fixed labels a_1,a_2,s and distinct D values.

Put L=lcm(a_1,a_2,s), c_i=L/a_i+L/s, g=gcd(c_1,c_2), and C=c/g primitive in Z². The product q is a unit modulo L. Its canonical inverse t∈[1,L) and integer n=(qt−1)/L give
    m_i=n c_i−q z_i,
    w_i=t c_i−L z_i=(L m_i+c_i)/q,
for integral z_i,w_i. Here c_i~L/A, 0<w_i≪L/Λ, and z=(t/L)c−w/L lies at perpendicular distance O(1/Λ) from the line through C.

The scalar v=det(C,z) is a nonzero integer: if it were zero, z would be proportional to c and hence m_i/c_i equal, contradicting distinct D_i=L m_i/c_i. Its size obeys
    |v|≪L/(A g Λ).
Thus there are O(L/(A g Λ)) possible nonzero v; the bound has no additive one because if the range is too short, occupation is impossible.

For a fixed v, all integral z solving det(C,z)=v lie in a translate of Z C, since C is primitive. Choose one integral anchor z_0, if it exists, and write z=z_0+x C. Projection onto C in z=(t/L)g C+O(1/Λ) puts x in an interval of length g+O(1), with shift depending on the anchor. Hence O(g) values of x. For each fixed z, the small w bound restricts t via either c_i to an interval of length O(J), so O(J) possible integers t. Each occupied t is a unit, and q is fixed to its inverse class modulo L; there are O(1+Q/L) possible q. The divisor bound counts ordered factor pairs b,c for each q; their actual sum s and all restrictions only decrease the count.

The fixed ordered labels therefore admit
    <<_ε X^ε (L+Q)/Λ²                             (1)
actual distinct-D pairs. This is valid for every L, not only below the previous rank-one cutoff AΛ, and needs no factorization statistics.

## 2. Aggregate through a larger pair-lcm cutoff

For a dyadic L~L_0, summing the lcm and choosing the three labels from its divisors gives O_ε(X^ε L_0) possible label triples. Combining with (1),
    P_{L_0} <<_ε X^ε L_0(L_0+Q)/Λ².
In particular the total ordered distinct-D pair mass with L≤U≤Q is
    P_{≤U} <<_ε X^ε U Q/Λ² = X^ε U M²/Q.          (2)
All sums are over actual ordered factor-pair fibers, and repeated q cause only divisor factors. The number of dyadic intervals is subpower.

Choose U=Q ρ^(2/3+η) with any fixed η>0 (if fixed comparison constants give ρ>1, cap U by Q; this has no effect on the hard asymptotic ray). Then (2) is at most
    X^ε M² ρ^(2/3+η).
For any fixed small c>0, call a retained fiber small-pair-lcm-heavy if its ordered distinct-D pairs with L≤U number at least c R_e², where R_e is the retained degree. There are O(Q) actual edge labels; by Cauchy-Schwarz the sum of their R_e is
    <<_ε X^ε (Q P_{≤U})^(1/2)
     <<_ε X^ε M (ABC)^(1/3) ρ^(η/2),             (3)
using B~C. Thus heavy fibers from this larger pair-lcm range contribute at most the endpoint scale, and strictly save a power on each fixed adjacent ray with ρ a negative power of T.

After removing these heavy fibers, the triples with any pair violating L2>U number at most 3 c R_e³ by a union bound, as in the high-mutual-gcd deletion. Choose c sufficiently small so the combined finite list of prior triple deletions and this new one still leaves a fixed positive proportion of all ordered triples in each remaining high-degree fiber. Consequently the sufficient high-lcm triple target may impose, for ALL three pairs,
    lcm(a_i,a_j,s)>Q ρ^(2/3+η),
in addition to distinct D, noncollinearity, no pair-cancellation, low mutual gcd and gcd(a_i,s), and the existing high-triple-lcm threshold. Small-degree fibers and the previous exceptional/heavy fibers retain their prior endpoint-compatible bounds.

At balance A~B, M~B^(4/3), Q~B², this raises the pair-lcm cutoff from AΛ~B^(5/3) to U~Q~B². On the adjacent T21 ray A=T^(3−δ), M=T^(4+δ/3), Q=T^6, it raises the threshold from T^(5−4δ/3) to T^(6−(2/3+η)δ), with removed contribution T^(7−ηδ/2+ε). At historical T35, it gives U=T^(28/3−η) and removed contribution T^(35/3−η/2+ε), again endpoint compatible. The remaining high-lcm incidence count is open.

**Internal review:** proof and scale transfer passed independent review and coordinating checks. No human peer review. This is an unconditional heavy-fiber deletion, not a new global exponent.
