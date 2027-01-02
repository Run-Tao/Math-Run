# Shared E0² shifted inverse from the S² h-window: exact reciprocity and complete harmonic collision bounds

January 2, 2027. Independently developed with the fixed-total-sum route. The exact phase shares the physical E0=b²+bc+c², with affine k numerator. We prove genuine complete same-n / fixed-k / mixed harmonic collision bounds on this chart. They do not bound the actual short signed h mean: no independent full-period parameter average over E0² is present. All phase identities and real corrections retained.

## 1. Actual chart, units and exact real reciprocity

Fix physical coprime b,c, q=bc,s=b+c, E₀=s²−q=b²+bc+c²≈C². Then gcd(E₀,s)=gcd(E₀,q)=1. For a label a put S=s+a, Q_a=q+a s=s S−E₀, retain original a,b,c pairwise coprime. In this chart impose gcd(S,E₀)=1, equivalent to gcd(S,Q_a)=1 (also equivalent to gcd(Q_a,E₀)=1 since s unit E₀). This is an actual selected sector, not an automatic hypothesis in all boxes. For a genuine full label, any d=gcd(S,E₀) divides k: hQ_a=(1+a²k)s+a reduces mod d to 0=s³k, with s unit. In particular prime S≫K is automatically in the unit sector; prime E₀>S is also.

The full graph h=ak−m obeys
  h Q_a=(1+a²k)s+a=S+k s(S−s)².
Thus necessary on the unit sector:
  h≡−s³k·overline(E₀)_{S²}
       +S[(2s²k−1)overline(E₀)_S−s⁴k overline(E₀²)_S] mod S².
This follows by expanding Q_a^{-1}=(-E₀+sS)^{-1} mod S² exactly. The S² congruence with actual positive integer h≈H=AM/B and k≈K=M/A is a positive necessary enlargement only; it is NOT claimed sufficient for the full equation.

By reciprocal fractional identities term by term, the Fourier phase of this residue at integer n is
  e_{E₀²}(n[A(k)·Sbar+E₀ s³k·Sbar²]) · e(n R(a,k)),
  A(k)=E₀+k s²(2q−s²),
  R(a,k)=−k s³/(E₀ S²)+(2k s²−1)/(E₀ S)−k s⁴/(E₀² S).
All bars in the first phase are modulo E₀², and real correction is fully retained. Put w=E₀ sbar mod E₀². Then w²=0 modulo E₀², A(k)w≡E₀ s³k because A(k)≡k s⁴ mod E₀. Thus the mixed harmonic is EXACTLY
  e_{E₀²}( n A(k) inv(S−w) ) e(n R(a,k)).            (1)
No k-unit hypothesis needed for this algebra. The numerator A(k) is a unit modulo E₀ iff k is, and equals E₀+k q² modulo E₀². Also S−w≡Q_a sbar, so coefficient =s(E₀+k q²) inv(Q_a) modulo E₀². On an actual full label this coefficient equals s R_full modulo E₀², R_full=(mq+s)/a. This last simplification cannot be imposed on the enlarged S²-only graph.

The real correction simplifies to
  R(a,k)= k s²[a s²−q(s+2a)]/(E₀² S²)−1/(E₀ S).
Uniformly with A≤B≤C, E₀≈C², S≈C:
  |R|≪K B/C²+C^{-3},
  |∂_a^j R|≪_j K C^{-j-1}+C^{-j-3}   (j≥1).
At natural h-window harmonic N=C²/H (n≲X^η N), nR can be of size (B/A)², cap Z⁴; it is NOT negligible. Normalized a derivatives satisfy |n| A^j |∂_a^jR|≪X^η (B/A)(A/C)^{j−1}; at cap j=1 has Z² variation and j=2 is O(Z^{-2+o(1)}). For fixed physical row,k,n, it can be linearized in a on its dyad with genuine small quadratic remainder there (ordinary real linear twist retained), not discarded. Derivatives in physical b,c require their actual changing scales and are not claimed subpower.

