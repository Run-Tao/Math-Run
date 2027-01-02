# Sharp local Fourier L1 cost of the actual switched-h square-character weight
January 1, 2027. Local sharpness theorem independently mathematically cross-checked. It analyzes the specific weight in C3-142, §3, not the full actual sample or signed intermodulus correlation. No global exponent progress or literature novelty claim.

## 1. Exact local factor, including the reciprocity phase
Use T(a)=1+k a², h=ak−m, E=bc+a(b+c), s=b+c. The exact chart is hE=T s+a and the square polynomial
    D'(h,E)=(hE−a)²+4aT(hE−a)−4T² E=T²(c−b)².
The C3-142 switched-h mean starts by Poisson in E≡a h⁻¹ mod T, then reciprocates the resulting phase. At an odd sieve prime p coprime to h,k,n, with a,T units, its local periodic a-weight (after CRT-rescaling the frequency n by a unit if p is a factor of a squarefree sieve modulus) is
    F_p(a) = e_p(−n a/(T h)) · Σ_{E mod p} χ_p(D'(h,E)) e_p(n E/T).
Here all fractions are finite-field operations and e_p(z)=exp(2πi z/p). Substitute the bijection E=(Ts+a)/h; χ_p(T²)=1, and the constant term in the additive E phase cancels the leading reciprocity phase exactly. Thus
    F_p(a) = Σ_{s mod p} χ_p(s²+4C(a)s−4a/h) e_p(A s),
    C(a)=a−(1+k a²)/h, A=n/h≠0.
On the excluded masks a=0 or T(a)=0 define F_p=0, as in the sieve. When this formula is extended to all a before masking, it remains a well-defined polynomial character sum.

Set M(a)=C(a)²+a/h. Completing the square and sending z=s+2C gives
    F_p(a)=e_p(−2A C(a)) K_p(A,A M(a)),                          (1)
where K_p(U,V)=Σ_{x∈F_p^*}e_p(Ux+V/x). Proof: 1+χ_p(z²−4M) counts ordered (x,y) with x+y=z, xy=M. Sum against e_p(A z), noting Σ_z e_p(Az)=0. For M≠0 the pairs are (x,M/x) with x≠0. For M=0 the union of the axes has additive sum 0+0−1=−1, also K_p(A,0). Thus signs and the exceptional M=0 value are exact. Rescaling x by A identifies K_p(A,A M) with the ordinary rank-two Kloosterman sum of argument A²M.

## 2. Uniform moment and individual Fourier coefficient bounds
Put p≥5 and p∤hkn. The argument polynomial P(a)=A²M(a) has degree exactly four with nonzero leading coefficient A²k²/h². It is separable as a map (its nonconstant derivative cannot vanish identically since deg=4<p). Let V be G_m over F_p with the finitely many critical values of P removed and U=P^{-1}(V). The restriction U→V is a connected finite étale cover of degree four. Over the algebraic closure the geometric fundamental group of U maps to an index-four subgroup of that of V. The monodromy of the Kloosterman sheaf restricted to V is the same as on G_m (fundamental group surjection for a nonempty open subcurve). The geometric monodromy group of the rank-two Kloosterman sheaf is SL_2=Sp_2 by Katz, *Gauss Sums, Kloosterman Sums, and Monodromy Groups*, Ch. 11, Main Theorem 11.1, printed p.178, primary author PDF:
    https://web.math.princeton.edu/~nmk/Katz-GKM.pdf
Since this algebraic group is connected, the Zariski closure of the image of any finite-index subgroup is still all SL_2. Therefore the pullback is geometrically irreducible. Further deleting the finitely many local masks or singularities does not change irreducibility. Twisting by the rank-one additive sheaf corresponding to e_p(−2A C(a)) preserves irreducibility.

Normalize the pullback Kloosterman sheaf by p^{-1/2} so it is pointwise pure of weight zero, up to the irrelevant conventional overall minus sign of rank-two Kloosterman trace. The additive twist is also pure weight zero. The conductor is uniformly bounded: the rank-two Kloosterman sheaf is tame at zero and has Swan conductor one at infinity; a degree-four map has at most four zero preimages and a single infinity pole of degree four, and for p≥5 its ramification is tame, scaling the infinity breaks by at most four. The open curve restriction removes only a bounded number of additional points (critical values/preimages and the masks). The additive twist has polynomial degree ≤2, so bounded conductor; the further twist e_p(−j a) for any Fourier frequency j also has bounded conductor. The same holds for the End sheaf. Pure weight-zero trace estimates follow from the Grothendieck trace formula, Grothendieck–Ogg–Shafarevich conductor bound, and Deligne, *La conjecture de Weil II*:
    https://www.numdam.org/item/PMIHES_1980__52__137_0/

On that open curve the rank-two normalized trace is ±F_p(a)/√p before zeroing masks. The End sheaf has exactly one geometric invariant, the identity, with arithmetic Frobenius acting trivially there. Its trace on a point is |F_p(a)|²/p by purity. Since the curve is a nonproper connected open subcurve of A¹, compactly supported H⁰ vanishes and H² of End has one copy of the Tate twist with trace p. The uniformly bounded H¹ contributes O(√p). Thus, restoring or masking finitely many points (each contributes O(1) to the normalized second moment by Weil, including the exact M=0 value), we obtain
    Σ_{a mod p}|F_p(a)|² = p² + O(p^{3/2}).                       (2)
Similarly, the irreducible rank-two normalized sheaf twisted by e_p(−j a) has no trivial geometric quotient, so its H² contribution vanishes. Deligne and the uniform conductor give O(√p) for its normalized complete sum, uniformly over j. Hence for the normalized discrete Fourier coefficients
    fhat_p(j) = p⁻¹ Σ_{a mod p} F_p(a) e_p(−j a)
we have ||fhat_p||∞ ≪1, even after the bounded finite masks. These arguments concern the specific local weight in (1); arbitrary additional local filtering beyond these masks would need separate estimates.

## 3. Sharp Fourier cost and scope
Parseval gives Σ_j|fhat_p(j)|² = p⁻¹ Σ_a|F_p(a)|² = p+O(√p). By ||fhat||∞≪1, for all sufficiently large p in the stated unit regime,
    Σ_j |fhat_p(j)| ≳ p,
while Cauchy–Schwarz yields the matching upper bound O(p). Thus the L1 norm is asymptotic in order to p, not merely bounded above by p. A fixed small set of primes may be excluded. For squarefree sieve modulus ℓ=pp′ with both primes in this unit regime, CRT expresses F_ℓ as a product of locally scaled functions of this form. The normalized Fourier coefficients also factor with unit index permutations. Therefore the L1 norm is ≍ℓ.

This sharpens the *diagnostic* in C3-142 §3: the ℓ factor in ordinary Fourier expansion followed by triangle inequalities is genuinely present for the actual local square weight, so it cannot generally be improved by discovering a sparse spectrum or by a better local absolute L1 estimate. There is no assertion that Fourier coefficients align with the h-trace, or that the signed correlation over different moduli, frequencies, and the original structured weights cannot cancel. The live problem still calls for a signed mixed h/ℓ trace estimate. No bound on the full square-sieved count changes.


Independent mathematical cross-check passed the exact character identity, rank-two monodromy pullback and conductor, End trace normalization, mask and CRT factorization. Internal AI review, not a global proof or human peer review.


## 4. Complete additive-shift autocorrelations of the Fourier mask
There is also an exact positive input for possible mixed-modulus averaging. For r≠0 mod p, by Fourier orthogonality
    Σ_j fhat_p(j+r) conjugate(fhat_p(j)) = p⁻¹ Σ_a |F_p(a)|² e_p(−r a) = O(√p).
Indeed on the geometric open curve the End representation of the irreducible SL₂-standard representation decomposes as the trivial line plus the three-dimensional irreducible symmetric-square representation; the scalar additive twist canceled upon taking End. Tensoring by the nontrivial rank-one e_p(−r a) leaves no geometric invariant/coinvariant: the twisted trivial line is nontrivial, and the rank-three irreducible cannot become a trivial quotient. Deligne and bounded conductor therefore give O(√p) for the normalized End trace sum, and restoring the bounded finite masks changes the answer by O(1). The case r=0 is exactly p+O(√p) from (2). On product ℓ the analogous autocorrelation factors are O(ℓ^{1/2} gcd(r,ℓ)^{1/2}) by CRT (unit scalings of the shift do not change vanishing).
This is not a mixed h/ℓ estimate. The completed physical frequency interval in the combined product of the h-trace and the ℓ-Fourier mask is ≈hℓ/A, below √h in the adjacent core for sufficiently small sieve ℓ. A shift by a multiple of ℓ leaves the periodic weight invariant but standard completion of the remaining h-trace pair correlation has size √h, too large in this short interval. Further averaging over the actual h,k,n parameters or stronger structured mixed-shift techniques remain necessary. The local autocorrelation might serve as an input, but no such global application is proved.
Independent mathematical cross-check passed the geometric End decomposition, additive twist, orthogonality and CRT gcd factor. Complete local autocorrelation only.


## 5. Mixed parameter, shift, and modulation correlations (reviewed)
Let λ=(h,k,n) with all parameters nonzero mod an odd prime p≥5, and denote by F_λ the actual local factor (1), masked at a=0 and T(a)=0. For λ′=(h′,k′,n′) likewise, impose the squarefree-quartic condition
    12 h⁴−11 h² k+256 k² ≠ 0 mod p,
    12 h′⁴−11 h′² k′+256 k′² ≠ 0 mod p.                        (3)
Then for any r,j mod p,
    Σ_a F_λ(a) conjugate(F_λ′(a+r)) e_p(j a)
      = p²+O(p^{3/2}) if λ=λ′ and r=j=0,
      = O(p^{3/2}) otherwise.                                   (4)
The exceptional locus is explicit and proper, with at most two k-values per nonzero h, or four h-values per nonzero k, by (3). To verify (3), write U=h/k,V=1/k, P_{U,V}(a)=(a²−U a+V)²+UV a. The polynomial h² M(a)/k² equals this monic quartic. Shift a=x+U/2 to obtain x⁴+(2V−U²/2)x²+UV x+V²+U⁴/16. Substituting in the elementary discriminant formula for x⁴+p₀ x²+q₀ x+r₀,
    256r₀³−128p₀²r₀²+144p₀q₀²r₀−27q₀⁴+16p₀⁴r₀−4p₀³q₀²,
gives V⁶ W(12W²−11W+256), W=U²/V=h²/k. Thus the nonmonic quartic (ka²−ha+1)²+ha has discriminant h² k³(12h⁴−11h²k+256k²). All removed denominators are units for p≥5. This confirms (3); in particular its coefficient of k² is 256, and of h⁴ is 12, both units at p≥5.

Proof of (4). Let G_λ be the irreducible weight-zero sheaf of §2 before finite point masks, with geometric determinant L_{ψ(−4(n/h)C(a))}: this follows from geometric determinant one of the rank-two Kloosterman factor (SL₂ monodromy) and the square of its additive rank-one twist. The exact overall sign convention/unramified normalization of the Kl₂ trace does not affect the geometric determinant or Hom argument. Each root of P_{U,V} is a simple root of the argument P(a) under (3); at a simple root the pullback of the nontrivial tame unipotent local monodromy of Kl₂ at zero is nontrivial. There are no other finite geometric singularities of G_λ (the additive twist is lisse at all finite points). On a common open curve for the two sheaves, possible artificial mask deletions do not change these local inertia representations; in particular a deleted point with trivial inertia in one and nontrivial inertia in the other still distinguishes the sheaves.

Suppose a geometric isomorphism G_λ⊗L_{ψ(j a)} ≅ T_r^*G_λ′ is possible. Equality of the finite singular sets, with both quartics squarefree and monic, implies the polynomial identity P_{U,V}(a)=P_{U′,V′}(a+r). Write W′=r²−U′r+V′. The shifted right side is [a²+(2r−U′)a+W′]²+U′V′a+U′V′r. Compare cubic coefficients: U′=U+2r. Quadratic coefficients now give W′=V. Linear coefficients give U′V′=UV. Constant terms give U′V′r=0. Since units U′,V′ are nonzero, r=0, then U′=U,V′=V and h′=h,k′=k. Comparing geometric determinants with the linear twist is now equivalent to triviality of the Artin–Schreier phase 4((n′−n)/h)C(a)+2j a. Its degree is ≤2<p; a nonconstant polynomial of this degree is geometrically nontrivial (wild at infinity). Since C has nonzero quadratic leading coefficient −k/h, the quadratic coefficient forces n′=n, then the linear term forces j=0. Thus the only possible isomorphism is the actual diagonal stated in (4). For that diagonal, §2 proved the main term.

For every other case, Hom(G_λ′ shifted, G_λ⊗L_{ψ(j a)}) has no geometric invariant/coinvariant by geometric irreducibility and the nonisomorphism just proved. Deligne and the uniform conductor bounds of §2 apply also to the pair tensor under finite translations and linear twists, giving O(√p) for the normalized trace sum. Multiplying by p restores O(p^{3/2}); the bounded removed masks contribute O(p). This proves (4).

In terms of the normalized discrete Fourier coefficients from §3, exact Fourier orthogonality gives the complete time-frequency correlation
    Σ_v fhat_λ(v+r) conjugate(fhat_λ′(v)) e_p(t v)
      = p⁻¹ Σ_a F_λ(a) conjugate(F_λ′(a−t))e_p(−r a).
It is ≪√p outside λ=λ′, r=t=0; on that diagonal it equals p+O(√p). This covers the actual local family with finite masks and the stated squarefree quartic restriction. It is only a complete local result; no incomplete bound at the short hℓ/A scale or global signed intermodulus theorem is asserted. At a squarefree product ℓ, the corresponding complete correlation factors by CRT, including local diagonal factors when all parameters/shift/modulation agree modulo one prime but not the other; one must retain those factors, not assume global distinctness implies local distinctness everywhere.
Independent mathematical cross-check passed the exact discriminant, finite inertia comparison, determinant twist rigidity and complete time-frequency correlation. Internal AI review only.
