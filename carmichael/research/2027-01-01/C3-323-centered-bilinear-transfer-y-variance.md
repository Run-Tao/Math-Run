# C3-323: Centered bilinear transfer and the y-side variance in the exact radial dual

January 1, 2027. A signed conditional reduction of the smooth positive high-frequency majorant, with an unconditional centered estimate for its y measure. The remaining hypothesis is a centered, weighted x-center variance at explicit resolution. This is not a completed global endpoint proof. It uses the reviewed Robert–Sargos reciprocal spacing theorem, not an assumption of random square roots.

## 1. Smooth positive kernel and exact second stationary transform

Retain adjacent scales
    A=T^(3−δ), B=T³, K=T^(1+4δ/3), M=AK, ρ=A/B,
    L=Bρ^(−1/3), 0≤δ≤.1,
and a high positive dyad B≲R≲L, N=RK, P=Nρ², H=AKρ=A²K/B.

For this signed second stationary transform it is convenient to select a smooth-coefficient positive trigonometric majorant from the outset, rather than rely only on the piecewise-linear Fejér coefficients. Choose a fixed smooth nonnegative function ω_0 of compact support on the real line with positive integral. The kernel
    |Σ_{m∈Z} ω_0(m/L)e(mx)|²/(Σ_m ω_0(m/L))²
is nonnegative and equals 1 at integers, so majorizes the integer indicator. For large L the denominator is comparable to L². Its coefficient at integer r is
    c_r=(Σ_m ω_0(m/L)ω_0((m-r)/L))/(Σ_m ω_0(m/L))².
The numerator defines a smooth extension in real r; on its support |c_r^(j)|≪_j L^(-1-j) for every fixed j, and c_0=O(1/L). This preserves the zero-mode endpoint scale and the coefficient-size bounds used in the previously stated high-dual sectors. Use a smooth dyadic partition on r and smooth positive enlargements of the a,k,b,c boxes. No unsmooth coprimality masks are required for this upper-count majorant. The signed transfer proved here is for this smooth high dyad; it does not assert every prior unsmooth signed estimate automatically extends.

C3-307 first Poisson in b,c yields the leading term
    i (B/P_r) W_{a,r,k}(u/P_r,v/P_r)
         e(2 sqrt(rD) S - a S²),
where D=1+a²k, P_r=rD/B²≈P, S=√u+√v, u,v≈P. The uniform O(1) remainder per a,k,r costs O(MR/L) in this dyad and is negligible. The explicit normalized weight is uniformly smooth also in a/A,k/K,r/R: its stationary point uses Q_*=sqrt(rD)−aS≈sqrt(rD) on positive compact support, and a,k,r derivatives on their normalized scales preserve bounded ratios. The small phase r a/E_* and its normalized derivatives are O(RA/B²)≪1. A smooth cutoff in Q_*/sqrt(rD) bounded away from zero extends by zero outside the stationary support.

Now Poisson in the smooth positive r interval with opposite frequency h. The exact stationary equation and point are
    h=√D S/√r,     r_*=D S²/h².
Thus h≈H on stationary support. The exact new action is
    2√(r_*D)S - h r_* - a S² = (D/h-a) S² = x y,              (1)
    x=D/h−a≈B>0,     y=S²≈P.

In normalized r/R the phase has parameter RH, negative second derivative of comparable magnitude, and uniformly bounded normalized derivatives. Standard one-dimensional nondegenerate stationary phase, with the same compact-support/outside-support treatment as in C3-307, gives leading amplitude (B/(P L)) sqrt(R/H) times a uniformly smooth normalized weight. Indeed the r integral leading coefficient is R/(sqrt(RH)); the coefficient c_r is O(1/L) and smooth on the R scale. Its remainder per central h is O((B/(P L))R(RH)^(-3/2)), and there are O(H) central h. Rapid summation of the nonstationary modes is smaller. The total new remainder is thus O((B/(P L))(RH)^(-1/2)) per a,k,u,v. Aggregating these errors costs
    O(M B P/(L sqrt(RH))),
