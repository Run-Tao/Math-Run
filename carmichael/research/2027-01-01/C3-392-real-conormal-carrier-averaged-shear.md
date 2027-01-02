# Carrier-averaged real conormal strip via modular coefficient relation

January 1, 2027. A genuine further aggregate bound for smooth real strips of the completed prime angular trace. It uses an average over the two actual carrier dual frequencies v,w, not rational alignment of the real quadratic. A transfer to the full conormal Fourier weight would still require its joint smoothness in those carriers; we do not infer that automatically.

## 1. Setup

Let q≍H=B Kρ² be prime, q≥7, k,k′≍K and p≠0 units modulo q, v,w integer signed carrier frequencies in fixed boxes of length B. Work on a smooth separated real conormal region where |g|≈B (g=√(v_+w_+ k′/k)−v_+, with the appropriate signed convention), so the real parabola ψ(u)=α u²+β u+γ obeys
\[
 |\alpha q|\asymp \rho²,\qquad |\beta|\ll1.
\]
Assume \alpha q/ρ² and β have bounded fixed derivatives in normalized v/B,w/B, with \alpha q/ρ² bounded away from zero. The separated conormal coefficients have these properties directly. The constant γ is irrelevant to squared angular projections, so it need not satisfy the same derivative condition.

Use the actual normalized angular trace with d≠0,
\[
 F_{v,w}(u,\ell)=q^{-1}\sum_{a\bmod q,d\ne0}
    e_q(J(a,d)+ua+\ell d),\quad
 J=\frac{(v-p-pk'(a-d)^2)(1+w/p+k a²)}d\pmod q .
\]
Choose the centered representatives of d. In the strip test let the angular cutoff be smooth in u/q with compact support in a representative interval not crossing its boundary; allow arbitrary fixed smooth dependence on v/B,w/B. A joint normal profile of width Δ≍H/A=Kρ with bounded fixed normalized angular/carrier/normal derivatives is allowed. Expanding the periodized normal coordinate in ℓ-Fourier gives coefficients of size
\[
 O_j(\Delta/q)(1+\Delta |d|/q)^{-j}
\]
with the same decay for all fixed normalized angular and carrier derivatives. High-frequency aliases outside centered representatives are arbitrarily power-small because Δ grows. Thus on d dyad |d|≈D, factor out this coefficient size, leaving a smooth angular amplitude ω_d(u/q,v/B,w/B) with uniform normalized derivatives. It suffices to estimate its angular transform
\[
 S_d(v,w)=\sum_{a\bmod q}\sum_{u\in\mathbb Z}
 \omega_d(u/q,v/B,w/B)e_q(J(a,d)+u(a-\lambda)+d\psi(u))
\]
where λ is any fixed real or integer linear angular modulation (reduce modulo q for integer sampling). All test weights in this note are smooth jointly in the normalized carriers; the result is not for arbitrary masks in v,w.

## 2. Angular stationary phase and the short a-range

Put L=Dρ². First take dyads with L growing by a fixed power of B. Poisson in integer u, dual j, and lift A_0=a−λ−qj (a residue paired with j). This is a unit-spaced shifted lattice, each lift determines its a and j. The exact critical point and action are
\[
 u_*=-\frac{A_0+d\beta}{2d\alpha},\qquad
 \Phi(A_0)=-\frac{(A_0+d\beta)^2}{4d\alpha q}.
\]
The constant dγ/q is a common phase, irrelevant to absolute squares. The normalized stationary parameter is |dαq|≍L. For each fixed carrier pair, central lifts lie in an interval of length O(L) about −dβ (in particular |A_0|≲D), with the smooth original cutoff evaluated at u_*/q. The exact Gaussian Fourier identity gives
\[
 S_d(v,w)=\frac{q}{\sqrt L}e(\text{constant})
 \sum_{A_0} b(A_0;v,w)e_q(J(A_0+\lambda,d))e(\Phi(A_0))
 +O(q/\sqrt L).
\]
Here b includes the bounded comparable Hessian factor and original smooth amplitude, is nonzero only in that carrier-dependent interval of length O(L), and has normalized carrier derivatives O_j(ρ^(−2j)). Indeed u_*/q=−(A_0/d+β)/(2αq); its derivatives are O_j(ρ^(−2)) on the fixed enlarged compact region with A_0/d=O(1). The Gaussian expansion error per central lift is O(q L^(−3/2)); there are O(L) lifts per carrier. Outside enlarged support the separated normalized derivative is ≫L and grows with noncentral lift distance; repeated integration by parts sums these tails negligibly. Smooth extension by zero handles a critical point outside the original angular support. The exact modular lift A_0+λ is always integral modulo q, even for noninteger λ; all subsequent differencing steps are integer shifts in A_0.

## 3. Carrier mean square of the inner sum

Denote the inner sum by V_d(v,w), and average its square over v,w with a fixed smooth nonnegative compact majorant for the specified carrier region. Its support length in A_0 is uniformly O(L), though its center may move with v,w. Apply the elementary van der Corput averaging inequality with integer shifts 1≤n≤J, J≤L: sum first over carriers, retaining the signs of the cross terms before bounding absolutely. This gives
\[
 \sum_{v,w}|V_d|²\ll
 \frac L J \left[B² L+\sum_{1\le n\le J}|C_n|\right],
\]
where C_n sums the actual correlation over A_0,v,w including the smooth carrier majorant. The inequality is valid for a moving support center because each sequence has support in an interval of the same bounded length O(L), and the prefactor L/J is uniform.

The modular phase difference is linear in v,w. With a=A_0+λ mod q and the positive n shift, their coefficients are
\[
 C_v=k n(2a+n)/d,\qquad C_w=-k'n(2a-2d+n)/d.
\]
In particular the exact relation
\[
             k'C_v+k C_w=2kk'n\pmod q                         \tag{1}
\]
holds. All remaining modular terms are independent of v,w. The real phase difference has normalized carrier derivatives of order j bounded by O_j((n/ρ²)^j) after exponentiating: explicitly
\[
 \Phi(A_0+n)-\Phi(A_0)
  =-\frac{2(A_0/d+\beta)n+n²/d}{4\alpha q}.
\]
Its derivatives of any fixed positive order are O_j(n/ρ²) since |A_0/d|≲1, n≤L≤D and \alpha q/ρ², β are uniformly smooth. The two stationary amplitude derivatives are O_j(ρ^-2j); they are included in this bound for n≥1. Thus for each a,d,n, Poisson in the two integer carrier frequencies gives
\[
 \left|\sum_{v,w}\text{actual smooth cross amplitude}
              \ e_q(C_v v+C_w w)\right|
 \ll_N B²(1+(|C_v|_q+|C_w|_q)/(K n))^{-N}.                    \tag{2}
\]
Indeed the normalized Fourier derivative scale is n/ρ², so the frequency-center width in modular units is (q/B)n/ρ²≍K n. Nonnearest duals are summably negligible while n/ρ²≪B, as will be true for our choice of J. The bound uses the actual smooth cross phase and amplitude, not a freezing of the real shear.

Put g=gcd(k,k′). For each dyadic shell |C_v|_q+|C_w|_q≲Y K n with Y≥1 and YK²n≤c q for sufficiently small fixed c, use centered integer representatives in (1). It becomes an integer equality (all terms have magnitude <q/2 after choosing the constant). It forces C_v a multiple of k/g and determines C_w from C_v. There are therefore O(Y g n) possible coefficient pairs. The map a→C_v is injective modulo q because 2 k n/d is a unit. For each coefficient pair there are O(1) actual lifts A_0 in the union support |A_0|≲D; here D≤Cq. Thus this shell contributes O_N(B² Y g n (1+Y)^(−N)) to the absolute sum over A_0 of the signed carrier averages. At the larger shells where the integer equality may wrap, use the trivial polynomial number of lifts and (2)'s arbitrary decay. For J≤√L and D≲B X^ζ (the normal relevant scale q/Δ≈A up to subpowers), the wrap threshold q/(K² J) grows by a fixed power throughout adjacent boxes: it is at least a constant times √B ρ/K up to subpower loss, which has positive T exponent for δ≤.1. Also J/ρ²≪B by a fixed power. Hence these tails are negligible. We have proved |C_n|≪X^ε B² g n.

Choose J comparable to √(L/g) when L≥g, and J=1 otherwise (the trivial |V_d|≲L also suffices in the latter case). Summing n gives the aggregate
\[
 \sum_{v,w}|V_d(v,w)|²\ll_\epsilon X^\epsilon B² L^{3/2}\sqrt g .
\]
With the angular Gaussian factor q/√L restored and its remainder bounded separately, sum over nonzero d in the dyad:
\[
 \boxed{q^{-2}\sum_{v,w,|d|\asymp D}|S_d(v,w)|²
       \ll_\epsilon X^\epsilon B²\rho D^{3/2}\sqrt g .}       \tag{3}
\]
The squared total stationary error before normalization is O(B²D q²/L), smaller than the right side after normalization on these high L dyads. For low L dyads the earlier fractional-real-shear estimate (available individually per carrier and with a smooth angular cutoff by Fourier expansion) can be used; no Gaussian small-parameter bound is needed.

## 4. Signed strip bound and scale

Restore the normal coefficient Δ/q with its dyadic tail. Cauchy over the O(B²D) carrier/d indices and (3) gives the aggregate absolute signed angular-strip sum, for each high L dyad,
\[
 \ll_\epsilon X^\epsilon B²\rho^{1/2}\Delta D^{5/4}
              g^{1/4}(1+\Delta D/q)^{-N}.
\]
The normal dominant scale is D≈q/Δ≈A. The stated high-dyad assumptions all hold there. Summing these dyads yields
\[
 \boxed{
 \sum_{v,w}|\text{signed real strip trace}(v,w)|
   \ll_\epsilon X^\epsilon B²\rho^{1/2}q^{5/4}\Delta^{-1/4}
                  g^{1/4}.}                                  \tag{4}
\]
For explicit treatment of very low D, take the high L threshold L≥T^η for a sufficiently small fixed η; the remaining D≤T^η ρ^-2 have the previous fractional-shear shell bound O(B² Δ D q^(1/4)) up to logs, valid with the smooth angular cutoff. This is below the right side of (4) by a fixed power on the adjacent scales, since the ratio is at most D Δ^(5/4)/(ρ^(1/2)q). Normal tails D≫A X^ζ are rapidly negligible against the polynomial total trace norm. The Fourier-aliased normal tails have the same rapid bound by smoothness; because Δ grows, bandlimited truncation is legitimate.

At balance (4) improves the previous per-carrier q^(5/4) bound summed over B² carriers by Δ^(-1/4)≈K^(-1/4), for g of bounded size. In the actual average over k,k′≍K the factor g^(1/4) costs only X^ε: sum over their gcd g gives O(K²) since ∑g^(-7/4) converges. The extra ρ^(1/2) remains in (4) on skewed scales. The gain comes from the exact linear relation (1) and integer no-wrap region for modular low dual frequencies, not from aligning a real parabola with a modular one.

This proves an aggregate signed bound for the specified smooth real strip class with joint carrier derivative control. It does not prove that every exact broad conormal Fourier weight belongs to this class; a transfer would have to check its full joint smoothness in v,w (including oscillatory boundary terms) and the scale of all other variables. Nor would this local gain alone close the full broad-arc covariance budget. Independent mathematical cross-check passed the joint smooth-class stationary transformation, exact modular coefficient relation, integer no-wrap region, signed carrier mean and low-d tails. Internal AI review only; full actual broad conormal weight transfer is not asserted.
