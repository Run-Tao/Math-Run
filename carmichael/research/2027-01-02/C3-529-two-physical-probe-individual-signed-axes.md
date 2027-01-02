# Two physical probes for an individual full vertex: exact CRT and signed axes
Status: independently cross-checked by mathematical AI review in Sections 1–6; no external peer review. This is a positive enlargement of the individual set, not the actual pair count or an unrestricted covariance estimate.

## 1. Exact graph and projection
Write q=bc, s=b+c, E=s²−q and physical label a=β. Assume positive dyadic β~A, b~B, c~C with B≤C, all three pairwise coprime. The ordinary C3 variables satisfy

k β q = m(q+sβ)+s+β,  R=(qm+s)/β∈Z,

hence (q+sβ)R=q²k+E. Put K=M/A, m~M. We work where M≪Q=BC, K≪B, and R~qK<q² (all strict at the critical box below). Since (q+sβ,q)=1, define Fβ≡E·overline(q+sβ) mod q². Any actual vertex gives the canonical lift Fβ=R. Each fixed (β,b,c) has at most one actual m in an interval of length O(M)<q, because βR=qm+s and R is unique. Therefore the actual count is bounded above by
  Σ_{β,b,c units} W_B(c Fβ/q²) W_C(b Fβ/q²),                 (1)
where W_j is a nonnegative smooth 1-periodic bump ≥1 on the genuine projected interval, with support width O(K/j) around zero. In fact the genuine R gives cR/q²=R/(bq)~K/B, and bR/q²~K/C. One may use smooth bounded nonnegative independent dyadic cutoffs on all three labels, equal to 1 on their original boxes. This projection is necessary only: it admits other CRT lifts. No converse, no transfer to arbitrary pair weights, and no claim of retaining the exact full condition.

Taking w fixed compactly supported smooth ≥1 on the bounded actual normalized intervals, W_j(x)=Σ_{l∈Z} w(j(x−l)/K) gives exact Fourier coefficient (K/j) w_hat(n K/j). Set N_b=B/K,N_c=C/K. Expansion of (1) is absolutely convergent and has common scalar K²/Q, smooth Schwartz coefficients on the two frequencies n_b,n_c. Exact unit masks are maintained. Soft dyadic frequency shells, including isolated zero and low n, may be used; Schwartz tails are summed, not asserted absent.

## 2. All-composite CRT and the correlated diagonal
Put w0=q sbar mod q² and G=s−w0, where sbar is the inverse of s modulo q². Then
  w0²=0, G w0=q (mod q²), Fβ=G·overline(β+w0) (mod q²).
The identities hold by multiplying (β+w0)s=q+sβ and E sbar=G. In the physical CRT (b,c)=1, w0≡b,G≡c mod b², and w0≡c,G≡b mod c². Thus the exact Fourier phase is
 e_{q²}((c n_b+b n_c)Fβ)
 =e_{b²}(n_b overline(β+b)) e_{c²}(n_c overline(β+c))
  e_b(n_c overline(cβ)) e_c(n_b overline(bβ)).              (2)
For example, mod b² the multiplier is c n_b+b n_c, Fβ=c/(β+b), and CRT requires c^{-2}; the second term reduces to e_b(n_c/(cβ)). This uses only units, not primes.

Use inverse expansion modulo b² and reciprocity twice:
 e_{b²}(n_b overline(β+b))
 =e_{β²}(n_b bbar)e_β(−n_b overline(b²))
   e(n_b/(β b²)−n_b/(β² b)).
There is an analogous identity in c. Reciprocating the final c-modulus cross term in (2) to modulus bβ and taking its CRT gives
 e_{β²}(n_b bbar+n_c cbar)
 e_β(−n_b overline(b²)−n_c overline(c²)−n_b overline(bc))
 e_b((n_c−n_b)overline(cβ)) e(Rreal),                      (3)
where
 Rreal=n_b/(β b²)−n_b/(β² b)+n_c/(β c²)−n_c/(β² c)+n_b/(bcβ).
Every inverse here is in the displayed modulus. In the hard box, all real corrections are tiny on the natural Fourier rectangle; they are exact smooth phases with bounded normalized derivatives there, and may be retained for tails.