A broad smooth h-window yields prefactor H/S²≈1/N and Fourier decay n up to N X^η. Both labels retain the SAME E₀,s,w and actual physical factors. E₀ itself has divisor-many physical representations via E₀=Norm(b−cω), ω²+ω+1=0: the Eisenstein integers are Euclidean for this norm (nearest triangular-lattice point), hence a UFD; b−cω divides the rational integer E₀ and its number of algebraic divisors is O(X^ε), using at most two prime factors above each rational prime and six units; there is no free period of an independent outer coefficient at fixed E₀.

## 2. Exact leading same-n collision and physical far-k incompatibility

Define P(a,k)=A(k) inv(S−w) mod E₀². Its leading residue mod E₀ is k s⁴ inv(S). For same n, a leading collision nP₁≡nP₂ mod E₀ iff
  E₀ | n D, D=k₁ S₂−k₂ S₁.
Since |D|≲KC≪E₀ when K≪C, for n unit E₀ this forces D=0, hence
  k₁(a₂−a₁)=(k₂−k₁)S₁.
In particular it is impossible on |Δk|≫ K A/C by a sufficiently large fixed constant. In cap Z units K A/C=Z¹; the independently deleted |Δk|≤Z² sector leaves no far-k same-n diagonal for unit n. More generally if g=(n,E₀) satisfies E₀/g≫KC, the same exact conclusion follows. Distinct n are NOT covered by this argument.

The leading same-n collision mass on D≠0 admits a uniform positive count over the actual labels and harmonic n, before any signed transfer. Number of nonzero n with |n|≲N, E₀|nD is O(N gcd(E₀,D)/E₀) (no +1). For fixed a₁,k₁ let g₁=(S₁,k₁). For each divisor d|E₀, possible nonzero D multiples count O(CK/d). Each fixes a linear equation k₁ a₂−S₁ k₂=D−k₁ s, whose integer solutions have step S₁/g₁ in a₂, hence O(1+A g₁/C) solutions in the actual a₂ dyad. Expanding gcd by Σφ(d), summing d with divisor loss, gives
  Σ_{a₂,k₂:D≠0} gcd(E₀,D)≪ X^ε CK(1+A g₁/C).
The aggregate Σ_{a₁,k₁} gcd(S₁,k₁)≪X^ε AK follows by divisor expansion and floor counts (K≲A on the selected live boxes; otherwise include K² harmless as appropriate). Therefore the same-n NONZERO leading collision count per physical row is
  ≪ X^ε (N/E₀) A C K² ≍ X^ε Q M/A².                 (2)
At cap Z24. This is a genuine complete congruence-collision count, not a bound for the signed high sum at the one actual parameter.

## 3. Exact fixed-k complete collision (all k gcds under cap margins)

B's independent observation extends the full E₀² collision at fixed k. For two triples let u_i=n_i k_i. Equality n₁P₁=n₂P₂ mod E₀² implies, by multiplying true shifted denominators:
  D_u=u₁ S₂−u₂ S₁=E₀ j,
  D_n=n₁ S₂−n₂ S₁≡s³ w' mod E₀,
  w'=u₁−u₂−s j.
Indeed expand (n₁E₀+u₁U)(S₂−w)−(n₂E₀+u₂U)(S₁−w) with U=s²(2q−s²)≡s⁴ mod E₀ and w=E₀ sbar, then divide E₀. Also
  s w'+u₁ a₂−u₂ a₁=−q j
exactly from E₀=s²−q. At cap |j|≲NK/C=Z6, |w'|≲NK=Z23 (stronger ≲NK Q/E₀=Z21 from l₁Q₂−l₂Q₁), both real integers.

If k₁=k₂=k, g=gcd(k,E₀), low equation k D_n=E₀ j gives E₀/g|D_n, then high equation and s unit imply E₀/g|w'. Provided |w'|≪E₀/g with fixed strict margin (cap E₀/g≥Z29), this forces w'=0. Then D_n≡0 modE₀ ⇒k|j exactly, so set j=k j'. The exact identity gives n₁ a₂−n₂ a₁=−q j'. Under |n₁ a₂−n₂ a₁|≪NA<q (cap Z31<Z32), j'=0 and n₁=n₂ from w'=0, then a₁=a₂ if n≠0. This proves fixed-k complete diagonal for all k gcds and no extra gcd(q,k) assumption, on the explicitly stated margins and unit S chart. Zero n is separate. It says nothing about mixed k,n collisions.