which is power-smaller than MBρ^(1/3) on the named high dyads: their ratio is O(ρ sqrt(RK/B³)). This derivation retains D exactly, not the homogeneous approximation 1+a²k≈a²k.

The new signed leading dyad is consequently
    (B/(P L)) sqrt(R/H)
       Σ_{a,k,h,u,v} W(a/A,k/K,h/H,u/P,v/P) e(x y),             (2)
where x,y are given by (1). The normalized weight W is uniformly smooth on a fixed compact box, with each fixed-order derivative bounded. On support x/B is in a fixed positive compact interval, since x=Q_*/S with Q_*>0; the old r_* and u,v stationary support is encoded in W.

## 2. Conditional centered bilinear transfer

A smooth partition and Fourier expansion in the five normalized coordinates reduce W in (2) to an absolutely summable combination of product weights
    α(a/A,k/K,h/H) γ(u/P,v/P).
More precisely use fixed compact smooth enclosing cutoffs, periodize W on a larger fixed box, and expand it there. The coefficients decay faster than any fixed power of the mode index. Each factor weight has derivative norms growing at most polynomially in that index. Insert, in every α, a separate smooth cutoff χ(x/B) equal to 1 on the joint stationary support and supported in a fixed positive x interval. This does not change W and preserves the exact factorization because x depends only on a,k,h. Thus any bounds with constants depending polynomially on a fixed finite derivative norm of α,γ can be summed over the expansion with O(1), or X^ε, loss. No discontinuous a-dependent restriction is inserted.

For a fixed such factor pair, define signed/complex discrete measures and continuous reference measures by
    σ_x = Σ_{a,k,h} α(a/A,k/K,h/H) δ_{D/h−a},
    μ_x = pushforward of α(a/A,k/K,h/H) da dk dh by D/h−a,
    σ_y = Σ_{u,v} γ(u/P,v/P) δ_{(√u+√v)^2},
    μ_y = pushforward of γ(u/P,v/P) du dv by (√u+√v)^2.
All variables are positive on the enlarged boxes. The α cutoff χ is included in both discrete and continuous weights.

Both references have smooth compactly supported densities on positive comparable x~B and y~P intervals. Indeed for x fixed, h=D/(x+a), and the density is
    ∫ α(a/A,k/K,D/[(x+a)H])·D/(x+a)² da dk
(with the cutoff). It has total mass and total variation bounded by O(AKH), and its j-th x derivative has L¹ bound O_j(AKH B^(-j)) times the corresponding finite weight norm. The y density is analogous by solving for u at fixed v, since ∂_u (√u+√v)^2=1+√(v/u)≈1 on the support; its corresponding bounds are O_j(P² P^(-j)). All conclusions hold for complex weights by absolute integrals.

Thus the Fourier transforms of μ_x at y≈P and μ_y at x≈B are smaller than any fixed power of BP relative to their masses, by integration by parts. The cross terms with at least one continuous measure in the decomposition
    ν_x=σ_x−μ_x,   ν_y=σ_y−μ_y
therefore cost a negligible power of X in (2). It remains to bound the genuinely signed centered bilinear form ∫∫ e(xy) dν_x dν_y.

Choose once and for all a Schwartz kernel κ with smooth compactly supported Fourier transform, identically 1 on a sufficiently large fixed interval containing the normalized supports and their fixed enlargements. With κ_Δ(t)=Δ^(-1)κ(t/Δ), put
    E_x^cent(α)=P^(-1) ||ν_x*κ_{1/P}||_2²,
    E_y^cent(γ)=B^(-1) ||ν_y*κ_{1/B}||_2².                     (3)
These are centered, signed local energies, not absolute pair counts. Smoothing ν_x at scale 1/P leaves its Fourier transform unchanged on all frequencies in the support of ν_y. Smoothing ν_y at 1/B then leaves its Fourier transform unchanged on all x in a fixed comparable enlargement of the support of ν_x. The remaining tail of the first convolution, outside that enlargement, is negligible by rapid decay of κ at distance comparable to B, multiplied by the polynomial total variations of the original measures. Hence Plancherel and Cauchy give
    |∫∫ e(xy) dν_x dν_y|
       ≪ sqrt(BP E_x^cent(α) E_y^cent(γ)) + O(X^(-C))         (4)
