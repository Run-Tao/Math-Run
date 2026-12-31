# High-frequency fourth moment improvement for the signed harmonic cone

Research proof-development note, 31 December 2026. Independent mathematical AI audit and root verification: PASS; external human peer review pending. It proves a stronger analytic bound for the entire dual near-cone than the direct unsigned Robert–Sargos bound, but still falls short of the local endpoint. The phase and amplitude separation, reciprocal B-process estimate, and scale calculation were independently verified. The remaining obstacle is the one divisor-weighted root sum n=jk.

## 1. An ordinary smooth square-root fourth moment at high frequency

Let R≥2, H≥1 with H/√R≫1 and H≤c R^(3/2) (fixed constants harmless). Let V be smooth of compact support in a fixed positive dyadic interval. Define
    S_R(ω)=sum_{u∈Z} V(u/R)e(ω√u),
and take ω in a fixed positive dyadic interval of scale H. Then
    int_{ω≈H} |S_R(ω)|^4 dω ≪ε X^ε H R².
Here parameters have polynomial height in X, and the constant depends polynomially on a fixed finite number of smooth seminorms of V. In particular a modulation e(l u/R) costs only a fixed power of 1+|l|.

Proof: Poisson in u gives integrals in y=u/R of phase ω√R √y−m R y. The large parameter is Λ=H√R. Nonstationary frequencies outside m≈H/√R are negligible by repeated integration by parts, uniformly including smooth near-support boundary. Put D0=H/√R. For relevant m, stationary point y0=ω²/(4m² R), phase value ω²/(4m), negative Hessian, and amplitude R Λ^(-1/2)≈R^(3/4)H^(-1/2). The uniform one-dimensional stationary phase expansion with one correction in the remainder yields
    S_R(ω)=e^(−iπ/4) R^(3/4)H^(-1/2)
        sum_{m≈D0} A(ω/H,m/D0)e(ω²/(4m)) + E(ω),
where A is smooth in its two normalized arguments with fixed-order seminorms bounded in terms of those of V, and the total leading-form error is
    E≪ R Λ^(-3/2) D0 + negligible tails ≪H^(-1/2)R^(-1/4).
Compactly supported V allows smooth zero extension when a stationary point leaves the support. This is the same standard parameter-dependent stationary phase formula as in the signed cone reduction, now in one dimension.

Use a nonnegative smooth majorant of the ω interval and expand the fourth power. For m_i≈D0, the frequency difference is Δrec=1/m1+1/m2−1/m3−1/m4. Since ω≈H>0, integration by parts gives
    |int smooth_weight e(ω² Δrec/4)dω| ≪_D H(1+H²|Δrec|)^(-D).
