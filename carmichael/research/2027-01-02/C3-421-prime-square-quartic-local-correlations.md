# C3-421 — Complete prime-square local Fourier correlations for the dominant quartic with residual beta weight

January 2, 2027. Independently reviewed local derivation. This is a local mathematical input for the far signed mixed reciprocal Gram/higher-denominator problem, not a full hybrid estimate. It isolates the actual prime-square CRT factor of the dominant real quartic. It allows an arbitrary bounded local weight depending on the common residual beta. It does not assert that every remaining actual stationary coefficient depends only on beta or that the complete local theorem transfers to the half-length physical intervals.

## 1. Exact extraction from the dominant stationary phase

In the reviewed post-stationary mixed chart,
    H_*=a b₁b₂ ξ² + full residual correction,    ξ=E/u=vw/u,
where u=σw+τv≈±T. The dominant phase in e(−H_*/d) is exactly
    e(−a b₁b₂ E²/(d u²)).
Take the selected local case u=±p with p≥5 prime and p∤d b₁b₂. For fixed ordinary sign orientation, the integer E=vw is, upon writing w from u and v, a polynomial of the form
    E(v)=ε v²+p η v,     ε∈{−1,1}, η integer
(with fixed ± signs in the present chart). CRT splits
    e_{d p²}(−a b₁b₂ E(v)²)
      = e_{p²}(A a E(v)²) · e_d(−a b₁b₂ overline{p²}_d E(v)²),
    A=−b₁b₂ d_bar mod p²,
a unit. The residue s_i=a E b_i/u−m_i in the q-Poisson stationary residual is tied to the common beta=a E mod p; for fixed b_i its possible integer lifts are exactly determined by beta. Other genuine amplitude and phase factors also depend on real ξ, a, d, residues and support; they are not declared functions solely of beta.

For a rigorous complete local input let Φ:F_p^×→C be any fixed bounded function |Φ|≤1. On (Z/p²Z)^2 define
    F_{A,Φ}(a,v) = 1_{p∤a v} Φ(a E(v) mod p) e_{p²}(A a E(v)²).
This retains the exact local dominant quartic and arbitrary local common residual weight. The theorem below applies to this local factor only. In particular the other d-CRT factor above and the finite reciprocal factor e_|a|(d_bar m₁m₂) are not incorporated by fiat.

## 2. Full two-variable Fourier transform and sharp absolute cost

Use the normalized Fourier transform
    fhat_{A,Φ}(h,k) = p^-4 Σ_{a,v mod p²} F_{A,Φ}(a,v) e_{p²}(−h a−k v).
It satisfies uniformly for unit A and arbitrary bounded Φ
    |fhat_{A,Φ}(h,k)| ≤ 4 p^-2.                            (1)
Indeed write a=a₀+p a₁, v=v₀+p v₁ with a₀,v₀ nonzero mod p. The beta weight depends only on a₀,v₀. Modulo p the derivatives of A a E(v)² are A₀ v₀⁴ and 4A₀ a₀ v₀³, since E²≡v⁴. The complete lift sums in a₁ and v₁ thus vanish unless
    h≡A₀ v₀⁴ (mod p),    k≡4A₀ a₀ v₀³ (mod p).
They contribute exactly p² on each surviving base pair. If h or k vanishes mod p there is no pair; otherwise the first congruence has at most four nonzero roots v₀ and the second determines a₀ uniquely. Each coefficient is explicitly p^-2 times the sum, over those base pairs, of
    Φ(ε a₀ v₀²) e_{p²}(A a₀ E(v₀)²−h a₀−k v₀).
This proves (1), with no incomplete square-root assumption.

For the unweighted Φ=1, exact Parseval gives
    Σ_{h,k}|fhat_{A,1}(h,k)|²=(1−1/p)².
Combined with the sup bound and Cauchy, this yields the sharp order
    Σ_{h,k}|fhat_{A,1}(h,k)| ≍ p².                       (2)
In particular completing two physical intervals of lengths O(p) in (a,v) by only the maximum raw complete coefficient p² gives at best O(p² log² p) via ordinary interval Fourier completion, already the trivial length-p by length-p scale. The sharp full Fourier L1 input (2) gives no automatic improvement either. This is a diagnostic of absolute completion, not a lower bound for the full actual half-length signed sum or proof of phase alignment with its other factors.