for any prescribed fixed C, by choosing enough kernel decay. This is a centered double-large-sieve transfer derived directly from bandlimited smoothing, not an absolute-energy inequality with its main terms left in place.

The remaining x hypothesis sufficient for the endpoint in this framework is
    E_x^cent(α) ≪_ε X^ε AKH ρ^(-1/3),                        (5)
with a constant depending polynomially on a fixed finite normalized derivative norm of α. An equivalent sufficient formulation is a uniform variance theorem for rectangular subboxes and their continuous pushforward references, from which bounded-derivative weights follow by multidimensional partial summation and Minkowski. The mere exact-collision count or an uncentered pair count is not (5). The smoothing width here is 1/P; it is generally wider than the earlier t-center width 1/M, so a fine-bin theorem must be transferred with its actual cost.

## 3. Unconditional centered y variance by radial Poisson

We prove for every fixed smooth normalized γ of compact positive-box support that
    E_y^cent(γ) ≪_ε X^ε P²,                                 (6)
with constants depending polynomially on a finite smooth norm. Write
    G(t)=Σ_{u,v∈Z} γ(u/P,v/P) e(t(√u+√v)²),
    G_0(t)=P² ∫ γ(U,V) e(Pt(√U+√V)²) dU dV.
The second is the Fourier transform of the continuous reference μ_y. By Plancherel in (3) it suffices to prove
    ∫_{|t|≤C_1 B}|G(t)−G_0(t)|² dt ≪_ε X^ε B P².             (7)
The fixed C_1 here covers the Fourier support of κ. Negative t are handled by conjugation and the conjugate weight. For all sufficiently small |t|≤c_0, nonzero Poisson frequencies are uniformly nonstationary, because the gradient of t(√U+√V)² is bounded by a fixed constant times |t| on the positive box. Smooth integration by parts makes the centered difference rapidly small. Thus consider a positive dyad t≈Z with c_0≲Z≲C_1B.

Poisson in u,v yields integrals over real U,V for integer frequencies p,q:
    P² ∫ γ(U,V) e(P[t(√U+√V)²−pU−qV]) dU dV.
The p=q=0 integral is exactly G_0. The derivatives of the action before the factor P are t(1+√(V/U))−p and t(1+√(U/V))−q. Choose fixed enlarged central ranges p,q≈Z with p−t,q−t both comparable to Z, containing all possible stationary frequencies for the original compact ratio range. For example if √(V/U)∈[c,C], take p/t in [1+c/2,1+2C] and q/t in [1+1/(2C),1+2/c]. Outside these ranges the gradient has a lower bound comparable to Z+|p|+|q| in at least one separated direction, or in Euclidean norm. Smooth nonstationary phase by repeated integration by parts gives summable errors O(P^(-M_0)) for any fixed M_0, with Z≥c_0. The continuous zero mode is subtracted, not estimated as part of the central sum.

For central frequencies make the exact real change U=z,V=z r². The smooth compact weight becomes w(z,r)=2zr γ(z,zr²), with z and r in fixed positive compact intervals. The normalized action is

    P z [t(1+r)²−p−q r²]
       = P z [δ−(q−t)(r−r_*)²],
    r_* = t/(q−t),    δ = [(p+q)t−pq]/(q−t).                (8)

The ratio (p+q)/(q−t) is comparable to 1. Thus the radial resonance is the rational harmonic mean
    ξ_{p,q}=pq/(p+q),     |δ|≈|t−ξ_{p,q}|.

One may estimate the r integral uniformly, including derivatives in z, by an exact Gaussian Fourier transform. With the usual e(x)=exp(2πix) convention and w_z(r)=w(z,r),

    I(z)=∫ w_z(r) e(−Pz(q−t)(r−r_*)²) dr
        = e(−1/8)/sqrt(2Pz(q−t))
          ∫ hat w_z(λ)e(λr_*+λ²/[4Pz(q−t)]) dλ.

