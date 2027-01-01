# Recombining the separable quadratic digit with the mod-s congruence

1 January 2027. Restricted Fourier reduction and low-v absolute estimate only. The modulo-a² separation and its relaxed Fourier estimate are recoverable from the stronger earlier C3-47 and C3-51 modulo-a³ identity and lower axes; we give a self-contained all-parity reconstruction to combine them with the omitted s=b+c congruence. The new use is the explicit low-s-frequency sector. No high-frequency estimate, global exponent or literature novelty claim.

## 1. All-a additive separation modulo a²
Use pairwise coprime positive normalized labels a,b,c, b,c~B, a~A≤O(B), q=bc~Q≈B², s=b+c, m~M, k~K=M/A, h=ak−m>0. Write ρ=A/B and h~H_h=AM/B=Mρ, from qh=(am+1)s+a. All heights are polynomial in X and one may enclose h in a single positive interval I_H of length O(H_h).

The exact relation h(q+a s)=(1+a²k)s+a gives h(q+a s)≡s+a mod a². With x=inv_{a²}(b), y=inv_{a²}(c), expand the unit inverse:
    h≡(x+y+a xy)(1−a(x+y))
      ≡x+y−a(x²+xy+y²) mod a².
Choose an integer γ with 2γ≡a mod a²: for odd a take γ=a·2^(-1) mod a², for even a take γ=a/2 as an integer. Define
    T(z)=z+γ z²,  X(x)=x−γ x²       mod a².
Since h−(x+y) is a multiple of a and 2γ≡a, γ[h²−(x+y)²] is divisible by a². Consequently
    T(h)≡X(x)+X(y) mod a².                               (1)
For odd a both T and X are bijections, with inverse polynomial obtained by changing the sign of γ (γ is a multiple of a, so γ²≡0 mod a²). For even a, b,c and x,y are odd, while h is even. T on the even residues is a bijection by writing T(2r)=2(r+a r²) and inverting r+a r² modulo a²/2 using r−a r². X restricted to odd unit residues is injective: modulo a it is the fixed translation x→x−a/2, and for lifts X(x+a t)−X(x)≡a t mod a². No assumption that a is squarefree or prime is needed. Thus on the admissible parity (1) is exactly equivalent to the relaxed mod-a² h congruence. For the count below we can omit gcd(b,c)=1 in the relaxation, but retain b,c unit modulo a and, when a even, h even.

## 2. Relaxed count retaining the short integer h interval

For fixed a let N_a^rel count b,c in their original intervals and h∈I_H (even h only if a even) satisfying (1), with multiplicities of the actual labels. Put
    U_B(t)=Σ_{b∼B,(a,b)=1} e_{a²}(t X(inv b)),
    U_C(t)=Σ_{c∼C,(a,c)=1} e_{a²}(t X(inv c)),
    V(t)=Σ_{h∈I_H, admissible parity} e_{a²}(−t T(h)).
Then N_a^rel=a^(-2)Σ_{t mod a²} U_B(t) U_C(t) V(t) by finite orthogonality. The zero mode is O(BC H_h/a²). All bounds below tolerate C~B.

Write t=u+a v with 0≤u,v<a, L=1+B/a and J_h=1+H_h/a. In the first-axis range u≠0 let g=gcd(u,a), and let |u|_a denote its nonzero signed-residue distance to 0. For b=b0+a j with a unit b0 mod a, inverse expansion gives
    X(inv(b0+a j))≡X(inv b0)−a j (inv_a b0)² mod a².
Modulo a the map b0→X(inv b0) is injective on units, by Section 1. Parseval over v therefore gives
    Σ_{v mod a}|U_B(u+a v)|²
      =a Σ_{b0 mod a}* |Σ_{j in its interval} e_a(−u j (inv_a b0)²)|²
      ≪ε X^ε (a² L+a g L²).
Indeed every unit square has only 2^{ω(a)+O(1)} square-root preimages, and the j length is O(L). Enlarging the resulting positive bound to all residues, the geometric square sum is O(aL+g L²): writing a'=a/g, the phase takes residues t'/a', each with multiplicity g, and Σ_{t' mod a'}min(L²,||t'/a'||^(−2))≪a'L+L², including the zero residue. Analogous bounds hold for U_C.

For V, decompose h=h0+a j with canonical h0. The identity T(h0+a j)≡T(h0)+a j mod a² follows from 2γ≡a; the j-ranges depend on h0 via only O(1) consecutive pieces and have length O(J_h). Their geometric sums have magnitude bounded by
    w(u)=min(J_h,a/|u|_a).
For odd a, h0 runs residues modulo a, with quadratic phase e_a(u(γ/a)h0²+v h0) and additional fractional twist e_{a²}(u h0). For even a, h0=2r with r modulo a/2, T(2r)=2r+2a r², so the quadratic phase is e_{a/2}(u r²+v r), with additional fractional twist e_{a²}(2u r). Standard complete quadratic Gauss bounds give O(sqrt(a g)) in either case (absolute constants at 2 are harmless); discrete Fourier completion of the extra linear fractional twist and consecutive pieces costs O(log(2a)). Thus
    |V(u+a v)|≪ε X^ε sqrt(a g) w(u)
