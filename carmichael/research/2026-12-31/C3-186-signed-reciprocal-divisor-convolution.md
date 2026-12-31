# Full-carrier fourth moment: signed obstruction and short-divisor convolution

Research analytic note, December 31, 2026. Independent AI-assisted mathematical audit and root verification: PASS; external human peer review pending. This records an exact obstruction to unsigned or arbitrary-coefficient full fourth-moment arguments, and an exact signed reformulation for the actual genuinely smooth rational-twist coefficients. The required fourth moment of the resulting divisor convolution remains open; no endpoint is claimed.

Let A,K≥2, N≈A K, L=A²N. At the balanced harmonic scales of C3-177, A=T³,K=T,N=T⁴,L=T¹⁰. The dual reciprocal sum is over f_{m,θ}=1/(m−θ) with m≈A, reduced θ=a/d in [0,1), d≤K (or a fixed multiple), weight |b_{m,θ}|≪1/d. The desired normalized full fourth moment on a high interval Ω≈L is of order A² X^ε.

## 1. Absolute near-collision energy and arbitrary smooth weights cannot suffice

Take the complete positive weights w_{m,θ}=1/d. Their total is ≍A K, using the elementary estimate Σ_{d≤K} φ(d)/d≈constant·K. Pair sum frequencies f_1+f_2 lie in an interval of length O(1/A). Partition this interval into O(A N) bins of length 1/L. If W_i is the positive ordered-pair weight in bin i, pair sums in the same bin differ by at most 1/L, and Cauchy gives weighted near-collision mass
    Σ_i W_i² ≳ (A K)^4/(A N)=A³ K⁴/N.
At the balanced scales K⁴=N this is A³, a factor A above the desired diagonal A². Thus a fourth-moment proof that simply takes absolute values of all near relations cannot give the target for this full frequency set. This does not conflict with the exact zero-difference energy A² proved by the companion note.

Even on a high interval Ω≈L, a diagonal theorem uniform over arbitrary smooth coefficient phases is false. Choose Ω_0 in the interior and constant-in-Ω coefficients
    b_{m,θ}=d^−1 e(−Ω_0 f_{m,θ}).
At Ω_0 all terms align. Since frequencies have width O(1/A), on |Ω−Ω_0|≤c A for a sufficiently small absolute c their relative phases remain in a fixed short arc, and the absolute sum is ≫A K. Hence
    L^−1 ∫_{Ω≈L}|S(Ω)|⁴ dΩ ≳ L^−1 A (A K)^4=A³ K⁴/N.
Every normalized Ω derivative of these constant coefficients is zero; they satisfy any smooth seminorm bound of the form used in the inner Farey lemma. Therefore smoothness alone cannot bound the full carrier. This is an explicit countermodel only to the arbitrary-phase analytic relaxation, not to the actual divisor-twist coefficient family.

Similarly, a short packet of H_0 consecutive m-values has total positive weight ≍H_0 K and frequency rescaled by A² of width O(H_0). At resolution 1/N its positive pair near-energy is ≥H_0³ K⁴/N, exceeding H_0² at balance when H_0 grows. Taylor expansion to a quadratic packet does not change this density obstruction.

## 2. Actual smooth rational-twist sum and exact Poisson reindexing

In the genuinely smooth B-process coefficient family, before combining reduced fractions use the unreduced k~K, ℓ mod k. Writing q=m k−ℓ, one has q~A k~N and f=k/q. The coefficient is k^−1 times a smooth amplitude depending on k/K, q/N and Ω/L (stationary index Ω k²/q², cutoffs, and bounded smooth modulations). Thus consider the precise class
    S(Ω)=Σ_{q~N} Σ_{k∈Z} k^−1 b(k/K,q/N,Ω/L) e(Ω k/q),
where b is smooth, compactly supported in a fixed positive k/K interval bounded away from zero, and a fixed positive q/N interval, with uniformly bounded normalized derivatives in all variables used. Unreduced k,q are allowed here; the coefficient summation over multiples of d precisely produces the earlier reduced-fraction weights. The identity below requires smooth k cutoffs; hard endpoints require the separately acknowledged smoothing/boundary work. No arbitrary phases of the preceding countermodel are introduced.

