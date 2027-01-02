# Gemini Round 12 restricted audit: anchored gcd and short-coordinate multiplicity

January 2, 2027. Independent mathematical AI review of the local Round 12 submission. Preserve the original local branch; this note records only verified or corrected statements. No external peer review or new global exponent is claimed.

## 1. High shared product gcd

For the genuine full rows on coprime labels a1,a2, put L=a1 a2, d=a2−a1, q=bc, q′=b′c′, δ=m2−m1, δ′=m2′−m1′, w=Lδ−d=qt and w′=Lδ′−d=q′t′, and g=gcd(q,q′). The weak congruence m_i≡−abar_i−sbar (mod q) implies H_i=m_i−m_i′≡s′bar−sbar (mod g) for both labels, so g divides δ−δ′=H2−H1. On half-open windows m_i,m_i′ in [M,2M), |H2−H1|<2M; for closed endpoints use g>2M instead. Thus g≥2M forces w=w′ under the half-open convention. If M≤g<2M and w≠w′, δ−δ′ is one of ±g. These identities were already established and are not a new sector closure.

Fix a genuine first full tuple. Choose g|q, divisor-many choices. Then δ′−δ is a multiple of g, with O(1+M/G) possibilities on g~G; w′=Lδ′−d is nonzero, and divisor recovery gives q′|w′, t′, ordered physical factors b′,c′ and unique weak m lifts. If S is the actual first full pair count, the resulting selected off count is O(X^ε S(1+M/G)); Round 12 instead substitutes the larger raw A²M. At the cap, the reviewed self-consistent bootstrap of C3-533 and C3-537 absorbs g≥Z^10, stronger than the 2M cutoff alone. The raw bound A²M(1+M/G) is valid but does not improve the existing actual argument. If G=Z^γ, its cap exponent is 62−γ below M, not 62−G with G interpreted as the actual magnitude.

## 2. Exact same-t short-coordinate collapse

Use the exact short cross-plane determinant of C3-524 with g=(q,q′), q=gu, q′=gv, P0=guv and short coordinates u_i^0. If t=t′, the equation a1 u2^0−a2 u1^0=v0(t−t′) forces u_i^0=0 on coprime labels when |u_i^0|<a_i. Choose the Dirichlet approximating fraction r/v0 in reduced form; then v0 divides both labels, so v0=1. The exact retained congruences force L|u−v≠0; hence g≪Q/L. The physical center proximity is O(M/Q) from the actual short lift, stronger than the generic Dirichlet radius 1/D, but this supplies no proven density saving. Counting t and the q,q′ residue classes gives O(X^ε A²T(Q/L)^2)=O(X^ε QM), cap Z50; this is not the needed Z42. Sparsity of two coordinates and a Dirichlet gain cannot be multiplied without an actual joint count. With g≤Z6, the hypothetical squared factor (gM/Q)^2 would save Z16 at cap, not Z8; both versions are unproved.

## 3. Repaired nonzero-t-gap outer multiplicity

For Δt=t−t′≠0, fixing (a1,a2,u1^0,u2^0) in the exact short determinant determines v0 and Δt up to divisor-many choices because a1u2^0−a2u1^0=v0 Δt≠0. The raw submission claims the congruences a_i|(P0 u_i^0+v0(u−v)) uniquely determine v mod L because 0<v0<D<A. This does NOT imply v0 is a unit modulo composite labels. In the form
  (g u u_i^0−v0)v≡−v0 u (mod a_i),
each occupied solution with u,v units has coefficient gcd gcd(v0,a_i), giving only uniqueness modulo a_i/gcd(v0,a_i). E.g. a1=9,a2=5,v0=3,g=u=1,u1^0=0,u2^0=2: v=13,28,43 modulo 45 satisfy these two congruences, and the short determinant gives Δt=6. These are congruence counterexamples, not genuine full rows.

The actual sharp first-layer counting claim can be repaired from a separate exact relation, not the flawed cancellation. The raw products satisfy
  q t ≡ q′t′ ≡ −d (mod L),
so P0 Δt+d(v−u)≡0 (mod L). Equivalently
  v(g u Δt+d)≡u d (mod L).
The right side is a unit on the true mask (coprime labels and q,q′ units L), thus the coefficient is a unit on every occupied actual tuple. For fixed outer labels, g,u and recovered Δt, the genuine v therefore lies in one residue modulo L. Summing g and u gives O(X^ε (Q+Q²/L)); on a dyadic G the bound is O(X^ε(Q+Q²/(GL))). This counts a raw enlargement, not full-integrality density. The resulting cap first-layer bound Z38 overall is correct after repair, but vastly exceeds the average Z4 budget. Later layers are conditional arithmetic ledgers, not estimates. The gamma-dependent floor Q must be retained.

## 4. Phase diagnostics and reproducibility

Exact local Python rerun exited 0; it checked 35 genuine full off-diagonal collision examples, 1 same-w, zero g≥2M with distinct w, and two physical-row-pair groups admitting multiple H-pairs. The signed modular identity and the overlapping product-modulus CRT examples reproduced with exact fractions. These finite tests check arithmetic identities and illustrative scale arithmetic, not analytic density or the conjecture. The local Lean source explicitly states it was not compiled; no Lean kernel verification was performed.

The R12 absolute/CS diagonal budgets including the lifted N=Z40 threshold Z42 are useful scoped diagnostics, not general impossibility statements and not a signed mean. The current actual low-g goal is substantially narrower through prior self-consistent pruning, but both nonzero cross determinants, low gcd and genuine weighted frequencies remain open. The global candidate remains 29/86, not 1/3.

Independent reviews by two mathematical AI reviewers passed the corrected algebra and restrictions; no claim of external peer review, novelty of the already known high-g lemma, or endpoint proof.
