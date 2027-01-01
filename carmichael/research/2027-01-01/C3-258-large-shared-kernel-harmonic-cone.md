# C3-258 — Large shared pair-kernel pruning of the harmonic cone

A local absolute estimate extending the six PR15 windows (PR #7 head c5825dbb, C3-Codex-15). No signed complement, global exponent, or external novelty claim. Parameters and the per-tuple absolute shell cost are as in the independently audited C3-Codex-15 §1: X=T^21, fixed 0<δ≤1/100, 0<η≤1/20, N≈jk≪T^(4+11δ/6), S=Nλ², λ=T^(-δ), ℂ≍T^(3+δ/2), Λ≍T^(-3+3δ/2). On shell ℓ≥0 with |√n−√r−√s−√t|≤w=c 2^ℓ Λ/√N the tuple weight is at most X^ε(ℂ/N)2^(-Dℓ), any fixed D. Truncate 2^ℓ≤T^(1/10) by polynomial range and arbitrary decay.

**Claim:** In any of the three complementary pairings, if the greatest common divisor g of the squarefree kernels of the two pair products obeys g≥T^(28/5+47δ/30+η), the total absolute contribution is ≪ε X^ε T^(7−η). The nr|st pairing actually has main term ≪ε X^ε T^(7−5η/3). No size restriction on the full product kernel is required.

For nr|st write nr=g p u² and st=g q v², g,p,q pairwise coprime squarefree. This exact representation follows by taking the gcd of the two kernels; each product has divisor-many lifts to the original radicands. From the near-cone defect, (√n−√r)²−(√s+√t)²=O(w√S), hence ||2√g(u√p+v√q)||≪2^ℓ Λλ. Fix dyadic g≈G≥constant*T^(28/5+47δ/30+η), p≈P1, q≈P2. The square-part scales are W1=N/√(G P1), W2=S/√(G P2), each ≳1 on a nonempty block. Thus P=P1P2≪N²S²/G² and G≪S². Enlarge all variables to fixed dyadic intervals up to harmless fixed constants, and discard arithmetic masks. The box size is O(G P W1 W2)=O(NS√P).

Let M_*=N, Δ_*=C_0 2^ℓ Λλ, for a sufficiently large fixed C_0 absorbing the defect constant. Choose
    F=max(1, floor(c_0 min((G/√M_*)^(2/3), Δ_*^(-1)))) ,
with c_0>0 a sufficiently small fixed constant. In every nonempty large-G block and the retained shells both quantities tend to infinity by fixed powers; thus F is comparable to the minimum and F Δ_*≤c_0. A constant multiple of the height-one Fejér kernel of bandwidth F majorizes the near-integer condition, with coefficient O(F^-1) at every |h|<F. For fixed p,q,u,v and 1≤h<F, the phase 2h √g(u√p+v√q) has second derivative in g of size h M_*/G². The ordinary second derivative estimate gives
    |sum_g e(2h √g(u√p+v√q))|≪√(h M_*)+G/√(h M_*).
After dividing by the box and summing modes with their Fejér coefficients, the relative cost is
    ≪ F^-1+√(F M_*)/G+(F M_*)^-1/2 .
Since G≪M_*², F≪M_* and the last term is absorbed by F^-1. Since F≤c_0 (G/√M_*)^(2/3), the middle term is O(F^-1) too. Therefore the relative bound is O(M_*^(1/3)G^(-2/3)+Δ_*). The estimate uses positivity before dropping masks, not a smoothed treatment of a signed coefficient on the complement.

Multiply by the dyadic box and the per-tuple cost to bound the shell by
    X^ε 2^(-Dℓ) [ ℂ N^(4/3) S²/G^(5/3) + C_0 2^ℓ ℂ Λλ N S²/G ] .
Both powers grow with N, so substitute N=T^(4+11δ/6), S=T^(4−δ/6). The numerator exponents are 49/3+47δ/18, and 12+5δ/2 respectively, before the shell factor. Substituting G≥const*T^(28/5+47δ/30+η) makes the first ≤7−5η/3; the second is at most 32/5+14δ/15−η <7−η. There are subpower-many blocks (including G) and shells sum using D>2.

For ns|rt (or nt|rs) use (√n−√s)²−(√r+√t)²=O(w√N), with the same positive combination of radicals. Both products now have square-part lengths M_*/√(G P_i), M_*=√(NS)=Nλ, Δ_*=C_0 2^ℓ Λ. The box is again NS√P, P≪N²S²/G², G≪M_*². Apply the same Fejér argument, giving first numerator ℂ N^(4/3)S² λ^(1/3), with exponent 49/3+41δ/18, and second numerator ℂΛ N S² with exponent 12+7δ/2. At the stated common G threshold these are at most 7−5η/3 and 32/5+29δ/15−η <7−η. Each cross pairing could in fact lower its threshold exponent from 28/5+47δ/30 to 28/5+41δ/30.

The sum over the three pairings changes only an absolute constant. This large shared-kernel criterion is not a small full-product-kernel criterion: e.g. the joint range permits P with exponent 24/5 at δ=0 near G exponent 28/5, well above 32/11. The result gives only a further absolute pruning condition on the dual near-cone shell. It makes no claim about the remaining generic independent squareclasses, the signed cancellation estimate, or the global C3 candidate.

Verification: algebraic exponent arithmetic and the direct Fejér/second derivative proof were checked by the proposing agent. Independent review passed (review14 and coordinating review). No human peer review.