For fixed q,Ω put f_{q,Ω}(t)=b(t,q/N,Ω/L)/t, smooth compact support away from t=0, and use Fourier convention \hat f(ξ)=∫ f(t)e(−ξt)dt. Poisson summation in k gives exactly
    (1/K) Σ_k f_{q,Ω}(k/K)e(Ω k/q)
      =Σ_{j∈Z} \hat f_{q,Ω}(K(j−Ω/q)).
Write Ω=ℓ+u, ℓ integer and u∈[0,1). Reindex each j by r=ℓ−j q, so q|ℓ−r. As N=A K (replace approximate scale by the corresponding harmless fixed factor), this gives the exact signed convolution
    S(ℓ+u)=Σ_{r∈Z} Σ_{q|ℓ−r, q~N}
             Ψ((r+u)/A,q/N,Ω/L),
where Ψ(s,Q,U)=\hat f_{Q,U}(−s/Q). Uniform smoothness gives Schwartz decay in s, so the range |r|≲A X^ε may be retained with arbitrary inverse-polynomial tail error by choosing enough derivatives (q~N and for fixed q the r's are separated by q). Its s-Fourier transform is Q f_{Q,U}(Q ξ), supported in a fixed positive frequency interval bounded away from zero. Thus Ψ has zero integral and all polynomial moments zero. This is an exact arithmetic oscillatory kernel, not positive divisor counting.

In particular the desired dual high-frequency fourth moment is exactly a fourth moment of the smoothed, centered restricted-divisor convolution above over ℓ~L,u∈[0,1). Uniform estimates for separable smooth kernels may also be transferred to this class using convergent Fourier expansion in the compact slow variables Q,U, with rapid coefficient decay in all needed seminorms and uniform bandpass support in s. In that form the arithmetic function is d_w(n)=Σ_{q|n,q~N}w(q/N), convolved with a Schwartz zero-mean bandpass kernel at shift length A.

At balance q~N=L^(2/5), shift length A=L^(3/10), complementary quotient near L/N=A². A sufficient new lemma is the uniform genuine fourth bound
    Σ_{ℓ~L} ∫_0^1 |Σ_{r}Σ_{q|ℓ−r,q~N} Ψ((r+u)/A,q/N,(ℓ+u)/L)|⁴ du
       ≪_ε L A² X^ε
for the smooth bandpass family just described. This is a square-root fourth-moment estimate, not an unsigned count of short shifted divisors.

## 3. Precise remaining obstacle

Expanding the fourth power of the signed divisor expression gives four congruences ℓ≡r_i mod q_i with r_i in short windows A and smooth signed weights. For two moduli their lcm≤N²≪L at balance, so period averaging is strong. For a generic relatively prime quadruple the lcm is of order N⁴≫L, and even the zero-mean kernel does not by itself estimate the incomplete CRT progression contribution; that is the genuine signed dispersion problem. A positive near-collision bound cannot replace it, by Section 1.

The classical fourth moment of short divisor-error differences of [Tanigawa and Zhai, arXiv:0805.1525](https://arxiv.org/abs/0805.1525), Theorem 1, assumes U≳T^(3/7) (with further length conditions), not U=L^(3/10); it is also for the full divisor function, not this restricted weighted q range. Thus it cannot simply be cited to prove the needed estimate. No claim is made about all newer variants.

Finally, applying inner θ-Poisson and stationary phase instead of the outer k-Poisson merely returns the original restricted square-root sum: the stationary equation for Ω/(m−θ)−nθ is n=Ω/(m−θ)², and its phase value is 2√(Ω n)−nm≡2√(Ω n) modulo integers. This explains why the inner Farey fourth moment by itself does not solve cross-m cancellation. The short-divisor convolution above is an exact alternative formulation, not an already proved moment bound.