On the correlated diagonal n_b=n_c=n the cross phase in (3) vanishes exactly. Its total coefficient mass per tuple is at most
  (K²/Q) Σ_n |w_hat(n/N_b) w_hat(n/N_c)| ≪ (K²/Q)(1+N_b) ≪ K/C,
since 1≤N_b≤N_c. Absolute summation over β,b,c gives O(ABK)=O(BM). The isolated joint zero mode has size O(AK²). There is no cancellation assumption in either estimate.

## 3. Signed single-axis bounds, including all composite label masks
Consider n_b=0,n_c=n≠0. Formula (2) reduces to
 e_{c²}(n overline(β+c)) e_b(n overline(cβ)).
Reciprocity sends the second term to e_{cβ}(−n bbar)e(n/(bcβ)).
For fixed β and a dyadic |n|~L, L≥1, take Cauchy in (c,n), retaining the unit restriction (c,β)=1 in the outer variables. The first phase is independent of b. All original b dependence consists of its dyadic cutoff, the unit mask (b,cβ)=1 and the real tiny correction. Use a smooth compact nonnegative n-majorant equal to 1 on the shell; the rapid coefficient decay can be pulled out by Cauchy, with a factor ≪_J (1+L/N_c)^{-J}. The inner square energy is bounded by
 E_β(L) = Σ_{c~C, (c,β)=1} Σ_n V(n/L) |Σ_{b~B,(b,cβ)=1} w_B^0(b) e_{cβ}(−n bbar)e(n/(bcβ))|²
 ≪_ε X^ε (L BC+B² C).                                     (4)
Here w_B^0 is any bounded fixed b cutoff; V fixed smooth and compactly supported. To prove (4), expand b,b′. Diagonal contributes O(LBC). For b≠b′ use exact n-Poisson. A centered residue d≡bbar−b′bar mod cβ yields decay in L|d|/(cβ); the real correction moves its argument by L(1/(bcβ)−1/(b′cβ)). For L≤N_c X^η with tiny η this is negligible (and for arbitrary L the same argument may use tolerance max(cβ/L,1/B) since shift of d is O(1/B)). In the centered shell |d|≲2^j C A/L, the congruence
 cβ divides d b b′+b−b′
 supplies a nonzero integer: if d=0 then b−b′≠0; if |d|≥1, b b′>|b−b′| (positive dyads). Moreover d is in exactly one residue class modulo β because (bb′,β)=1. Thus at fixed b,b′ there are O(1+2^j C/L) choices for d and divisor-many actual positive c per d. When L≤C this is O(2^j C/L), and summing rapid dyadic weights proves (4). If L>C the same proof gives O(X^ε(LBC+L B²)); no problem because the Fourier tails L>C have rapid decay. More uniformly the resulting square bound is O(X^ε (LBC+B²(C+L))). The units allow dropping remaining masks only after taking the positive Poisson-kernel majorant; no coprimality independence is used. The Poisson sum tails over frequencies far beyond one centered period are accounted for by rapid decay, with L≥1.

By Cauchy, the unnormalized signed shell for fixed β is
 ≪ X^ε (1+L/N_c)^{−J} C [L√B+B√L], 1≤L≤C,
and the general L>C expression follows from (4)'s replacement B²(C+L). Sum shells. The polynomial factors increase toward N_c; tails are summable with J sufficiently large. Multiply the common scalar K²/Q and sum β to obtain
 |axis n_b=0| ≪_ε X^ε [M C/√B + A K^{3/2} √C].             (5)
The symmetric axis n_c=0 is bounded by
 X^ε [M B/√C + A K^{3/2} √B].
This is genuinely signed, not pointwise completion on fictitious independent labels, and remains valid for composite mutually coprime physical labels. A smooth separated product cutoff in β,b,c is sufficient; no arbitrary b-dependent first support or coupled physical masks are allowed under this proof.

At the maximal-G benchmark X=Z^99, (A,B,C,M,Q,K)=(Z^13,Z^15,Z^17,Z^18,Z^32,Z^5), the joint zero is Z^23, correlated frequency diagonal Z^33, nonzero axes ≤Z^29 and ≤Z^28 respectively (the terms in (5) have exponents 27.5 and 29; symmetric terms 24.5 and 28). Hence all of these sectors fit the individual target X^(1/3)=Z^33. The generic offdiagonal n_b n_c(n_c−n_b)≠0 is open.

