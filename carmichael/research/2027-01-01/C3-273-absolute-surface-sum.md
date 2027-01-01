# Summing all absolute k-levels through an anisotropic surface cover

2027-01-01. This is a restricted actual row-count improvement summing all absolute k_3, not a global count of all ordinary recurrent triples. It combines the exact absolute-level polynomial with an anisotropic determinant cover and an elementary rational-graph exclusion. The external theorems are standard unconditional counting results.

## Setting

Use “Absolute full-k curve restriction on ordinary triple incidences”, with all a_i in one dyadic [A,2A). Fix the denominator labels a_1<a_2<a_3, nonzero integer r, integer W, and integer E_1=k_1−k_3. The other E_2, if present, is fixed because W=ν_1 E_1+ν_2 E_2 and ν_2 is nonzero. Write C=z a_1a_2a_3, T_0=hP=h²xy(x+y), A_0=C r, B_0=CW+T_0. All these coefficients have polynomial height in X, A_0≠0, B_0≠0 because 0<T_0<C and W is integer. Every actual positive row q=bc, s=b+c satisfies
    q | A_0 s−B_0.                                    (i)
Also the exact full-k polynomial
    F(q,s,k) = z(q+a_1s)(q+a_3s)[r(q+a_2s)−a_2W]
      +a_1 hxy q(q+a_3s)E_1 + T_0(q−s²) − T_0 q² k
vanishes at the absolute k=k_3.

Count actual b,c≈B and k≈K, where K=B^κ up to fixed box constants, 1/3≤κ≤2/3. Denote σ=√(κ/6).

## Surface theorem and size of cover

The substituted polynomial Ψ(b,c,k)=F(bc,b+c,k) is absolutely irreducible: it is linear in k, with coefficient −T_0 b²c², and its constant term Ψ_0 is not divisible by b or c because
    Ψ_0(0,c)=c²(A_0 c−B_0),    Ψ_0(b,0)=b²(A_0 b−B_0).
Hence Ψ is primitive as a polynomial in k over C[b,c], and irreducible over C(b,c). It has total degree 6 and a unique monomial of that degree, z r b³ c³. The maximum monomial size for the anisotropic box (B,B,K) is B^6 (up to fixed constants), since the k-term b²c²k has weight B^(4+κ) and all other monomials have total degree at most five.

Apply Browning's anisotropic surface covering theorem as stated by Sam Chow and Rainer Dietmann, “Towards van der Waerden’s conjecture”, Theorem 2.5, author PDF https://pure.royalholloway.ac.uk/ws/files/46856877/TowardsVanDerWaerden.pdf , pp. 6–7. For absolutely irreducible surface F with maximum monomial size T, the theorem covers all but O_{d,ε}(T^ε V²) integer points by O_{d,ε}(T^ε V) auxiliary polynomials of bounded degree, coprime to F, where V=exp(sqrt(log B_1 log B_2 log B_3/log T)). Here this is O_ε(X^ε B^{2σ}) exceptional points and O_ε(X^ε B^σ) auxiliary curves.

One may additionally take each auxiliary polynomial with coefficient height polynomial in X, even if not specified by the theorem: for its assigned finite set of integer points, use the rational kernel of the bounded-degree evaluation matrix. Matrix entries have polynomial height, and bounded-dimensional Gaussian elimination or minors give a basis of kernel polynomials of polynomial height. Since the original auxiliary polynomial is not a multiple of Ψ, some basis element is not a multiple; choose it. It vanishes on the assigned subset. This argument does not increase the cover count or degree.

## Bounding every auxiliary curve without a genus restriction

For each auxiliary polynomial g(b,c,k) coprime to Ψ, elimination gives a nonzero bounded-degree polynomial in b,k vanishing on their common points: take the resultant in c, or g itself if independent of c. There is no common factor over Q(b,k) since Ψ is irreducible and has positive c-degree, and g is coprime. Likewise eliminate b to obtain a polynomial in c,k. The polynomials have polynomial height by the determinant definition of resultant. Factor them over Q; coefficient heights of fixed-degree factors remain polynomial (e.g. Kronecker substitution reduces this to the standard univariate fixed-degree height lemma). It suffices to count for each pair of chosen irreducible factors G_1(b,k),G_2(c,k); boundedly many pairs arise.

If a factor involves only k, then any integer point fixes k to one of boundedly many integer roots. The all-overlap fixed absolute-level theorem in the preceding note gives O_ε(X^ε B^{1/6}) actual rows. If a factor involves only b (or c), it fixes a positive integer b, and (i) says c divides A_0 b−B_0. This last integer cannot vanish since that would require C(r b−W)=T_0 with 0<T_0<C. Hence there are divisor-many c. If both variables occur, distinguish their degrees in the large variable b or c.

* If deg_b G_1≥2, its maximum weighted monomial size in the (b,k) box is at least B². The lopsided Bombieri–Pila bound (Chow–Dietmann, Theorem 2.2, same PDF) is O_{d,ε}(S^ε exp(log B log K/log S)), where S is that maximum monomial size; thus this factor gives O_ε(X^ε K^{1/2}) pairs (b,k). For any fixed positive b,k, Ψ(b,c,k) is cubic in c with leading coefficient z r(b+a_1)(b+a_2)(b+a_3), which is nonzero. Each pair lifts at most three c. Same argument applies when deg_c G_2≥2.

