# C3-259 — Integer-digit resonance masks for three-factor Carmichael counts
1 January 2027. Research proof, independently audited by the arithmetic lane. No claim of external priority, external review, formal verification, or a new global exponent.

Setting. Write a~A, b~B, c~C, B~C, A≪B, q=bc, s=b+c, m~M, k~K, AK~M. Every actual positive tuple satisfies
    h=ak−m>0,   h(q+as)=N(a,s,k)=(1+a²k)s+a.
All heights, including thresholds and values of masks, are polynomial in X. A mask is fixed before the coordinate it omits; the arbitrary arithmetic masks below must have nonzero values on the region being counted. A finite fixed list may be combined by multiplication. All constants may depend on the fixed polynomial height exponents. The counts below carry an X^ε loss for every ε>0.

Divisor completion. For each prescribed a,s,k, the positive divisor q+as of N fixes q and hence at most two ordered positive pairs (b,c). There are X^ε possible divisors. This gives an incidence bound, not merely an unconstrained polynomial zero count.

Theorem A (all three two-coordinate charts). For any predetermined nonzero polynomial-height arithmetic mask on any one of the three coordinate pairs (a,k), (a,s), (s,k), the number of actual incidences on which its gcd with h is at least G≥1 is
    ≪ε X^ε (AK+AB+BK+ABK/G).
Bounds for the separate charts appear in the proof.

1. For a mask U(a,k), fix a,k. Enumerate d|U, d≥G. If d|h, (1+a²k)s≡−a (mod d). Its coefficient is a unit whenever solvable because gcd(a,1+a²k)=1. There are O(1+B/G) possible s, and divisor completion gives the bound AK(1+B/G).

2. For a mask V(a,s), fix a,s and d|V, d≥G. Solvability of a²s k≡−(a+s) mod d forces gcd(a²s,d) to divide gcd(a²s,a+s)=gcd(a³,a+s). Thus there are O(1+K gcd(a³,a+s)/G) possible k. For each a,
    sum_{s~B} gcd(a³,a+s) ≤ sum_{t|a³, t≪B} t·O(1+B/t) ≪ B τ(a³).
The upper cut t≪B uses positivity and a≤O(B). Summation and completion give AB(1+K/G).

3. For a mask W(s,k), put D=1−4s²k≠0. The identity
    4sN=(a+2s)²−a²D
shows that gcd(h,D) divides (a+2s)². Part 2 therefore bounds the incidences where gcd(h,D)>G by AB(1+K/G). For every remaining d|gcd(h,W), d≥G, solve sk a²+a+s≡0 mod d. Its roots occupy at most 2^ω(d) progressions modulo d/ℓ for a suitable ℓ with ℓ²|gcd(d,D). Proof: At p|2sk the derivative is a unit and there are at most two simple lifts mod p^e. For odd p∤sk complete the square. When p^e|D take ℓ_p=p^floor(e/2); an x satisfying x²≡D mod p^e is 0 modulo p^ceil(e/2). If v_p(D)<e, there are no roots unless v_p(D)=2r; in that case x occupies at most two classes modulo p^(e−r) and ℓ_p=p^r. Multiply by CRT. In particular ℓ≤√G on the retained incidences. When counting the residue classes for a given d, first skip d with gcd(d,D)>G. For all retained d there are ≪X^ε(1+Aℓ/G) values of a, with divisor-many choices of d per s,k. The maximum ℓ per s,k sums to at most
    sum_{ℓ≤√G} ℓ·#{s~B,k~K : ℓ²|1−4s²k} ≪ B(G+K log(2G)).
Indeed gcd(ℓ,2s)=1 is necessary and k then lies in one residue class modulo ℓ². This gives BK+AB+ABK/G with the first deletion included.

Theorem B (arbitrary transverse polynomial resonance on all three coordinates). Let F(a,s,k) be a bounded-degree polynomial with integer coefficients of polynomial height. Assume that N does not divide F in Q[a,s,k]. The number of actual incidences with gcd(h,F)≥G is
    ≪_{ε,deg F} X^ε (B(A+K)+AK+ABK/G).
In particular this is not a statement for arbitrary three-coordinate arithmetic predicates.

