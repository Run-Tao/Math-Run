# Direct prime-pair local flat spectral trace: complete parameter-shift covariance with exact degeneracy

January 2, 2027. Private new local lemma for the actual direct pair cubic spectral chart. Uses the independently passed selected-prime note the reviewed proof record and the direct pair universal primitive cutoff. It is a complete single-prime covariance with explicit shift/modulation degeneracies, not an incomplete global signed bound across the moving qL/s factors.

## 1. True spectral packet and base parameterization

Fix distinct odd prime labels R=a1 (anchor) and E=a2, pairwise coprime, at fixed other-label integer, with n unit at R,E and the actual local coprime-s mask. Work at either p=R or p=E, p≥5. Use LOCAL b,c Fourier coordinates k,l modulo p², which are scaled by CRT in the full box. At p=R the local phase Fourier coefficient depends on n mod p², t mod p, k,l mod p². At p=E it depends on n mod p, t mod p², k,l mod p². Denote the domain of these four variables by Ω_p, of size p^7.

Let T_p(v)=p² Fhat_p(k,l;n,t), the unit-normalized actual local transform (zero outside its support). Its base-mod-p support consists exactly of n,t,k,l all units, k+l≠0, and
    k l=C n² t³ mod p
for a fixed unit C determined by the other label and local CRT coordinate (C=−E^(-5) at p=R, C=R^(-5) at p=E). Only the fact that C is a fixed unit will matter below. The value has unit modulus on this support, independent of all high digits in magnitude. These are the exact reviewed lift formulas, not abstract chosen phases.

A more useful bijective base parameterization uses b,c,n units modulo p, b+c≠0:
* At p=R, t=−E/(bc), and k=−n Ebar/(b² c), l=−n Ebar/(b c²).
* At p=E, t=R/(bc), and k=−n Rbar/(b² c), l=−n Rbar/(b c²).
Each base support tuple determines b,c uniquely by the lift-gradient congruences. (The stated constants C follow by substituting t: at R, kl=n² Ebar²/(bc)^3=−n² t³ Ebar^5; at E, kl=n² Rbar²/(bc)^3=n² t³ Rbar^5.) Thus the base support size is (p−1)²(p−2), and the full support has exactly p³ lifts per base tuple.

## 2. Off-base-shift overlap and normalized covariance

For a shift Δ∈Ω_p and a full additive modulation ξ in its dual modulus group, consider the raw sum
    C_p(Δ,ξ)=p^(-6) Σ_{v∈Ω_p} T_p(v+Δ) overline(T_p(v)) e(ξ·v),
where e(ξ·v) has the natural denominators p or p² in the respective coordinates. This normalization makes its unmodulated diagonal equal (p−1)²(p−2)/p³≈1, rather than normalizing by all p^7 tuples.

If ANY base shift modulo p is nonzero, then
    |C_p(Δ,ξ)|≪p^(-1)                                 (1)
uniformly in the modulation, by a support-only count. To prove this, write base shifts (n,t,k,l)→(n+x,t+y,k+u,l+v). On the intersection of the two supports, eliminate l=C n² t³/k:
    v k² + (C n² t³+u v−C (n+x)²(t+y)³) k
             +u C n² t³=0.
If u or v is nonzero, the polynomial is nonzero (leading or constant coefficient), so for each n,t at most two k; hence O(p²) base labels. If u=v=0 but x≠0, the constraint n² t³=(n+x)²(t+y)³ is a nonzero quadratic in n at each allowed t (its linear coefficient is −2x(t+y)³≠0), again O(p²) base labels. Finally if u=v=x=0 and y≠0, t³=(t+y)³ is a nonzero polynomial, with O(1) possible t; there are still O(p²) base labels. Drop any remaining unit mask only after this count. There are p³ high digit lifts and values bounded by 1, so normalization p^(-6) gives (1).

## 3. Fully base-zero shifts: exact lifted phases and signed correlation

Now all base shifts vanish. At the anchor p=R this means n→n+p x, k→k+p u, l→l+p v, with t unchanged. From the exact single-base lift evaluation of the Fourier coefficient, the shifted value divided by the unshifted value is exactly
    e_p(x Ebar/(bc)−u b−v c).                         (2)