## 3. Complete mixed parameter, shift, and modulation correlations

For any A,A′ units modulo p², arbitrary bounded Φ,Φ′, and q,ℓ,r,t modulo p², we claim
    C = Σ_{h,k mod p²} fhat_{A,Φ}(h+r,k+t)
            conjugate(fhat_{A′,Φ′}(h,k)) e_{p²}(q h+ℓ k)
       = (p−1)/p² Σ_{β mod p}^* Φ(β) conjugate(Φ′(β))
             if A=A′ mod p² and q=ℓ=r=t=0 mod p²,
       = O(p^-1/2) otherwise.                          (3)
Sharper O(p^-1) or O(p^-2) holds away from the fully base-congruent parameter/shift regime, as specified below. Constants are uniform in all bounded beta kernels and integer η. This is a complete local time-frequency correlation, not an incomplete mixed-modulus theorem.

Fourier orthogonality identifies C with
    p^-4 Σ_{a,v mod p²}
       F_{A,Φ}(a,v) conjugate(F_{A′,Φ′}(a−q,v−ℓ))
          e_{p²}(−r a−t v).                              (4)
The product imposes units a,v,a−q,v−ℓ mod p. The two beta weights depend only on a₀,v₀. Sum the actual lift variables a₁,v₁ as in §2. Modulo p, with all displayed parameter and base shifts reduced, the two derivative constraints are exactly
    A₀ v₀⁴−A′₀ (v₀−ℓ₀)⁴ = r₀,
    4[A₀ v₀³−A′₀(v₀−ℓ₀)³] a₀
                      +4 A′₀ q₀ (v₀−ℓ₀)³ = t₀.        (5)
Each surviving pair contributes p² before normalization in (4).

If A₀≠A′₀ or ℓ₀≠0, the first polynomial is nonconstant (degree four when A differ; degree three when A are same but ℓ≠0 since p≥5). It has at most four base roots v₀. For each at most p choices of a₀ occur; hence (4) is O(p^-1). If the second equation is nondegenerate in a₀ at those roots this improves to O(p^-2). In particular when ℓ₀=0 and A₀≠A′₀ the coefficient is nonzero because v₀ is a unit. No assumption of independent root choices is made.

If A₀=A′₀ and ℓ₀=0, (5) first requires r₀=0, and the second becomes 4A₀ q₀ v₀³=t₀. If q₀≠0 there are at most three v₀ and at most p choices of a₀, giving O(p^-1). If q₀=0 but t₀≠0 there is no solution. The only case left has A≡A′ mod p and q,ℓ,r,t all divisible by p.

Write exactly in that case
    A−A′=p C₀, q=p q₁, ℓ=p ℓ₁, r=p r₁, t=p t₁
modulo p². Expanding the exact dominant polynomial difference modulo p²,
    E(v)^2−E(v−pℓ₁)^2 ≡4pℓ₁ v³,
and the phase in (4) reduces modulo p to
    C₀ a₀ v₀⁴ + A₀ q₁ v₀⁴ +4A₀ a₀ ℓ₁ v₀³ −r₁ a₀−t₁ v₀.
Both beta weights now have the same argument beta, since the shifts are multiples of p. Replace a₀ by epsilon beta/v₀², which is an exact bijection between unit a₀ and unit beta at fixed unit v₀. Then (4) equals p^-2 times the sum over beta,v₀ units of the weight Φ(beta) conjugate(Φ′(beta)) and the exact phase
    e_p( ε beta [ C₀ v₀²+4A₀ℓ₁ v₀−r₁/v₀² ]
                      + A₀ q₁ v₀⁴−t₁ v₀ ).             (6)
If at least one of q₁,C₀,r₁ is nonzero, then for every unit beta the rational function of v₀ in (6) has a nonzero degree-four, degree-two, or inverse-square coefficient. Its relevant pole order is between one and four and not divisible by p, so it is not geometrically Artin-Schreier. The ordinary Weil bound for a complete nontrivial additive rational-function sum on F_p^×, with these fixed pole degrees, is O(sqrt p), uniformly in beta. Therefore summing the arbitrary bounded beta weight and dividing by p² gives O(p^-1/2).