## 4. Selected generic offdiagonal pointwise cancellation, and remaining obstacle
For fixed β,b,n_b,n_c, formula (3) is a smooth reciprocal phase in c. At shifts c→c+βh with |h|≪C/β, high β² digit changes by e_β(−n_c h cbar²), every lower β phase is invariant, and the b cross factor changes by e_b(−(n_c−n_b) h overline(c(c+βh))). This latter formula is exact because β cancels in the difference of c inverses. On selected prime b, with d=n_c−n_b and h both units mod b, complete b sums with a linear completion twist are O(√b) by the usual prime-field rational Weil bound (two distinct poles, each nonzero coefficient). The all-prime-power inverse-square completed β sums are O_ε(X^ε√(β gcd(n_c h,β))) by the square root bound previously proved for this family (stationary cubic congruence and final digit Gauss). For (n_c,β)=1, averaging h with its gcd divisor witness, vdC and completion give
 |Σ_c smooth phase|² ≪_ε X^ε (C²/H+C√(β b)),
 H≈C/β (and H≪b in the benchmark).
The real corrections in (3) have bounded smooth seminorms and unit masks at both c values are exact in completion. At benchmark this is a power gain in c only, not close to the full individual target after absolute summation of other labels. This selected branch does not purport to cover composite b or nonunit n_c.

There is an exact further localization if the two original smooth frequency variables are summed jointly in the shifted correlation before absolute values: write centered u≡h overline(c(c+βh)) mod b and v≡h cbar² mod β. The two linear phases test |u|≲b/N_b~K and ||u/b+v/β||≲1/N_c, forcing centered |v|≲β K/B+β/N_c, plus dyadic rapidly decaying tolerances. In the actual small-h regime h≪b,β, u,v are nonzero; b divides u c(c+βh)−h and β divides v c²−h, both nonzero. Fixing h,c,u,v gives divisor-many β then b. This arithmetic feature is real but direct Cauchy-vdC before the frequency sum has an excessive diagonal floor AQ/√H at H≈C/A. The joint localization has not yet yielded full signed generic offdiagonal estimate. Do not claim a new endpoint from it.

A naive global two-frequency large sieve also faces density: raw tuple count AQ=Z^45, cells about N_b N_c=Z^22, so any uncentered close-pair energy is at least on the order Z^68 by pigeonhole if using the full rectangle. Its square root is Z^34, larger than Z^33. This is a positive-energy limitation, not a lower bound on the signed expression (1). A truly centered/masked structural gain is needed.

## 5. New centered sum-probe Fourier matrix (candidate)
Define θ_sum=(b+c)Fβ/q² mod 1. For any fixed nonnegative smooth periodized majorant V of width 1/N_b=K/B, the physical sum-filter mass at a fixed label β is
 Dβ=Σ_{b,c units} V(θ_sum),
with fixed separated smooth b,c cutoffs. The exact formula (3) on n_b=n_c=n gives its Fourier phase as
 e_{β²}(n bbar+n cbar) e_β(−n bbar²−n cbar²−n bbar cbar)e(Rreal(n,n)).
The n-cross term e_β(−n bbar cbar) is a Fourier matrix, not an independent absolute completion. We claim
 Dβ ≪_ε X^ε [BC/N_b + √(β BC)(1+(√B+√C)/β+√(N_b BC)/β²)].       (6)
This is uniform composite β in the relevant dyads, assuming B≤C, N_b≥1, fixed smooth separated profiles.

