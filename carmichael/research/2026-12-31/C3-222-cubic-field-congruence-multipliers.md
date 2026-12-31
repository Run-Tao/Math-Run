# Cubic trace-cone count with congruence-improved multipliers

Independently AI-audited research note. This extends the small real cubic field sector on a specified arithmetic subsector. The new point is to enumerate a good modulus from each primitive cubic generator, rather than sum over all k before the cone count. It does not estimate arbitrary cubic fields or the generic near-residual count.

## 1. Setting and the good prime-power modulus

Use the notation and retained near shells of the reviewed small-real-cubic-field theorem: positive a,b,c,m,k in dyadic ranges A,B,C,M,K, A≤B≈C, M≈KA; h_i=ki−m>0, H=h_a+h_b+h_c≈KB, P_h=h_a h_b h_c, and e=kabc−m(ab+bc+ca)−(a+b+c). Let E_* bound |e|, with E_*≪B² T^{1/2}≪mB on the small adjacent T21 ray. Define R≈KB and η_0=(B+E_*)/(AB). Assume the monic cubic
    f(Z)=Z³+H Z²−4P_h
is irreducible, so its field L is totally real and has positive maximal discriminant D_L. Let α be a root in O_L, of embedding height O(R), and let α^+ denote its positive embedding. The reviewed root comparison gives |α^+−2m|≪η_0. Its trace-cone equation is q_L(α)=(Tr α)²−Tr(α²)=0. The explicit cubic order proved in the previous field note shows
    2k | [O_L:Z[α]].

For a tuple define
    q = product_{p^v || k, p ∤ 6m D_L} p^{ceil(v/2)}.
In particular q≤k. We restrict to a given lower cutoff q≥Q_0≥1; all statements below are conditional on membership in this arithmetic subsector, not on an unproved assertion about its prevalence. This includes the special squarefree case q=k when gcd(k,6mD_L)=1.

At every p in this product, k≡0 mod p^v and each h_i≡−m mod p^v. Therefore
    f(Z)≡(Z−2m)²(Z+m) (mod p^v).
As p is unramified in L, O_L⊗Z_p is a product of unramified discrete valuation rings with uniformizer p. Mod p this is a finite etale F_p-algebra, and α has characteristic polynomial f. Since the two roots 2m and −m are distinct mod p, α on each field component equals one of these scalars. The multiplicity of −m in the characteristic polynomial is one, so exactly one degree-one component carries −m; all other components have total degree two and carry 2m. Evaluating f(α)=0 in the p-adic product shows that on the simple component α+m≡0 mod p^v (the other factor is a unit), and on the total-degree-two components α−2m≡0 mod p^ceil(v/2) (α+m unit, valuation of the square at least v). These conclusions require no splitting assumption at the latter components.

Write α=dβ, where d≥1 is the coordinate content in O_L and β is primitive. As α mod p is a nonzero scalar on the simple component, p∤d for each p|q. Thus gcd(q,d)=1. For each p^j||q (j=ceil(v/2)) the number μ_p=m d^{-1} mod p^j is determined by −β on the chosen simple component (residue ring Z/p^jZ). The other two total degrees obey β≡2μ_p mod p^j. CRT combines these into μ mod q with
    m ≡ d μ (mod q).
For fixed β,q there are at most 3^{ω(q)} possible choices of simple components and hence residues μ, even when allowing labels that will later be discarded. Indeed each p has at most three degree-one components. No dependence on d or m remains in those labels.

Crucially, the possibilities for q at fixed β are divisor-many. Since disc(α)=d^6 disc(β) for the translated standard monic discriminants (scaling each difference of roots), the order-index divisibility above and gcd(q,d)=1 imply
    D_L q² | disc(β).
Here p∤D_L on q, and disc(β) is already a multiple of D_L. Every relevant β has degree three: a nonzero rational algebraic integer cannot lie on q_L=0 because q_L(n)=6n². In a dyadic embedding height Z, |disc(β)|≪Z^6, so
    Z ≫ D_L^{1/6} q^{1/3}.
All labels have polynomial height. It is essential to enumerate q only after fixing β, not to pay a full sum over k or q up front.

## 2. Improved continued-fraction multiplier count

Fix β of height Z, q and one allowed residue μ mod q. A multiplier d has d≤L_0 with L_0≈R/Z, since α=dβ is of height O(R). Enlarge the fixed constant so L_0≥1 whenever occupied, and integer floor changes only constants. With
    θ=(β^+−2μ)/(2q),
the actual congruence m≡dμ modq and |dβ^+−2m|≪η_0 imply
    ||d θ|| ≪ η_0/q.
The irrational number θ admits the ordinary convergent estimates. Choose the last convergent numerator r and denominator s≤L_0 whose next denominator is >L_0 (at the initial denominator 1 take the last such choice). Then |sθ−r|<1/L_0.

Set ξ=sβ−2sμ−2qr∈O_L, which is nonzero since β generates a cubic field. On each p-adic component of total degree two selected in §1, ξ is divisible by p^j. Therefore its integer norm is divisible by p^{2j}; over all p|q,
    q² | Norm(ξ),   |Norm(ξ)|≥q².
This is the additional arithmetic input, beyond the unconditioned norm lower bound 1. Its value at the positive embedding satisfies |ξ^+|=2q|sθ−r|≪q/L_0. Each of the other embeddings has magnitude O(sZ+q/L_0)≪sZ, since q≤k≪R and L_0≈R/Z. Consequently
    |sθ−r| ≫ q/(sZ)²,
