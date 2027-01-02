# Genuine far directional content compression and common-R gcd deletion

January 2, 2027. Independently reviewed exact positive arithmetic lemma on actual two-full-anchor rows; no generic small-content mean. This uses the physical first row as anchor and the surviving far-R nonzero gap.

Fix actual b,c, q=bc,s=b+c and two distinct full a labels with m_i,k_i,R_i=(q m_i+s)/a_i, Q_i=q+s a_i, Q_i R_i=D k_i+E, D=q²,E=s²−q. Define all Δ as second-minus-first. Work on Δa≠0, Δm and Δk both nonzero (already true in far mask), ΔR≠0 (true in far-R mask). Since Q_i,E units modulo q, R_i are q-units. Exact subtraction gives
  q Δm=a2 R2−a1 R1,
  q Δk=s Δm+ΔR.                                      (1)
Put g=gcd(R1,R2)>0, d=gcd(|Δm|,|Δk|)>0. Because g is coprime q, (1) gives g|Δm and g|Δk, hence d=g e with integer e>=1. Write R_i=g r_i, gcd(r1,r2)=1. Then e divides r2−r1 and a2r2−a1r1 by (1); each r_i is unit modulo e, since they are coprime and congruent there. Thus e|Δa, and u0=Δa/e is a nonzero signed integer. Conversely the prime-to-q part of gcd(Δa,r2−r1) divides e (multiply (1) through and cancel only q-units). Hence e and that gcd have the same valuations at every prime not dividing q; no equality claimed at q primes.

Let primitive signed direction λ=−Δm/d, μ=Δk/d, gcd(λ,μ)=1, L_dir=λ s+μ q=ΔR/d=(r2−r1)/e. For P_i=λQ_i+μ q a_i, the exact identities
  d P1=q a1 Δk−Q1Δm=−Δa R2,
  d P2=q a2 Δk−Q2Δm=−Δa R1
follow from (1), so
  P1=−u0 r2, P2=−u0 r1.                            (2)
There is no presumption λ is q-unit; if λ is a q-unit then the earlier directional gcd conditions apply and L_dir is coprime q,u0 (from P_i=λ q+L_dir a_i and coprimality of λ,q,L_dir). These primitive directions really do arise from the two full rows.

## Per-first divisor compression, all gcds

Subtract Q_i R_i=D k_i+E:
  Q2 ΔR=D Δk−s R1 Δa.
Divide the exact common factor g e=d:
  Q2 L_dir=D μ−s r1 u0, Q2=Q1+s e u0.               (3)
The right-hand integer is nonzero because Q2>0,L_dir≠0. Its magnitude is polynomially bounded in X. At fixed genuine first row, g is one of divisor-many positive divisors of R1. If g, primitive μ and u0 are fixed, (3) makes Q2 a divisor of this nonzero integer. There are divisor-many Q2, each gives e uniquely since s u0≠0, then a2, L_dir, R2=r1 g+d L_dir, Δk=d μ, m2 etc. Actual positivity/interval/full constraints can only reduce the recovered candidates; we make no relaxed equivalence claim or multiplier independence assumption.

Restrict actual |Δa|≲U_a, |Δk|≲J_k and dyadic g~G,e~E. The nonzero signed u0,μ have respectively O(U_a/E), O(J_k/(G E)) possibilities (empty if upper bound smaller than 1). Summing over the divisor-many g and then the divisor recovery in (3) gives per genuine first row
  ≪_epsilon X^epsilon U_a J_k/(G E²).                (4)
No cost for λ enumeration or each individual e in the dyad. This is an exact positive content-sensitive candidate count and can be combined with stronger estimates if available.

However at the advertised cap for the full gap ranges U_a=A=Z13,J_k=K=Z5, d=g e<=|Δk|≲K forces g e²<=O(K²)~Z10<A. Thus (4) alone cannot even improve the elementary per-first O(K) cap by choosing a large e (the budget is at best Z8). No endpoint or general large-direction-content saving is asserted from (4). The actual generic small-content sector remains.

## Genuine large common-R gcd sector

There is a simpler valid large g deletion: each possible g>=G_R is a divisor of the genuine first integer R1 and divides Δk by (1). Enumerate these X^epsilon possible divisors. The second physical k lies in its true dyad in a single residue class k1 mod g, hence has O(1+K/G_R) choices. At fixed actual b,c,k2 the exact identity Q2|(D k2+E)>0 gives divisor-many a2 (since Q2=q+s a2 injective), then m2 fixed. Therefore the aggregate actual large-common-R-gcd ordered pair count is
  ≪_epsilon X^epsilon N1(1+K/G_R).                  (5)
Using the inherited actual N1≪X^epsilon BM and box inequality BM Q<=X^{2/3} (2y+z+w=V0−B2<=2/3), choose
  G_R ≳ max(1, K BM Q / X^{2/3})
to fit the direct pair target, with constants and X^epsilon. At cap this is Z4: g>=Z4 suffices (g>=Z^{4+η} gives a strict margin from the nonconstant term, and the 1 term BM=Z33 already strict). All actual mutual gcd/near/far masks may be retained; Δk=0 separately old same-k divisor deletion. This is a scoped large common-R content deletion, not a gain for small g. No assertion that most actual pairs have large g.

Independent internal hostile audit passed gcd valuations, signs, actual divisor multiplicity and large common-R threshold. Generic small-content far pairs remain open.