If q₁=C₀=r₁=0, (6) is linear in v₀ with coefficient 4A₀ epsilon beta ℓ₁−t₁. Unless ℓ₁=t₁=0, at most one unit beta has zero coefficient. Every other v₀-unit sum equals −1, and the exceptional one equals p−1. The bounded weight gives O(p^-1). If all five parameters vanish, the phase is identically one. Summing over v₀ and beta gives exactly the diagonal value in (3), and those vanishing conditions are precisely A=A′ mod p² and q=ℓ=r=t=0 mod p². This completes the proof.

The only deep input is the standard finite-field additive Weil bound for a rational function of fixed pole orders ≤4; the p² lifting and reduction to (6) are exact integer algebra. No arbitrary short interval square-root estimate is used.

## 4. Scope and relation to the outstanding very-far H Gram

The actual higher-rescaled-denominator stationary H action contains this dominant CRT factor, and the residual coordinates do share beta=aE mod p. The completed local result is useful because arbitrary bounded actual beta kernels can survive the local parameter, coordinate-shift and modulation correlation, with explicit nondegeneracy and no Fourier sparsity assumption. It differs from the earlier C3-389 simple local square-character sheaf correlation: it is a lifted quartic on two variables modulo p², with complete square-root Fourier bound and sharp full absolute spectral cost, reduced by exact stationary lifting to a beta-weighted rational phase.

Nevertheless the genuine physical v interval is comparable to p, and the actual a interval can be much shorter than p, not a full p² period in either variable. The second d-CRT factor and the reciprocal modular factor e_|a|(d_bar m₁m₂), and the smooth but oscillatory real residual correction, tie these local sums to the other variables. Arbitrary Phi(beta) here does not magically absorb those extra non-beta dependences. Neither (1)–(3) nor individual incomplete completion supplies the signed very-far H Gram estimate. A squarefree product u may be treated locally prime by prime when weights truly factor; no factorization of an arbitrary global residual kernel is asserted. No new actual outer endpoint follows from this local theorem alone.

Independent hostile mathematical audit requested of the actual local extraction, two-variable p² lift, Parseval sharpness, and full mixed correlation, maintaining the incomplete/coupled scope distinction.
Finite diagnostic only: explicit complex summation over p=5,7,11,13 and 160 sampled parameter/shift cases (including fully congruent lifts and diagonal) checked the raw Fourier lift, correlation orthogonality, base lift sum and beta-reduced F_p formula. Maximum numerical discrepancy 4.70e−14; largest sampled raw Fourier coefficient divided by p² was 2.051<4. This tests algebra/signs, not the asymptotic Weil theorem or any actual global transfer.

Independent Review14 FULL PASS on complete §§1–4: local dominant CRT extraction, exact p² derivatives and normalized Parseval, shift/modulation signs and fully congruent beta reduction, all off-diagonal cases and rational Weil pole orders. Scope complete local only, not actual half-length mixed Gram.


## 5. A genuine incomplete two-variable average over the isolated prime-square parameter

There is a further local result which does not require completing either the physical a or v interval. Keep p prime, E(v)=epsilon v²+p eta v and units a,v. Fix integer intervals I_a,I_v of lengths A_len≲p² and V_len≲p, respectively. Let w(a,v) be any fixed complex bounded coefficient independent of the local phase parameter A. For each A mod p² choose an arbitrary bounded function Φ_A on F_p^× (it may vary completely independently with A). Set
    S_A=Σ_{a∈I_a,v∈I_v; p∤av}
          w(a,v) Φ_A(aE(v) mod p) e_{p²}(A a E(v)²).
Then
    Σ_{A mod p²}|S_A|² ≪ p³ A_len V_len.                 (7)
In particular, on any subset of M DISTINCT parameters (unit or otherwise),
    Σ_{A in subset}|S_A| ≪ p^(3/2) sqrt(M A_len V_len).  (8)
This is a true incomplete-interval signed local parameter average, not a complete coefficient bound times Fourier L1.

Proof. Group the actual terms by beta=aE(v) mod p, and let
    Z_beta(A)=Σ_{a,v in the beta fiber} w(a,v)e_{p²}(A aE(v)²).
For fixed beta and fixed residue n=aE(v)² mod p², reduce modulo p to obtain
    n≡beta epsilon v² (mod p).
