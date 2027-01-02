# Averaging the actual double-difference over the sheared harmonic lattice

January 2, 2027. New signed refinement of the independently reviewed c-only two-shift module for the clamped single-row square projection. It uses joint j,ν averaging of the FINAL double correlation before absolute values, retaining the actual correlated weight and composite physical labels. It obtains cap attenuation Z^−1 rather than Z^−3/4, still far above the required actual row target Z33. No global exponent or estimate of the generic remaining mean is claimed.

## 1. Exact input and smooth sheared frequency coordinates

Use the actual checked c-only clamped shear/reciprocity note. Physical a~A,b~B,c~C positive pairwise coprime, q=bc, M~AK, U0=AM/B, fixed a,b and signed harmonic j,ν. At maximal-G cap X=Z99, (A,B,C,M,K,U0)=(Z13,Z15,Z17,Z18,Z5,Z16). Let J=BC/U0=Z16, N=C/K=Z12, σ=a/b. The principal Fourier weight, divided by its scalar KU0 and scaled by the fixed dyadic modulus B C², is smooth in
   x=j/J, z=(ν−σ j)/N,
including the actual reciprocal real correction and the c-cutoff. In detail its Fourier arguments up to the convention sign are
   ξ=K[a j/(bc)+(a−c)ν/c²], η=U0[j/(bc)+ν/c²].
Substitute j=Jx, ν=σ Jx+Nz. The coefficient of x in ξ is K a σ J/c²=O(B/C) on occupied physical c≍C, coefficient of z ≍−1. The coefficient of x in η is U0 J/(bc)+U0 σ J/c²≍1, coefficient of z=U0 N/c²≪1. Thus this linear map (x,z)→(ξ,η) and its inverse have uniformly bounded fixed-order coefficients throughout all occupied c dyads. The compact original k,u,m symbol W_α has Schwartz transform uniformly in α as in the preceding note. Consequently the actual weight is uniformly Schwartz in (x,z), with fixed-order normalized derivatives and weighted bounds, and the tiny reciprocal real phase has bounded normalized derivatives there. All c derivatives at scale C are also controlled as already proved.

To conform to the finite physical harmonic representatives, insert positive smooth auxiliary cutoffs in |x|,|z|≤X^η, equal one on slightly smaller expanding central ranges. Schwartz tails are polynomially negligible for arbitrarily small fixed η>0 after increasing derivative/decay orders; the resulting |j|≪X^η J, |ν|≪X^η(N+σ J)≪C keeps all actual centered representatives valid. The number of padded grid points is O(X^ε JN). We may extend this compactly supported smooth function by zero to the entire integer (j,ν) plane; when comparing different c in one dyad this uses the SAME sheared coordinates and cutoffs. No sharp c-dependent frequency cutoff occurs. The physical unit masks are kept separately as functions of c and its actual shifts.

The exactly reciprocated non-real c phase is f_a(c) f_b(c), with
 f_a(c)=e_(a²)(A_a overline(c+a)), f_b(c)=e_(b²)(A_b overline(c+b)),
 A_a=ν+a(ν−j)bbar_a mod a², A_b=(ν−j)+bν abar_b mod b².
Each factor is zero on nonunits of its own modulus. Let S(j,ν) be its genuine length-C sum with the normalized weight above. It is enough to bound Σ_{j,ν}|S(j,ν)| before scaling back by KU0/(B C²), and then summing actual a,b. Do not assert the original unfolded full-c sum is periodic modulo ab.

## 2. Preserve the last signed correlation in the fourth-moment inequality

Choose H_b~C/b, H_a~C/a, positive integers with small fixed shift-range products. Use ordinary finite shift averaging, extending the compact c-weights by zero. At each fixed j,ν the first inequality, retaining its signed real part, is
 |S|²≪ C²/H_b+(C/H_b) Re Σ_{1≤h<H_b}(1−h/H_b) S_h .
Here S_h is the actual c correlation shifted by hb. It follows by squaring the exact average of H_b shifts and Cauchy over the length-O(C) support. Thus by Cauchy over h and squaring an upper bound,
 |S|⁴≪ C⁴/H_b²+(C²/H_b) Σ_{1≤h<H_b}|S_h|².
For each h use the same exact shift inequality on S_h with shifts ka. Keep the signed real part of the FINAL correlation T_{h,k}, with weights ≤1 depending only on k/H_a, rather than replacing it by absolute values at each j,ν. This gives
 Σ_{j,ν}|S|⁴
 ≪ X^ε JN C⁴ (H_b^−2+H_a^−1)
    + (C³/(H_b H_a)) Re Σ_{h,k} θ_k Σ_{j,ν} T_{h,k}(j,ν),      (2)
where 1≤h<H_b,1≤k<H_a, 0≤θ_k≤O(1) are the deterministic counting weights from the shift formula. The first terms use only the padded number of harmonic labels (outside it S=0). The signed term in (2) can now be bounded by the absolute value of its inner j,ν SUM. Taking that absolute value AFTER the harmonic sum is essential; bounding the individual T would return the earlier result. All product correlation weights remain uniformly Schwartz in x,z, with dyadic compact c support and uniform derivatives, since all c shifts are O(C) and the shifted occupied arguments are still c≍C. The actual unit masks at c,c+hb modulo a and c,c+ka modulo b do not depend on j,ν.

The checked two-shift identity reduces the final non-weight part exactly to
 e_a(−k ν[(c+hb)bar²−cbar²]) e_b(−h(ν−j)[(c+ka)bar²−cbar²])
 = e(j Y/b −ν (X/a+Y/b)),                                (3)
