# Signed reciprocal-third Poisson alternative from the mixed transfer

Internal conditional reduction, 31 December 2026. This is an alternative to the positive near-Korselt count in the reviewed direct mixed transfer. It does not prove the required signed moment. It keeps the genuine smooth k weights and the Fejér endpoint blocks.

## 1. Starting carrier and negligible simplification

Use the direct joint stationary expansion of the companion note, with the notation therein. Write dual (a,b,c)=(a_d,b_d,c_d), P=abc, Q=ab+bc+ca, S=a+b+c, w=n'/k, n'=k m1-ell. The stationary carrier is
 Δ'=(1+ε0)Δ0-S/(k w P),
 ε0=1/(k b c φ0), Δ0=1/w-Q/P.
Put
 Δ''=Δ0-S/(k w P)=(kP-S-n'Q)/(n'P)=(k-k0)/n',
 k0=(n'Q+S)/P.
The last equality is exact. On the stationary supports, k0≈K and n'≈KA. At the balanced and neighboring boxes ε0≪λ²/(K A²) and H² times ε0 times the correction scale is ≪λ³ N/(K² A³), a negative fixed power.

Replacing Δ' by Δ'' throughout the signed integral is negligible, even before any sought near-count estimate. To justify, use
 e(ΩΔ')-e(ΩΔ'')=2πi Ω(Δ'-Δ'')∫_0^1 e(Ω(Δ''+v(Δ'-Δ'')))dv.
On a shell b H²|Δ'|≈W, with b the Fejér endpoint block parameter, the intermediate frequency is comparable to Δ' up to a negligible baseline H^-2. Thus the ordinary integration by parts estimate holds for this expression with an additional factor
 H²|Δ'-Δ''|≪(λ²/(K A²)) (W/b+J0/B).
The trivial bound on labels in such a shell is M(W/b)≪(A³/λ²)(1+W/(b J0)), because n' lies in an interval of that integer length per (a,b,c,k), and the weighted k sum is bounded. Multiply by the b² radial-kernel weight, sum dyadic b,W with rapid W decay and by the prefactor N/J. This costs at most a fixed logarithmic factor times
 A (J0/J)(1+J0/B),
which is negligible on the hard boxes. This replacement is solely a simplification of a tiny evaluated correction error; no near-count bound is used.

## 2. Poisson in the k variable with dynamic smooth weights

After the four B-process amplitudes have been extracted, the leading mixed integral has common prefactor
 N^(1/2)/(J A).
For fixed (a,b,c,n') its k and omega sum is of the form
 sum_{k∼K} ∫ (1/k) A_b(omega,k,a,b,c,n') e(Ω(k-k0)/n') d omega,
where A_b is a finite sum of smooth stationary coefficients with O(b) derivative bounds at scale bH in omega and bK in k, and on the endpoint b-block the support is where j0=Ω k/n'^2 lies in a dyadic window of width bJ. Away from the endpoint b=1. This smooth dependence follows directly from the stationary evaluation: w=n'/k is smooth in positive continuous k; the additive twist ell/k has no remaining separate cutoff except its exact parametrization by n', and the original j weight is read at the saddle. Higher stationary terms have the same supports and smaller seminorms.

We additionally use a smooth dyadic partition of the k range. If k has a genuine hard outer endpoint, partition its integer distance to that endpoint in positive dyadic blocks of lengths L_k≥1; the derivative scale is then the smaller of bK and L_k, with no claim that the hard indicator itself is differentiable. One can isolate finitely many exact endpoint integers in blocks of width one. Let d_k=min(bK,L_k) (and L_k=K in ordinary smooth k blocks).

Change variable ξ=Ω/n'=omega²/(4n'), so Tξ:=H²/(KA)≈A N/K≈A J0, ξ≈Tξ and d omega/dξ≈H/Tξ. Define W_b(k,ξ) to include the factor 1/k, stationary coefficient, k block cutoff, and Jacobian. It is compactly supported and has derivative bounds
 |∂_k^i ∂_ξ^j W_b|≪(H/Tξ)(b/K) d_k^(-i) (b Tξ)^(-j),
for every fixed pair of orders, with k-support length O(d_k). This includes the narrow Fejér cutoff because j0=ξ k/n'.

Poisson summation in the integer k labels gives exactly
 sum_k ∫ W_b(k,ξ)e(ξ(k-k0))dξ
  = sum_{h∈Z}∫ Ŵ_b(h-ξ,ξ)e(-ξ k0)dξ,
where the hat is the Fourier transform in k. Set ν=ξ-h. The h-term becomes
 e(-h k0) ∫ Ŵ_b(-ν,h+ν)e(-ν k0)dν.
Taylor expand the second argument around h to fixed order L. Fourier inversion evaluates each Taylor coefficient:
 ∫ ν^j (∂_ξ^j Ŵ_b)(-ν,h)e(-ν k0)dν
  =(-1)^j(2πi)^(-j) (∂_k^j ∂_ξ^j W_b)(k0,h).
Thus the exact same phase e(-h k0) appears in every retained term, with leading coefficient W_b(k0,h); the others have a fixed inverse-power gain in d_k b Tξ.

For completeness, the Taylor remainder follows from the displayed derivative bounds and repeated integration by parts in k:
 |(∂_ξ^L Ŵ_b)(-ν,ξ)|≪(H/Tξ)(b/K) d_k (b Tξ)^(-L)(1+d_k|ν|)^(-D)
for fixed sufficiently large D. Integrating |ν|^L times this bound gives O((H/Tξ)(b/K)(d_k b Tξ)^(-L)). Remote h labels have arbitrarily decaying tails from the same estimate, since the ξ-support has scale Tξ and d_k Tξ grows by a fixed power. In the hard endpoint blocks b≥1/J and L_k≥1, so d_k b Tξ is bounded below by the smaller of b² K Tξ and b Tξ. If b<1 then J0≈J, and these lower bounds are at least fixed powers of T: b² K Tξ≥K A/J≈T^(1-δ/6), b Tξ≥A. On b=1 the bound is easier. Choose L sufficiently large and then δ sufficiently small in the preceding stationary expansion; the total Taylor remainder over all polynomial-height labels is negligible. This is why freezing k0 without a derivative check is unnecessary.

## 3. Exact resulting signed estimate

The phase e(-h k0) is
 e(-h n' Q/P-h S/P)
 = e(-h n'(1/a+1/b+1/c)) e(-h(1/(ab)+1/(ac)+1/(bc))).
The smooth coefficients are evaluated jointly at (k0,h) with the explicitly described endpoint supports. Multiply the leading coefficient scale (H/Tξ)/K by the earlier common prefactor N^(1/2)/(J A). Since Tξ=A N/K, the result is exactly
 1/(J A).
Consequently the entire retained contribution is a finite sum of expressions of the form
 (1/(J A)) sum_{a∼A,b,c∼A/λ,n'∼KA,h∼A N/K}
    V_b(a,b,c,n',h)
    e(-h n'(1/a+1/b+1/c)-h S/P),
with dyadic k-endpoint labels if needed. Here V_b is a normalized smooth weight of size O(b), evaluated at k0, with the preceding derivative bounds inherited from W_b; its j-support is the actual condition h k0/n' in the Fejér block. It is not an arbitrary bounded coefficient and must not be replaced by its absolute value. Subsequent stationary terms have smaller seminorms. This identity proves a second conditional way to bound the signed cone.

At balanced b=1 on ordinary smooth k-blocks of width comparable to K (not narrow hard k-endpoint blocks), all normalized supports and V_b seminorms are bounded, and h S/P≈1. Standard smooth Fourier separation in the five normalized variables can therefore put the last phase into the smooth weight and reduce to the signed divisor-weighted third reciprocal moment
 sum_{h∼A²,n'∼KA} S_1(h n') S_2(h n') S_3(h n'),
where S_i(t)=sum_{a∼A} V_i(a/A)e(-t/a).
The required bound (up to fixed seminorm factors and X^epsilon) is A^4 K, yielding (JA)^(-1) A^4 K=T^7 at J≈A. In narrow Fejér or hard k-endpoint blocks and the anisotropic adjacent ray, the exact joint weight and h S/P phase should instead be kept unless a uniform estimate explicitly absorbs their variation. The derived identity does not establish a uniform signed bound for those weights.

## 4. Pairwise-coprime CRT subchart and why existing odd-moment theorem is insufficient

When a,b,c are pairwise coprime, gcd(Q,P)=1. For any smooth rectangle in h,n' with scales H1≈A²,H2≈KA at the balanced point, two-dimensional Poisson modulo P gives the exact identity
 sum_{h,n'} W(h/H1,n'/H2)e(Q h n'/P)
  = (H1 H2/P) sum_{u,v∈Z} Ŵ(H1 u/P,H2 v/P)e(-Qbar u v/P).
This follows by completing the finite bilinear sum:
 sum_{h,n' mod P} e((Q h n'+u h+v n')/P)=P e(-Qbar uv/P).
The dual ranges are u≈P/H1≈A and v≈P/H2≈A²/K. Moreover the additive CRT decomposition is
 Qbar/P ≡ (bc)^(-2)/a+(ac)^(-2)/b+(ab)^(-2)/c mod 1,
since Q≡bc mod a, and the additive CRT coefficient for the residue modulo a is another inverse of bc. Thus the balanced signed target leads to a triple inverse-square bilinear sum; the generic small-gcd obstruction is not removed.

The primary paper Bloom–Kuperberg, Odd moments and adding fractions (PLMS 2025, doi:10.1112/plms.70068; arXiv:2312.09021), Theorems 3–4, concerns exact integer sums of an odd number of reduced fractions and complete-period odd moments of residue counts. Our finite sum has divisor weights t=h n' and all three reciprocal frequencies positive, of size 1/A; their sum is bounded away from zero and every integer. A truly smooth unweighted t summation would cancel by geometric summation/Poisson. The actual restricted divisor weights are essential, and the exact zero-sum counting theorem does not control their signed Fourier coefficients in this range. The complete CRT chart above reconnects this difficulty to inverse-square reciprocity rather than supplying a new estimate.

No bound of strength A^4 K for the signed divisor-weighted third moment has been established. This is an exact alternative conditional target, not a proof of the endpoint.


Independent mathematical audit: PASS for the joint smooth k Poisson/Fourier inversion, shell error and endpoint scales, with the stated smooth-block qualification. No signed third-moment estimate is asserted. External human peer review pending.