and comparison with the convergent upper bound gives
    s ≫ sqrt(q L_0)/Z.

On any block of s consecutive integer multipliers, the points dθ mod 1 differ from a translated regular grid (step 1/s) by O(1/s), since |θ−r/s|<1/(s s_next); r,s are coprime. Thus at most O(1+η_0 s/q) elements of that block obey the near-integer condition. Split all d≤L_0 into these blocks and one remainder, and also use the trivial count L_0. This proves, uniformly in β,q,μ,
    #d ≪ min(L_0, η_0 L_0/q + Z sqrt(L_0/q) + 1)
       ≪ min(R/Z, η_0 R/(qZ) + sqrt(RZ/q) + 1).     (1)
For a large interval tolerance use the trivial count, so no assumption η_0/q<1 is needed. The additive 1 is harmless because R≳q,Z≳1.

In particular the non-main term has uniform maximum
    min(R/Z, sqrt(RZ/q)) ≤ R^(2/3) q^(-1/3),
by balancing at Z=(Rq)^(1/3).

## 3. Cone count and reconstruction (without losing K)

Use the independently reviewed ramification-weighted primitive trace-cone bound of the earlier field note:
    #{primitive β∈O_L: q_L(β)=0, height≲Z}
      ≪ X^ε(1+Z f_tr^(1/2)/sqrt(D_L)),
where f_tr is the squarefree product of primes p≠3 totally ramified in L. This is the original maximal-order cone bound; no extra factor is claimed here from a single local index-q² sublattice.

For each such β enumerate the divisor-many q|disc(β) and the divisor-many simple component labels above. Retain q≥Q_0. Applying (1), its contribution from the constant 1 in the primitive cone bound is at most
    X^ε[η_0 R/(Q_0^(4/3) D_L^(1/6)) + R^(2/3) Q_0^(-1/3)],
using Z≫D_L^(1/6)q^(1/3). For the other term Z f_tr^(1/2)/sqrt(D_L) in that cone bound simply use d≪R/Z, so its product is at most R f_tr^(1/2)/sqrt(D_L). This is a legitimate multiplication of uniform per-β upper bounds at each Z; neither term requires enumerating all possible k first. Dyadic Z sums only cost X^ε. The total number of allowed α in the fixed field is therefore
    ≪ X^ε [η_0 R/(Q_0^(4/3) D_L^(1/6))
           + R f_tr^(1/2)/sqrt(D_L)
           + R^(2/3) Q_0^(-1/3)].                 (2)

For each α, reconstruct H,P_h by trace and norm, then divisor-many positive triples h_a,h_b,h_c. A repeated diagonal would make f reducible, so some h difference is nonzero; its divisors include all possible k. For each k, the residue class of m mod k is fixed by a diagonal, and the monotone residual formula from the earlier field theorem gives O(1) choices in the retained shell (successive m differing by k change e by ≫mB≫E_*). Recover all a,b,c. Thus the original rational twist weight 1/k≈1/K costs a factor 1/K, not an additional sum of K choices. Overcounting q choices across tuples is subpower because they were divisors of the nonzero fixed discr(β).

Summing fields D_L≤D_* by Davenport–Heilbronn O(Y) and the reviewed weighted total-ramification average Σ_{D_L≤Y} f_tr^(1/2)≪Y gives
    M(E_*) ≪ X^ε B [
       (1+E_*/B)/(A Q_0^(4/3)) D_*^(5/6)
       + D_*^(1/2)
       + (R Q_0)^(-1/3) D_* ].                    (3)
All primary references and uniform constants here are those already checked in the prior ramification-weighted field theorem.

## 4. Stationary shell scales and scope

On the same reviewed corrected signed mixed transform, E_*≪W B²/(b_0 J_0), prefactor J_0 K/J, endpoint b_0² and rapid W decay. The same sums as in the prior cubic-field estimate turn (3) into
    ≪ X^ε KB [
       (1+B/J)/(A Q_0^(4/3)) D_*^(5/6)
       + D_*^(1/2)
       + (R Q_0)^(-1/3) D_* ].                    (4)
Take the adjacent ray A=T^(3−δ), B≈C=T³, K=T^(1+4δ/3), J=T^(3+δ/2), R=KB. If q≈K, e.g. squarefree k coprime to 6mD_L, choose Q_0≈K. The final linear term has exponent (7/3+4δ/9)+log_T D_*, so (4) is strictly below T^7 for
    D_*≤T^(14/3−4δ/9−η)
with fixed η>0 and sufficiently small δ then ε. At η=0 the middle exponent is 19/3+10δ/9<7, and the first exponent is (4+4δ/3)−(3−δ)−(4/3)(1+4δ/3)+(5/6)(14/3−4δ/9)=32/9+5δ/27<7. Thus the linear term is the controlling one. More generally Q_0=T^κ gives linear cutoff D_*≤T^(13/3−8δ/9+κ/3−η), provided other terms remain below T^7 (automatic for small δ and 0≤κ≤1+4δ/3). This includes powered k with large unramified good part. The earlier bound is recovered when Q_0=1.

No conclusion is asserted about how many generic tuples have a large good modulus q. The proof is a restricted extension of the cubic field-discriminant sector. It uses the actual residue classes and algebraic norms in the field, not a randomness premise or an arbitrary local sieve. Generic large fields remain open.

Independent audit: FULL PASS of good unramified prime-power component congruences, q divisor enumeration, improved norm/continued-fraction spacing, field-weighted cone sum and endpoint cutoff. External human peer review pending. Good-modulus membership is not asserted for generic tuples.