There are at most two possible classes v mod p (units) since beta is a unit. Each has O(1) actual lifts in I_v of length O(p). For each such actual v, E(v) is a unit mod p², so n fixes a uniquely modulo p²; there are O(1) lifts in I_a of length O(p²). Thus the coefficient multiplicity of n in this beta fiber is O(1), uniformly, even when I_a is longer than p. Weighted Parseval in A modulo p² therefore gives
    Σ_A |Z_beta(A)|² ≪ p² · #{actual labels in beta fiber}.
The beta fibers partition all the actual (a,v) labels. Since S_A=Σ_beta Φ_A(beta) Z_beta(A), Cauchy over beta at each A gives |S_A|²≤ p Σ_beta |Z_beta(A)|². Sum A and use the exact label mass A_len V_len to obtain (7). Cauchy on a parameter subset proves (8).

The same statements hold up to fixed logarithmic losses if the summation intervals are allowed to be arbitrary subintervals of these fixed enclosing intervals depending on A (with the fixed w retained). Decompose every such subinterval into O(log p) canonical dyadic intervals; in two coordinates use Cauchy across the O(log² p) dyadic rectangles and enlarge to the full dyadic family. The sum of rectangle label masses is O(A_len V_len log² p), so the same Parseval proof costs only logarithmic powers. A bounded normalized smooth coefficient depending on A can likewise be handled by a separately justified low-frequency Fourier expansion in the a,v scales: if the retained smooth coefficients have uniform ℓ² norms and O(V₀²) Fourier modes in the two coordinates, one pays at most a factor O(V₀) on the square-root bound. This is a statement about genuinely smooth coefficients or interval selection, not a license to include the other rapidly oscillating CRT phases.

For the actual isolated prime-square dominant factor at u=±p≈T, fixed b₁,b₂, and d≈D coprime p, parameter A=−b₁b₂ d_bar mod p² is injective on the d-range D≤Q≈p K≪p². Thus there are M≈D actual possible distinct parameters in that dyad, pre-masking. The signed rational numerator a has length A_len≈D/F (within p² on these scales), and V_len≈p. Relative to the trivial parameter-plus-two-variable mass M A_len V_len, (8) yields the local saving factor
    ≪ p sqrt F / D.                                     (9)
At exact balance p≈T=K³,F≈K this is nontrivial for D≫K^(7/2), and at D≈Q=K⁴ it is K^(-1/2). This is precisely a genuinely high-denominator local average across the actual varying isolated dominant coefficient, with no assumed sparsity of the beta/ζ Fourier spectrum.

However (9) is NOT a bound for the original mixed Gram or full stationary sum. In that sum, as d varies, the second e_d(−a b₁b₂ overline{p²}_d E(v)²) CRT factor, the modular reciprocity e_|a|(d_bar m₁m₂), and the real residual action vary jointly with a,v,d, not solely through beta nor as a fixed w(a,v) or demonstrably slow A-dependent weight. Treating them in that way would be invalid. The exact theorem (7)–(9) is a promising local incomplete averaged input; transfer requires a further signed argument retaining these other factors. No global endpoint claim.

Independent audit requested of this incomplete parameter-average extension and its stipulated weight scope.

Independent Arithmetic second PASS on §§1–4, holding common E polynomial (epsilon,eta) across compared parameters and arbitrary bounded common beta kernels. Both independent reviews verified complete local correlation; actual cross-modulus and half-length signed transfer remains separate.

Independent Arithmetic FULL PASS on §5 incomplete parameter-average extension, including multiplicity at fixed beta,n with a interval up to O(p²), distinct isolated A(d), subset scaling, adaptive interval dyadic loss and smooth A-dependent Fourier √N cost. Explicitly excludes other CRT/non-beta residual factors.

Exact caveat: the extra CRT factor e_d(−a C overline{p²} E²) equals e_{p²}(+a C d_bar E²) · e(−a C E²/(d p²)) by Bézout reciprocity; it is precisely conjugate to the isolated local quartic phase up to the original large real phase. It cannot be treated as a bounded-variation coefficient to transfer (9). A valid joint use must retain this coupling.

Independent mathematical cross-check and root review: PASS for the complete local transforms/correlations and isolated incomplete parameter average, with fixed common polynomial and stated weight class. Both complementary CRT coupling and true residual phases must be retained; the local apparent gain cannot be treated as a generic far-Gram or global bound.