The equality follows, for instance, by regularizing the Gaussian and applying Fourier inversion. The Fourier transforms of the compact smooth w_z, including any fixed number of z derivatives, decay rapidly and uniformly in λ. Since z is bounded away from 0 and q−t≈Z, each fixed z derivative of I costs at most O((PZ)^(-1/2)), with constants controlled by finitely many γ derivatives; factors λ²/(PZ) are integrated against these Schwartz bounds. This also handles stationary points r_* outside the support, without a boundary approximation.

The remaining radial integral P²∫e(Pδ z)I(z) dz is over a fixed compact z interval. Repeated integration by parts in z, together with (8), gives for every fixed m
    |mode_{p,q}(t)| ≪_m P^(3/2) Z^(-1/2)
                              (1+P|t−ξ_{p,q}|)^(-m).           (9)
Thus, adding central ranges enlarged to fixed comparable p,q≈Z independent of t in its dyad, the centered Fourier transform is dominated by the sum of those positive localized kernels and negligible errors.

For m sufficiently large their convolution bound is
    ∫ (1+P|t−x|)^(-m)(1+P|t−y|)^(-m) dt
       ≪ P^(-1)(1+P|x−y|)^(-m/2).
For p,q,p',q'≈Z, the condition |ξ_{p,q}−ξ_{p',q'}|≤Δ implies
    |1/p+1/q−1/p'−1/q'|≪Δ/Z².
Use the reciprocal specialization α=−1 of Robert–Sargos, Three-dimensional exponential sums with monomials, J. reine angew. Math. 591 (2006), Theorem 2 (the same reviewed form used earlier for reciprocal spacing). It gives
    #{p,q,p',q'≈Z : |1/p+1/q−1/p'−1/q'|≤ε}
         ≪_ε0 X^ε0 (Z²+ε Z⁵).
Fixed differing comparable dyadic intervals are also allowed: split into finitely many ordinary dyadic intervals, and for mixed ones apply Cauchy–Schwarz to the two approximate difference energies. Equivalently use positive compact smoothing at width ε and Fourier Cauchy–Schwarz to reduce each mixed sum-convolution energy to the two pure interval energies. This introduces only fixed constants.

Dyadic summation over Δ≈2^j/P yields
    Σ_{p,q,p',q'≈Z}(1+P|ξ_{p,q}−ξ_{p',q'}|)^(-m/2)
         ≪_ε X^ε (Z²+Z³/P).

Squaring the positive majorant (9), integrating over t≈Z (enlarging to the real line for the kernel convolution), and using the last bound gives
    ∫_{t≈Z}|G(t)−G_0(t)|² dt
       ≪_ε X^ε (P² Z + P Z²).
Since P≫B in the high dyads, Z≲B≪P. Summing dyadic Z (or simply absorbing logarithms) gives (7), and therefore the unconditional centered y bound (6). The subtraction of G_0 and the disappearance of its Poisson mode are essential. This is an estimate of the actual centered signed variance, not an absolute near-pair estimate with the uniform-density term left in.

## 4. Resulting conditional high-dual estimate

With (6) established, hypothesis (5) and the transfer (4) imply for each separated weight
    |Σ centered x,y e(xy)| ≪_ε X^ε sqrt(BP·AKH ρ^(-1/3)·P²).
Multiplying the normalization in (2) gives
    ≪_ε X^ε (B/P) sqrt(R/H)/L · sqrt(B M H P³ ρ^(-1/3))
     = X^ε B² K ρ^(4/3) R/L
     ≪ X^ε M Bρ^(1/3).
The Fourier weight expansion and all stationary/continuous errors are harmless as above. In fact diagonal-scale E_x^cent≪AKH would leave a factor ρ^(1/6) of margin.

Thus this is a rigorous signed reduction to the single weighted centered x-center variance (5), with the y-side variance unconditional. It does not establish (5): in particular cross-a distinct centers and subtraction of the continuous main density are still the essential issue. Previously known exact or same-a collision bounds do not imply this weighted centered variance. The proof uses no arbitrary signed approximation of an integer count and no random phase hypothesis.

Independent mathematical cross-check: independent review and coordinating review verified the smooth transform, bandlimited centered transfer, angular Gaussian integral, reciprocal spacing, and normalization. The x-side hypothesis (5) remains open.