## 4. Mixed full-period collision count (unit n,k branch)

Now retain n,k units E₀ and nonzero harmonic |n|≲N, so P(a,k) is unit E₀². For a fixed pair of label values (a_i,k_i), any two harmonic collision pairs (n₁,n₂),(n₁′,n₂′) satisfy n₁ n₂′−n₁′ n₂≡0 mod E₀² by eliminating the fixed unit coefficients. Since N²≪E₀² (cap Z36≪Z68), this is exact. Hence all collisions (if any) lie on one primitive signed harmonic ray (r₁,r₂), with n_i=t r_i and gcd(r₁,r₂)=1. The unit restriction makes t an E₀-unit, so the primitive ray itself satisfies the collision congruence.

Modulo E₀ let r₁ k₁ S₂−r₂ k₂ S₁=E₀ j. If j≠0, necessarily max(|r_i|)≳E₀/(KC)≈C/K, so there are O(NK/C) harmonic multiples. Summing all label quadruples gives
  ≪ A² K³ N/C.                                     (3)
At cap this is Z42.

If j=0 the exact ratio n₁k₁ S₂=n₂k₂ S₁ permits at most O(N gcd(k₁S₂,k₂S₁)/(KC)) harmonic pairs for each k and distinct a. To sum this gcd, write g₀=gcd(S₁,S₂), L₀=lcm(S₁,S₂). Divisor expansion and counts of positive multiples of d/gcd(d,S_i) give
  Σ_{k_i≈K} gcd(k₁S₂,k₂S₁)
    ≪ K² Σ_{d≤KC} gcd(d,S₁)gcd(d,S₂)/d
    =  K² Σ_{d≤KC} gcd(d,L₀)gcd(d,g₀)/d
    ≪ X^ε K² g₀.
For the last bound expand both gcds by their divisor sums; the inner harmonic over lcm(u,v)|d yields gcd(u,v)≤g₀. Summing distinct a values gives Σ gcd(S₁,S₂)≪X^ε A² by fixing S₁ and summing gcd with nonzero gaps. Thus j=0 contribution on distinct a is
  ≪ X^ε A² K N/C.                                 (4)
At cap Z32. If the same a and k, diagonal count O(A K N), cap Z36. If same a but different k, j=0 gives n₁ k₁=n₂ k₂ and high equation U≡s³ w'=0 (u_i equal,j=0), i.e. (n₁−n₂)S≡0 modE₀. Since N≪E₀ and S unit, n₁=n₂, hence k identical; no such offdiag. Same-a, j≠0 is already in (3). All signs have bounded multiplicity, n=0 omitted.

Consequently total FULL E₀² complete residue collision energy of the actual unit label+harmonic sample is
  ≪ X^ε [AKN + A² K N/C + A² K³ N/C].               (5)
At cap Z42. This is complete additive orthogonality/Parseval for an artificially averaged coefficient if such a period were available. There is no assertion that actual fixed coefficient 1 or physical s/E₀ outer average supplies this period.

## 5. Actual transfer still open

The necessary h-window harmonic sum is weighted by actual physical b,c, with E₀ norm representations divisor-many and k/S shifts as above. Collision estimates (2),(5) do not imply cancellation at its fixed phase parameter. In particular same-n diagonal exclusion does not touch cross-n,k correlations; fixed-k independence does not touch generic mixed k. At fixed E₀, physical s values have only divisor multiplicity, NOT a full free residue family. The real twist nR must remain, though its a dependence can be linearized with small quadratic error under stated margins. Reciprocity of the chart back to Q_a exactly gives
  e_{S²}(n h_res)=e_{Q_a}(-n[(1+a²k)s+a] inv(S²)) e(n[(1+a²k)s+a]/(Q_a S²)),
when gcd(S,Q_a)=1. Thus ordinary inversion can cycle to the original weak h window, and no independence or generic Kloosterman cancellation is asserted. A real short/signed aggregate over actual physical E₀,s (or cross-parameter dispersion) is still needed.

Independent AI mathematical cross-check passed §§1–5, with the stated units, scales and exact collision scope. No external peer review or actual signed transfer is claimed.