uniformly in v and all u≠0. Cauchy-Schwarz over v now bounds the first axes in normalized a^(-2) sum by
    ≪ X^ε Σ_{u≠0} sqrt(a g) w(u) [L+g L²/a].
The divisor expansions and positive harmonic sums give
    Σ_{u≠0} sqrt(g) w(u) ≪ X^ε a,
    Σ_{u≠0} g^(3/2) w(u) ≪ X^ε a^(3/2).
For example expand g^α≤Σ_{d|a,d|u} d^α and write u=d j; w≤a/|u|_a and the harmonic sum gives a Σ_{d|a} d^(α−1) log(2a). This proves an error O(X^ε[B sqrt(a)+B²/a+1]) for the first axes.

For u=0, t=a v, T(h)≡h mod a on the admissible parity (odd a all h, even a even h). The h exponential is a geometric sum bounded by O(a/vdist) for nonzero frequency, with vdist the signed-residue distance modulo a for odd a and modulo a/2 for even a. At even a also v=a/2 is a zero-like term and costs O(BC H_h/a²). X(inv b) mod a equals inv b for odd a and inv b−a/2 on the odd units for even a. Therefore U_B(a v) and U_C(a v) are, up to constant phases, complete/incomplete reciprocal sums modulo a. Splitting into full a-blocks and at most two incomplete blocks, Ramanujan and the classical Weil bound for complete Kloosterman sums after ordinary interval completion give
    |U_B(a v)|≪X^ε (L gcd(v,a)+sqrt(a gcd(v,a)))
and similarly for C~B. This includes composite modulus and nonunit frequencies. For odd a, the sums of gcd(v,a)/vdist and gcd(v,a)²/vdist over the nonzero v are at most X^ε and a X^ε, respectively, by the same divisor expansion. For even a map v to its nonzero residue modulo a/2; at most two preimages and gcd(v,a)≤2 gcd(v,a/2), so the same estimates hold with harmless constants. Normalized second-axis error is O(X^ε[L²+1]), absorbed above. This completes the all-parity relaxed estimate
    N_a^rel ≪ε X^ε [B² H_h/a²+B sqrt(a)+B²/a+1].
With A≤B, H_h≈AM/B, summing a~A gives
    N_rel ≪ε X^ε (M B+A^(3/2) B+B²).                   (2)
This is a relaxed count without the remaining mod-s condition and without a high-k bound. Its main term MB already lacks the required adjacent factor ρ^(1/3), and the generic discrepancy term also exceeds the target near balance. No endpoint follows from (2). C3-47, C3-51 lower-axis formulas, after removing the irrelevant K/a normalization inherited from mod a³, give these same sizes.

## 3. Reintroduce the actual factor shape and low s frequencies

An actual tuple necessarily also satisfies
    h q≡a mod s
by qh=(am+1)s+a. For pairwise coprime b,c the inverse of q modulo s exists; q≡−b² mod s. Thus it is legitimate to upper bound the actual count by the intersection of (1) and h≡a inv_s(q) mod s over the actual pairwise-coprime factor labels. This intersection may be a relaxation when gcd(a,s)>1, since the two congruences only capture their lcm; we do not claim equivalence with all k integrality. Each actual normalized tuple gives one admissible a,b,c,h, so it is an upper bound regardless.

Use the exact finite Fourier expansion of the second indicator:
    1_{h q≡a mod s}=s^(-1)Σ_{v mod s} e_s(v h−v a inv_s(q)).
The v=0 term is a positive uniform-s-center contribution, bounded by (2) divided by B:
    ≪ X^ε (M+A^(3/2)+B).
For signed nonzero residues |v|≤V (with V≲B), sum absolute values using the positive relaxed mod-a² indicator and coefficient 1/s≪1/B. The complete contribution of this low-s sector, including zero, is therefore
    ≪ε X^ε (1+V)(M+A^(3/2)+B).                          (3)
In adjacent boxes A=T^(3−δ), B=T³, M=T^(4+δ/3), X=T²¹, take V=T^(5/2) up to fixed constants, 0≤δ≤.1. The three main exponents in (3) are 6.5+δ/3, 7−1.5δ, and 5.5, all at most 7. Thus this entire low-s-frequency sector is endpoint-compatible. The remaining terms |v|≫T^(5/2) occur in the same expansion with the exact phase and actual pair sample, and have not been controlled. In particular multiplying the two relaxed densities or applying absolute completion to the high frequencies is not justified.

## Provenance and review

C3-47 and C3-51 already contain the stronger mod-a³ separation and its lower-axis estimates, including the even exceptional zero-like mode. The present derivation is an equivalent mod-a² reconstruction, not a claim to supersede those notes. Its explicit recombination with the actual s congruence and the resulting low-|v| bound (3) are the restricted use here. Independent arithmetic review PASS the all-parity identity, parity and injectivity, Parseval alias and quadratic Gauss estimates, divisor/gcd weight sums, incomplete Weil axis, aggregate exponents, and low signed s-frequency count. Coordinating verification likewise checked the identity and resulting restricted scope. No independent human review or formal Lean claim.