Proof. Put j=deg_s F, H₀=1+a²k, and P(a,k)=H₀^j F(a,−a/H₀,k). This is a polynomial in a,k of bounded degree and polynomial height, and is not identically zero: H₀s+a is primitive as a polynomial in s over Q[a,k], so evaluation at −a/H₀ vanishes identically exactly when N divides F. If d|h and d|F, then H₀s≡−a mod d; after clearing denominators term by term this implies d|P. For P≠0 apply part 1 with mask P. For P=0, at all but O_deg(1) vertical a, there are at most O_deg(1) roots k; even the exceptional vertical a have only O(K) choices. Thus there are O_deg(A+K) such pairs; each gives O(BX^ε) incidences by divisor completion. The exclusion of F divisible by N is necessary: F=N yields gcd(h,F)=h at every point. If F also uses m,h, first substitute m=ak,h=0 for its residue modulo h and test the resulting polynomial for transversality. No claim here concerns an arbitrary additional q or independent b,c variable.

Endpoint. Put H_*=(ABC)^(1/3), and G_*=max(1,B/H_*). The ABK/G_* term is ≪M H_*. The other terms are harmless whenever AK+AB+BK≪M H_*, in particular in the adjacent and T35 hard boxes. At A=T^(3−δ), B,C=T³, M=T^(4+δ/3), one has H_*=T^(3−δ/3), G_*=T^(δ/3), and M H_*=T^7; AB=T^(6−δ) and BK=T^(4+4δ/3) are smaller throughout the live interval δ≤0.1. At A=T⁴, B,C=T⁵, M=T⁷, one has G_*=T^(1/3), M H_*=T^(35/3), and AB=T^9, BK=T^8. If G_*=1 the deletion simply recovers the ordinary balanced endpoint. The theorem deletes named resonance sectors; it neither counts generic incidences nor reaches the global conjecture.

Provenance. The arithmetic lane independently checked both the three-chart theorem and the transverse-polynomial resultant, including its exceptional locus. The elementary first-chart argument with mask k gives the reduced Farey-row gcd cutoff: gcd(h,k)=gcd(m,k). Combined with the Farey ratio and reciprocal spacing this also yields a separate deletion of near-slope repeated triples; see the geometry lane's independent note.
**Independent review:** both the arbitrary two-coordinate arithmetic masks and transverse polynomial resultant theorem passed arithmetic and coordinating checks. This is a uniform sectional deletion, not a new global bound.

## Addendum: entire numerator and actual factor pairs. In Theorems A and B one may directly replace gcd(h,F) by gcd(N,F): every proof used only d|N, including gcd(N,D)|(a+2s)² in the third chart. Keep the original specialization m≡ak,h≡0 only on the h-divisor, not on the complementary factor.

Write L=q+as. For a bounded-degree polynomial H(a,s,k,q) evaluated on actual incidences, gcd(L,H) has the same deletion estimate if the polynomial H(a,s,k,−as) is not divisible by N, since q≡−as modulo L. This covers all symmetric polynomial masks in b,c via elementary symmetric polynomials. In particular, (b−c)²=s²−4q≡s(s+4a) mod L; the latter polynomial is nonzero and not divisible by N. This deletes gcd(L,(b−c)²)≥G_* at the target scale. The discriminant identity uses the true factor-pair relation.

For a bounded-degree integer polynomial E(a,b,c,k) not necessarily symmetric, set R(a,s,k)=Res_z(z²−sz−as,E(a,z,s−z,k)). Assume N does not divide R. Any divisor d of gcd(L,E) divides R: b is a common root modulo d of the specialized pair of polynomials, and the integral Sylvester identity holds without requiring d prime. Equivalently first take the norm E(a,b,c,k)E(a,c,b,k), express it in s,q,k,a, then set q=−as; modulo L the two expressions agree. Apply Theorem B to the resulting transverse polynomial. For nonzero R, failure of transversality is a genuine exception; neither an arbitrary arithmetic predicate of all coordinates nor a mask divisible by N after eliminating the branch has been estimated. This is a general algebraic pruning theorem, not a proof that the surviving ordinary triple moment is small.

**Addendum review:** numerator strengthening, specialization and integral branch resultant passed independent arithmetic and coordinating review. No global exponent change.