The Robert–Sargos four-monomial spacing theorem applies to the fixed power α=−1 (Robert and Sargos, Three-dimensional exponential sums with monomials, J. reine angew. Math. 591 (2006), 1–20, Theorem 2; primary PDF https://perso.univ-st-etienne.fr/rool6510/robert-2006-crelle.pdf). For |Δrec|≤W/H² the count is
    ≪ε X^ε (D0²+W D0^5/H²).
Indeed the normalized width in their theorem is W D0/H². Dyadic W shells are absorbed by the Schwartz decay. Since D0³/H²=H/R^(3/2)≪1, the count after weighting is ≪ε X^ε D0². Multiplying by the fourth power of the stationary amplitude and H gives
    X^ε (R³/H²) H D0² = X^ε H R².
The leading-form error has negligible fourth moment. All constants are polynomial in some finite seminorms; no derivative of an arithmetic coefficient is taken.

## 2. Exact separation of the near-cone weight

Use the leading sum from the independently reviewed signed harmonic cone:
    (2/J) sum_{k≈K,1≤j<J} (1−j/J) Re[-i sum_{r,s,t} C_n(s,t)
       int x W(x/A,xy*/B,xz*/C)e(x ξ−j ψ*/x)dx],
where n=jk, n,r≈N, s,t≈S=Nλ², λ=A/B≈A/C, and C_n≈(Nλ³)^(-1). Split j dyadically, writing j≈J0, thus N≈J0K, and use smooth dyadic cutoffs in n and the other bounded frequencies. Hard endpoints in j,k and the Fejér weights can remain in the divisor-weighted n coefficient; their absolute values are ≤1. The smooth stationary-support cutoffs in s,t can be chosen to be one throughout the actual support of W evaluated at the stationary point. All normalized gradients/cutoffs are as in the signed reduction.

Put L=√n−√r−√s−√t and ξ=2√r L+L² exactly, and H=A√N. We may replace ξ by 2√r L for this bound, keeping the correction jψ*/x *exactly*. To justify: on the near shell |ξ|≤T^ε(1+j/B)/A, |L|≪T^ε(1+j/B)/(A√N), so the phase error |x L²|≪T^(2ε)(1+j/B)²/(AN). For sufficiently small δ, this is tiny. Since the shell width in ξ is o(1), r is unique up to O(1) per n,s,t; the total number of near-shell quartets is ≤X^ε N³, even after divisor-many factorizations n=jk. The resulting total error is
    ≪ε X^ε [A²/(J N λ³)] N³ (1+j/B)²/(AN)
    = X^ε [A N/(J λ³)] (1+j/B)²,
at most T^(4+O(δ)+ε) at the adjacent top, negligible. The harmless T^(2ε) factor is absorbed into X^ε. Outside the near shell and within r≈N, both ξ and 2√r L are comparable to √N L, since √n−√s−√t≈√N is positive. Radial integration by parts for both kernels gives arbitrary decay in A|ξ|/(1+j/B); choose sufficiently many derivatives to dominate polynomial counts and make both omitted tails negligible. Outside r≈N, the original kernel is already negligible. Smooth partition of unity in r at scale N can therefore be inserted without introducing a sharp cutoff.

Change variable ω=2√r x in the linearized leading integral. The new phase is exactly e(ω L). Its remaining amplitude is
    (ω/(4 r J)) C_n(s,t)
      W(ω/(2A√r), ω y*/(2B√r), ω z*/(2C√r))
      e(−2j√r ψ*/ω),
apart from the constant 2 and Fejér weight. The amplitude size is O(A/(J N^(3/2) λ³)), and ω≈H. Normalize its six variables
    ω/H, j/J0, k/K, r/N, s/S, t/S.
On their fixed compact support, n/N≈(j/J0)(k/K), u=√(s/n)≈λ, v=√(t/n)≈λ, φ*=1−u−v≈1; y*=φ*/u and z*=φ*/v. Thus all normalized derivatives of the W arguments and of the prefactor after extracting A/(J N^(3/2) λ³) are O(1). All normalized derivatives of the correction phase −2j√r ψ*/ω are O(1+j/B), because ψ*=u+v+uv/φ*=O(λ) with the same derivative bounds. The correction is retained, not linearized. Fixed dyadic cutoff derivatives are also uniform.

Multiply by smooth cutoffs equal to one on the supports and extend the normalized amplitude periodically on a larger fixed torus. Its Fourier series separates all six variables. For any fixed P the sum of absolute Fourier coefficients times (1+|frequency|)^P is ≪(1+J0/B)^C for a fixed C depending on P; integrate by parts with sufficiently many normalized derivatives. Separate compact smooth cutoffs in each variable can be placed outside the Fourier series. This also controls the finite seminorm costs of root weights modulated by the Fourier frequencies in Section 1. The frequency modulation in ω has absolute value one; keep the ω integral over a fixed dyadic interval. The j,k modulations and their original endpoints/Fejér weights produce coefficients c_n with |c_n|≪τ(n). They are independent of ω once the Fourier term is selected. Thus each term is bounded by the absolute integral of a product of four separated root sums:
    A/(J N^(3/2) λ³) int_{ω≈H} |S_weighted,n(ω) S_r(ω) S_s(ω) S_t(ω)| dω,
with a common total Fourier coefficient/seminorm cost ≪T^(Cδ).

## 3. Hölder with three improved fourth moments

For the weighted sum in n, use the raw Robert–Sargos root spacing estimate with coefficients bounded by τ(n), which gives
    int |S_weighted,n|^4 ≪ε X^ε (H N²+N^(7/2)).
Indeed smooth majorization of the ω interval and four-root spacing at tolerance 1/H give this after dyadic tails. This estimate does not assume cancellation in the divisor coefficients.

For the three ordinary smooth factors, Section 1 gives their fourth moments H N², H S², H S², respectively. The hypotheses H≪R^(3/2) for R=N and R=S=Nλ² hold throughout the upper dyadic region N≥T^(7/2) for sufficiently small fixed δ, since A≤Nλ³ there. Also H/√R≫1. For smaller N the predecessor raw unsigned spacing bound suffices for the partial 29/4 result below (its bound is at most T^(7+O(δ)) in that range).

Hölder therefore gives
    int |S_weighted,n S_r S_s S_t| ≪ε X^ε H N S (1+N/A)^(1/4).
Multiplication by the extracted amplitude (and the controlled Fourier cost) yields
    ≪ε X^ε T^(Cδ) [A² N/(J λ)] (1+N/A)^(1/4).
At the adjacent top, A=T^(3−δ), J=T^(3+δ/2), λ≈T^(−δ), N≤JK≈T^(4+11δ/6). The power is at most
    29/4 + (25/24+C)δ
in T, compared with the raw unsigned T^(8+O(δ)) bound. All errors in Section 2 and the predecessor stationary reduction are below T^7 for sufficiently small δ, and dyadic summation costs only X^ε. The estimate improves the original dual bound by a fixed positive power but is NOT the sought T^7 endpoint.

The three ordinary root fourth moments are exactly at the diagonal scale; the full remaining quarter-power loss here comes from the divisor-weighted root moment and from the small δ/weight overhead. A diagonal high-frequency fourth moment for the actual n=jk sum (with smooth bounded modulations) would at δ=0 give the endpoint-sized T^7 bound, but this replacement and a uniform gap-adaptive saving are not proved. One must not apply the ordinary smooth Poisson argument to arbitrary divisor coefficients.

## 4. Weighted obstacle and scope

If one Poisson-transforms in j keeping k fixed, the dual phase is ω² k/(4m), m≈A k. The resulting rational k/m spacings are not the single reciprocal spacing of Section 1; absolute four-term spacing is too large (even the pointwise k-bound has an extra factor). A second Poisson in k returns a product-near-ω²/4 divisor problem with short window of order A, around ω²≈A²N. At the endpoint scales this is a window of relative exponent 3/10 in a large restricted divisor problem; the standard full-divisor fourth short-difference estimate at exponent at least 3/8 (Ivić, arXiv:0707.1756) neither reaches this window nor automatically applies to the restricted factor rectangles. This is a possible analytic target, not a proved bound or a license to substitute unrestricted divisor weights.

No global C3 exponent improvement follows from this note alone. Its point is a rigorously smoother high-frequency unweighted moment and an exact partial transfer retaining all correction and divisor weights. The generic independent-squareclass signed near-cone problem remains open.

## Dyadic frequency consequence

At the balanced scale δ=0, with n≈T^ν and ν≥3, the new bound in Section 3 is O_ε(T^(9/4+5ν/4+ε)). Thus dyadic ranges up to ν=19/5 are endpoint-sized, improving the direct unsigned comparison threshold ν=7/2. Adjacent rays with ν≤19/5−η have strict power margin for sufficiently small δ relative to fixed η. Smaller ν are covered by the earlier unsigned estimate. The highest n-ranges remain open. This conclusion is restricted to the harmonic route and is not a new global C3 exponent.