Proof. Expand (b,c)=1 by Möbius in d|b,c, (d,β)=1; write b=d x,c=d y, lengths U=B/d,V=C/d. The unit restrictions on x,y mod β remain separate. The residual real phase has exact own b,c terms plus n/(bcβ), and all normalized derivatives are bounded for |n|≤N_b X^η in the hard box (for larger n use Schwartz). Decompose the coupled real factor into a Fourier tensor on the compact normalized x/U,y/V rectangle, with summable ℓ¹ seminorm coefficients (its factors have smooth derivative norms polynomial in their mode). Thus it suffices to work with separated smooth weights with these costs, absorbed by the rapidly decaying tensor coefficients. In lower β phases inverse coefficients acquire dbar or dbar², always units. Let g=(n,β), n≠0. Split x=x0+β i; from the exact inverse lift the high digit phase is e_β(−n dbar i x0bar²), while lower phases depend only on x0. For every unit x0, smooth Poisson gives a high digit sum bounded by O_J(U/β(1+(U/β)||n dbar x0bar²/β||)^−J) if U≥β (if U<β only O(1) possible i). Since the image residues are multiples of g and the fiber of any image is at most g X^ε, using the all-prime root count of a unit square modulo β/g, one obtains an ℓ² bound over x0 of X^ε(U+gU²/β²), and analogously V. When U<β it follows directly from the number of nonempty residues, O(U); no need to complete empty high digits.
The full Fourier matrix e_β(−n dbar² x0bar y0bar) on all residues has operator norm √(βg): its square Gram consists of g-sized equal-residue blocks times β. Restricting to unit rows and columns preserves the bound. Thus weighted signed sum at fixed n,d is bounded by
 X^ε √(β U V) [√g+ g(√U+√V)/β +g^{3/2}√(UV)/β²].
The zero n-mode contributes O(BC/N_b). For nonzero |n|~L smooth Fourier coefficients have mass scale N_b^-1(1+L/N_b)^−J. Sum over g|β with g≲L; #nonzero n divisible by g in the shell ≪L/g. The weighted average of √g, g, g^{3/2} is bounded respectively by X^ε, X^ε, X^ε √L. Summing dyadic L and harmonic d (1/d) proves (6); tail bounds remain polynomial, so no issue. All coprimality masks are exact by Möbius rather than assumed separable.

At benchmark, (6) is X^ε Z^{22.5} per β (geometric mass Z22), versus the elementary absolute completed two-variable estimate Z26. This is a genuinely signed Fourier matrix gain. Use it as a positive weight on the second probe: choose V such that the original product W_B(θ_b)W_C(θ_c) is bounded by Cst V(θ_sum) W_C(θ_c), since θ_sum=θ_b+θ_c and support widths 1/N_b≥1/N_c. This is a new positive enlargement, not an equality. On the second-probe n-axis (n_b=0,n_c=n phase (2)), Cauchy as in §3 with the static weight V(θ_sum) gives diagonal in the expanded b,b' square at most X^ε L Dβ; here 0≤V≪1. On the natural shells L≲N_c, its contribution normalized after the outer c,n Cauchy and coefficient K/C and all β is bounded by
 X^ε A√(C Dβ) ≪ X^ε Z^{32.75}.