* Otherwise each factor, when both variables occur, is linear in the large variable: it expresses b=P_1(k)/Q_1(k), c=P_2(k)/Q_2(k) with coprime integer polynomials of bounded degree and polynomial height. If either Q_j is nonconstant, integrality of its corresponding coordinate implies Q_j(k) divides the nonzero integer resultant Res(P_j,Q_j), as the polynomials are coprime. No denominator zero occurs. There are divisor-many possible integer k: for each signed divisor, boundedly many roots of the nonconstant denominator polynomial. The other factor coordinate is then determined up to bounded ambiguity, or use the cubic fiber bound. If both denominators are constant, both b and c are rational polynomial functions of integer k. Constant b or c was already handled. If both vary nontrivially, the rational function (A_0[b(k)+c(k)]−B_0)/(b(k)c(k)) has numerator of smaller degree than its denominator. Its numerator cannot be identically zero on a nonempty actual set, because s integer and C(rs−W)=T_0 is impossible. After cancellation and fixed-degree integer normalization, the denominator remains nonconstant. The first q condition (i) makes this rational function integral at all actual k, so the same nonzero resultant/divisor argument gives O_ε(X^ε) possibilities for k. All heights remain polynomial.

Thus every auxiliary polynomial contributes at most O_ε(X^ε B^{max(κ/2,1/6)}). Since σ≥κ/2 and σ≥1/6 for 1/3≤κ≤2/3, the exceptional points dominate:
    # actual rows for fixed (a_1,a_2,a_3,r,W,E_1), across every absolute k_3
       ≪_ε X^ε B^{2√(κ/6)}.                              (ii)

No smoothness of a projected curve or rational-genus assumption is needed, no assumption on label overlap, and no external random input. This strictly improves the sum K B^{1/6}=B^{κ+1/6} in the stated range: κ+1/6−2√(κ/6)=(√κ−1/√6)²>0. At balance κ=1/3, exponent 2/√18≈0.4714045 rather than 1/2; historical T35 κ=3/5 gives 2/√10≈0.6324555 rather than 23/30.

## Removing the E label and combining with the gap congruence

Because ν is primitive, the integer solutions to ν·E=W are either empty or a translate of the lattice generated by (ν_2,−ν_1). The number of E in the dyadic k-width box is O(1+K/||ν||). Since r=ν·D/q is a nonzero integer and |D|≪M, necessarily ||ν||≳Q/M, so K/||ν||≪M²/(A Q). This is bounded in the adjacent and historical hard boxes (T^(−1+5δ/3) on the former for δ≤1/10, O(1) in the latter). Hence (ii) is valid there for fixed r,W without paying E. Combined with the independent true gap bound when P'≥B, one gets
    #rows per fixed r,W ≪_ε X^ε min(1+√(B³/P'), B^{2√(κ/6)}).
For a fixed rational slope t=u/v, all scales r=λ v, the number of such scales is O(1+R/v) when |r|≤R. With a lower effective gap P_min, the ratio-uniform estimate independently bounds all these scales at once. Thus one may take
    min(1+B²/P_min^(2/3), (1+R/v)B^{2√(κ/6)})
up to X^ε. This is particularly an improvement of the all-k fixed-pointwise range when the effective gap modulus is small. In the generic high-gap regime P'≈A³, the ratio-uniform estimate is much stronger and no new count of the number of distinct r,W or distinct projected slopes has been proved. The global third-moment budget remains unproved.

## Additional constant-coefficient second digit (independent of k)

For fixed r,W,E_1 write the numerator F(q,s,0) as
    s²(A_0 s−B_0)+q G(s)+q² H(q,s),
where G,H have integer coefficients independent of the absolute k, and deg G≤2. Equation F(q,s,k)=0 first gives H_0=(A_0s−B_0)/q∈Z, then q divides s² H_0+G(s). Choose an integer D≥max(2,deg G), and put λ=B_0² A_0^(D−2)≠0, μ=A_0^D G(B_0/A_0)∈Z. Multiplying the latter congruence by A_0^D and substituting A_0 s≡B_0 mod q yields q | λ H_0+μ, or
    q² | λ(A_0s−B_0)+μ q.
This congruence has constant coefficients across all absolute k-levels and needs no assumption that A_0 or λ is invertible modulo q. It is a necessary constraint, not an independent probability factor or a count. In particular for any fixed projected irreducible plane polynomial U(b,c), the first q-digit gives b | A_0^d U(0,B_0/A_0) and c | A_0^d U(B_0/A_0,0) for d≥deg U. If either constant is nonzero, that curve has divisor-many actual positive rows (exclude a vertical or horizontal component by the fixed factor divisor count). Thus a nontrivial projected curve with many points must pass through both rational axis basepoints. The second digit can also impose tangent constraints there, but no general curve-cover improvement from those constraints is asserted.

## Independent audit
An independent mathematical reviewer checked the primary anisotropic covering and curve-count theorems, all-overlap fixed-level dependency, irreducibility, height normalization, elimination, rational-graph exclusion and scale. PASS in the stated range. The second-digit constraint is exact but not an aggregate estimate. No change to the global exponent is claimed.