where X=k[(c+hb)bar²−cbar²] mod a, Y=h[(c+ka)bar²−cbar²] mod b.
The A_a,A_b first-digit terms vanish modulo a,b respectively. X,Y are now residues determined solely by a,b,c,h,k. No unit assumption on ν,ν−j is used. In particular their gcds will not need averaging separately in this improved fourth moment.

## 3. Joint sheared Poisson selects two short actual low residues

For fixed a,b,c,h,k let W(x,z) be the corresponding normalized smooth correlation weight (including the real correction and cutoffs), and let α=Y/b, β=X/a+Y/b as real representatives. Exact ordinary 2D Poisson gives
 Σ_{j,ν} W(j/J,(ν−σ j)/N)e(jα−νβ)
 = JN Σ_{ℓ_j,ℓ_ν∈Z}
       Ŵ(J[ℓ_j−α+σ(ℓ_ν+β)], N[ℓ_ν+β]).
The determinant of the linear coordinate change is JN. Uniform Schwartz bounds imply arbitrary polynomially small error away from the simultaneous selectors
 |ℓ_ν+β|≪X^η/N,
 |ℓ_j−α+σ(ℓ_ν+β)|≪X^η/J.
There is at most one relevant integer of each type at sufficiently large cap; tails outside these selectors are summably negligible against the fixed polynomial population by choosing fixed derivative orders large. The actual values of X,Y on the residues may be centered without changing the conclusion. On a selected term the two selectors force
 |Y|_b≪X^η (b/J+a/N),
 |X|_a≪X^η (a/N+a/J+a²/(bN)).
Here |.|_m means least absolute residue. This follows first by solving for Y/b mod one and then X/a mod one; all arithmetic factors are positive real a,b and 0<σ=a/b≤1. At cap J=Z16,N=Z12,a~Z13,b~Z15, both widths are O(X^η Z), giving at most X^ε Z² pairs of actual low residues X,Y. This short residue statement depends on the actual shear and both frequency sums; it is not an independent cutoff imposed on the original c sum.

## 4. Positive count of the selected final residues over c

For fixed h,k,a,b and a pair X,Y satisfying these short residue ranges, the exact equations in (3) are rational congruences in c modulo a,b. For a prime p of exponent exactly one in a, with p∤hk, clear the two unit denominators in X=k[(c+hb)^−2−c^−2]. The polynomial is of degree at most 4, nonzero because hb and k are units (its constant term is nonzero). Thus at most four residues c mod p, including any twist or X value; p=2 may have empty domain and is harmless. Same for p|b of exponent one. If p|hk take all p residues trivially. At repeated prime powers take all p^e residues. CRT, using (a,b)=1, gives at most
 X^ε P_pow gcd(hk,a_sf b_sf)
classes modulo ab, where a_sf,b_sf contain the exact exponent-one primes and P_pow=a_pow b_pow are the complementary powerful parts. This is a simple positive root bound, not a complete character-sum estimate, and includes all composite labels. Since C≪ab at cap, at most O(1) actual c per class. Thus for each h,k the actual number of c satisfying the joint selectors is
 ≪ X^ε Z² P_pow gcd(hk,a_sf b_sf).
For each such c the Poisson weight is O(X^ε JN), and the rest negligible. The outer sign/phase of W does not matter now because the actual double harmonic cancellation has already been used. Consequently
 |Σ_{j,ν} T_{h,k}(j,ν)|
 ≪ X^ε JN Z² P_pow gcd(hk,a_sf b_sf).
The nonzero shift gcd averages cost only X^ε: for m_sf=a_sf b_sf,
 gcd(hk,m_sf)≤gcd(h,m_sf)gcd(k,m_sf),
 H^−1 Σ_{1≤h≤H} gcd(h,m_sf) ≤ Σ_{d|m_sf}φ(d)/d ≪X^ε,
with no zero-shift +1. Therefore (2) gives
 Σ_{j,ν}|S|⁴
 ≪ X^ε JN C⁴ [H_b^−2+H_a^−1+ Z² P_pow/C].                (4)

Hölder over the total padded harmonic grid now yields
 Σ_{j,ν}|S|
 ≪ X^ε JN C [H_b^−1/2+H_a^−1/4+(Z² P_pow/C)^(1/4)].
Only after this actual signed joint frequency average take triangle over physical a,b. Powerful-factor moment ∑_{a~A} a_pow^(1/4)≪A follows from the divisor majorant A Σ_{d powerful} d^−3/4 and O(Y^1/2) powerful numbers up to Y; similarly b. This average may enlarge the coprime (a,b) subset positively, only AFTER the per-a,b signed bound.

## 5. Benchmark and no extrapolation

Restore KU0/(B C²), label count A B, JN=(BC/U0)(C/K), and C. Their product is ABC=Z45. At cap H_b≈Z2,H_a≈Z4, so the first two terms of (4) after fourth root each equal Z^-1. The last term averages to (Z²/C)^(1/4)=Z^-15/4. Thus total bound ≪X^ε Z44, a strict further attenuation versus the earlier c-only triangle Z44.25, now using actual signed joint averaging in j,ν at the final double difference. The shift-diagonal terms are the remaining limitation of this exact calculation, not a claim of a general method barrier. This is still far above the independently known actual bound Z33 at the cap: no global exponent, no generic mixed pair closure, and no neighboring-box transfer. In other boxes use literal residue-band sizes 1+b/J+a/N and 1+a/N+a/J and check all chart/shift/powerful margins. The gain is not from treating the two frequency selectors as independent probabilities in the original sum; they arise by TRUE Fourier cancellation in the final signed correlation with smooth actual shear.

Independent mathematical AI cross-check passed the stated scope.

Independent mathematical AI review passed this joint frequency averaged double-difference estimate; no target-level aggregate or human peer review claimed.