The zero second-probe mode K/C·Σβ Dβ≪X^ε Z^{23.5} is also harmless. However the weighted nonzero b-b' correlations have not been bounded. The exact remaining positive near-collision estimate sufficient for this variant, at benchmark, is
 Σ_{b≠b'~B,c~C} V(θ_sum(β,b,c)) V(θ_sum(β,b',c)) 1{||bbar/(βc)−b'bar/(βc)||≲1/N_c}
 ≪ X^ε Z^{23} per β (or an appropriately averaged version). The unweighted divisor bound gives Z35, and simple intersection with the filter gives no proven factor saving. No assertion that the positive weighted estimate is true or needed globally; signed energy can be smaller than this sufficient bound.


## 6. Exact weighted inverse-bin hyperbola and small collision sectors (candidate)
Keep physical β fixed and c~C, units β,b,b',c; write 
 L(b,c) ≡ bbar+cbar−β(bbar²+cbar²+bbar cbar) mod β²,
where bars in the leading terms are mod β² and in the β multiples mod β. The real correction from (3) on its frequency diagonal is negligible compared with the sum probe width in the cap neighborhood: after multiplying by β² it has size O(β/B²+1/B+β/C²+1/C+β/(BC)). Enlarge the centered L window by a constant and choose the unique integer L in that window, |L|≲W=β²/N_b<β²/2. Put L_c≡overline(c+β) mod β², using any fixed integer representative. Exact inverse expansions give
 L−L_c ≡ (1−β cbar) overline(b+β) mod β²,                    (7)
 equivalently (b+β)(c+β)L≡b+c+β mod β².
Thus the sum phase is a linear fractional chart in each physical factor, not a quadratic inverse. At fixed (β,c), b↦L is injective on b modulo β². In the benchmark B≪β² this excludes all distinct b,b' with equal L.

For an inverse bin with y≡bbar mod βc, choose y in the actual bin of width D_y≈βc/N_c≈βK, with intervals lifted in the standard way even at the wrap. Then
 z=(y−(L−L_c))/β ∈ Z,
and z varies in an interval of length O(K+W/β)≪K around a fixed real center associated to the bin (the constant L_c is shared). The two exact congruences at the original moduli are
 b y≡1 mod c, (b+β)(L−L_c)≡1−β cbar mod β².
Let P=β²c and λ the CRT projector 0 mod β², 1 mod c. Their combination is exactly
 [b+(1−λ)β][L−L_c+λ β z]≡R_* mod P,                        (8)
 R_*≡1−β cbar mod β² and 1 mod c (a unit).
Conversely (8) together with integer z and the identity y=L−L_c+β z enforces both congruences, including y≡bbar mod β (from (7)). It is a true modular hyperbola on an anisotropic three-variable grid: b length B, L width W, z length K with fixed translated centers. Modulus P has exponent Z43 at benchmark, leading monomial bL exponent Z31 and mixed term bz exponent Z20. No bounded occupancy theorem follows solely from these numerical weights; in particular do not apply a two-variable hyperbola theorem while ignoring z or its large CRT coefficient. This is a reformulation of the weighted inverse-bin offdiagonal arithmetic, not a solution.

### 6.1 Rigorous positive deletions within the weighted near-collision sum
All of the following concern the actual physical sum (the candidate sufficient weighted correlation of §5); no independent density factors. Denote by d the centered difference y−y' mod βc, |d|≲D_y, and by Δ=L−L' the signed grid difference (|Δ|≲W); then Δ≡d modβ, and
 βc | d b b'+b−b'.                                         (9)
The divisibility integer is nonzero for b≠b', as in §3. If d=0, βc|b−b' forces equality since B≪βc. For every admissible b,b', d lies in one residue class mod β. At fixed β, b,b' and d in that class, divisor recovery gives X^ε choices for c. All differences and divisibility heights are polynomial. Consequently:
- Pairs with |b−b'|≤J contribute O(X^ε B(1+J)(1+K)), because there are B(1+J) label pairs and O(1+K) choices d. At cap J≤Z³ is harmless (≤Z23), excluding the exact diagonal separately.
- Pairs with b≡b' modβ contribute O(X^ε B(1+B/β)(1+K)), cap Z22. More generally, (b−b',β)≥G contributes O(X^ε B(1+B/G)(1+K)) by a divisor witness of β, hence G≥Z12 also fits Z23. These are positive deletions on the weighted correlation, not on the actual individual count by themselves.
- Small centered d, 0<|d|≤D0, contribute O(X^ε D0 B(1+B/β)). Fix d,b: the mod-β equation in (9) gives b' uniquely modβ since the required unit b' implies 1−d b is unit; then recover c by divisors. At cap D0≤Z6 fits Z23.
- Small grid difference 0<|Δ|≤L0 contributes O(X^ε L0 B(1+B/β)(1+C/β)) even if the inverse-gap condition is omitted. For fixed Δ,b, the modulo-β difference Δ≡bbar−b'bar determines the unique unit b' residue if it exists. There are O(1+B/β) actual b'. Subtract (7) at the two factors:
  Δ (b+β)(b'+β) ≡ (b'−b)(1−β cbar) mod β².
Write g=(b'−b,β)=(Δ,β). After subtracting the already vanishing mod-β piece and dividing β, the remaining linear congruence in cbar has coefficient b'−b, fixes c mod β/g if soluble, hence O(1+Cg/β) possibilities. Summing g|β,g|Δ with nonzero Δ gives X^ε L0 (1+C/β) since there are O(L0/g) nonzero multiples of g. At cap L0≤Z² fits Z23; Δ=0 was already excluded by injectivity. No unit assumption on Δ,β or b−b'.

These sector counts and exact hyperbola are actual weighted near-offdiagonal progress, but the unrestricted far Δ,d,b−b' with low normalized gcd remains. Direct additive determinant estimates or a divisor count on (8) with z treated as an arbitrary independent label do not bound it at Z23. The modular hyperbola uses the true z defined from the shared inverse-bin lift, not an extra free variable in the original count.

The selected weighted inverse-bin bounds do not settle the generic off-diagonal sector; the signed transfer remains open.