Indeed the extra n lift multiplies the anchor leading inverse q phase by e_p(x Ebar qbar), lower p-modulus factors are unchanged, and the two Fourier high shifts contribute e_p(−u b−v c). Here b,c,n denote the same base tuple in §1.

At the other label p=E the fully base-zero shift is t→t+p y, k→k+p u,l→l+p v, n unchanged. The actual d quotient changes by y q Rbar mod p, so its local phase change is exactly
    e_p(−n Rbar² y−u b−v c).                          (3)
All base labels and unit masks are unchanged on these shifts. Equations (2)–(3) follow from the original exact local formulas; no arbitrary symmetry of phases is postulated.

These correlation ratios are independent of the three high digits of v. Therefore if the full additive modulation has nontrivial dependence on any high digit, its sum vanishes exactly. Otherwise it reduces to a base modulation
    e_p(ξ_n n+ξ_t t+ξ_k k+ξ_l l).
Using the base parameterization, the resulting covariance is p^(-3) times the sum over unit b,c,n with b+c≠0 of
    e_p(n A(b,c)+H/(bc)−u b−v c),                    (4)
where
    A(b,c)=ξ_n' − Obar [ξ_k/(b²c)+ξ_l/(bc²)],
and O denotes the other label (O=E at R, O=R at E).
The exact constants in the two cases are:
    anchor R:   ξ_n'=ξ_n,          H=x Ebar−ξ_t E;
    other E:    ξ_n'=ξ_n−Rbar² y,  H=ξ_t R.
Note the possible cancellations of a high-digit shift by a base modulation. A claim of literal-diagonal-only correlation would therefore be false.

If A(b,c) is not identically zero, its zero set on unit b,c has O(p) points: multiply by b² c² to get ξ_n' b² c²−Obar(ξ_k c+ξ_l b). If ξ_n'≠0, for each b it is a nonzero quadratic in c; otherwise it is nontrivial linear. Summing the n unit variable gives p−1 on this zero set and −1 elsewhere. Thus (4), after normalization, is O(p^(-1)), regardless of the other phase.

If A identically zero, which happens exactly when ξ_n'=ξ_k=ξ_l=0, n instead supplies p−1. The remaining complete b,c sum is
    Σ_{b,c units, b+c≠0} e_p(H/(bc)−u b−v c).
If (H,v)≠(0,0), then for each b, the c sum before excluding c=−b is a Kloosterman sum with coefficients H/b and −v (at least one nonzero). The standard prime-modulus bound is ≤2 sqrt(p); if one coefficient is zero the sum equals −1. Excluding c=−b adds at most one. Hence the two-dimensional sum is O(p^(3/2)), giving normalized covariance O(p^(-1/2)). If H=v=0 but u≠0, the sum is exactly (p−2) Σ_{b unit}e_p(−u b)=−(p−2), even smaller. Finally if H=u=v=0, the phase vanishes identically:
    C_p(Δ,ξ)=(p−1)²(p−2)/p³.                         (5)

Thus the exceptional fully-base-congruent covariance is exactly the enlarged degeneracy specified by
    ξ_n'=ξ_k=ξ_l=0,     H=u=v=0
(with full modulation already reduced to its base form). Every other fully-congruent combination has O(p^(-1/2)) normalized covariance, and those with nonzero n coefficient have O(p^(-1)).

## 4. Scope

This theorem concerns actual local Fourier coefficients of the primitive coprime prime-pair joint anchor, with the other-label integer fixed and the actual local s-unit mask. It applies at p where the prime label is distinct and n primitive, exactly the selected direct pair high branch after universal gcd clipping. It is a genuine signed high-digit parameter-shift/modulation correlation even though the local Fourier L¹ is sharp; in particular it does not replace the phase by an arbitrary unit phase on the support in §3. However there is NO claim for arbitrary variation of the other label, nonprime labels without the corresponding extension, or incomplete cross-prime CRT and shared-s coupling. Complete correlations at a single p have to be transferred to the actual n,t,k,l,a,b,c intervals and the retained shared inverse-square phase before giving a direct pair estimate. That transfer remains open.

Independent audit requested of the exact high-digit ratios, constants, support count and the enlarged degeneracy (5).


Independent internal mathematical examination completed, stated local scope FULL PASS. No full coupled signed estimate or endpoint proof; external human review pending.
