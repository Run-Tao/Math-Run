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


## 6. Actual fixed-residual recombination and its different local stationarity

The isolated dominant quartic is not the only natural local factor. On the genuine post-stationary phase, fix u,E,v,w,a,d,b₁,b₂ and the actual raw integer residuals r₁,r₂. Put C=b₁b₂, and assume gcd(a,d u)=1 in this section. For positive a (negative signs follow by signed reciprocal convention), the exact phase from the reviewed envelope/stationary action has
    H_*= [a C E²+r₁r₂/a+2 s E sqrt(C r₁r₂)]/u²,
with s the real stationary sign. The actual integer m_i obey u m_i=a E b_i−r_i, so modulo a, m₁m₂≡r₁r₂ overline{u²}. A second exact reciprocity, now between a and d u², gives
    e_a(d_bar m₁m₂) e(−r₁r₂/(a d u²))
         = e_{d u²}(−r₁r₂ a_bar).
Consequently the full phase has the exact fixed-residual form
    e_{d u²}(−a C E²−r₁r₂ a_bar)
            e(−2s E sqrt(C r₁r₂)/(d u²)).                (10)
The last real factor is independent of a when E,r_i,d are fixed. The entire main arithmetic a phase is now a genuine Kloosterman fraction modulo d u². Notice in particular that the inverse-a term must accompany the dominant quartic; treating only the latter changes its p² lift behavior.

Take u=±p prime, p∤d C, and fix a nonzero beta modulo p and the actual fixed integer residuals r_i satisfying r_i≡beta b_i mod p. The a,v domain is restricted by a E(v)≡beta mod p (all a,v units). The prime-square CRT factor of the recombined phase (10) is
    G_{A,beta,r}(a,v)=1_{p∤av, aE(v)≡beta (p)}
        e_{p²}( A[a C E(v)²+r₁r₂ a_bar]),                (11)
where A=−d_bar modulo p² and E(v)=epsilon v²+p eta v as before. The other d-CRT factor and the actual real amplitude/support and constant-in-a residual in (10) are still separate; no full phase factorization is asserted.

A key exact difference from §2 is stationarity in the a lift. Modulo p,
    C E(v)²−r₁r₂ a_bar²≡0
on the actual residual congruence, since r₁r₂≡beta² C and beta=a E(v). Thus changing a by p times an integer leaves the phase in (11) unchanged mod p² (use first-order expansion of a inverse). The derivative in v, on the other hand, is 4A₀ a₀ C v₀³≡4A₀ epsilon beta C v₀, a nonzero multiple of the unit v₀.

Consequently the normalized COMPLETE two-variable Fourier transform of (11) has the following exact support and size:
    ghat(h,k)=0 unless p|h and p∤k,
    |ghat(h,k)|=p^-2 whenever p|h and p∤k.                (12)
Proof: sum the two p-lifts as before. The a derivative requires h≡0; the v derivative requires k≡4A₀ epsilon beta C v₀. For every nonzero k modulo p this fixes exactly one unit v₀ and the beta condition then fixes exactly one unit a₀. The lift sum contributes p², with one unit base-point phase. Hence the support has exactly p²(p−1) points, and
    Σ|ghat|=p−1,       Σ|ghat|²=(p−1)/p².
This is exact residual-induced spectral sparsity, not a sparsity claim from smooth derivative bounds. It also explains why the incomplete parameter theorem for the isolated dominant quartic should not be interpreted as giving a nonstationary a lift for the actual recombined phase.

On physical intervals a-length O(p), v-length O(p), this special support nevertheless gives only the trivial-order fixed-beta bound by ordinary absolute completion. Indeed sum the unnormalized interval Fourier transform over h multiples of p; this is an ordinary mod-p interval completion and costs O(p log p). Sum the v interval transform over all k mod p² costs O(p² log p). Multiply p^-2 from (12), giving O(p log² p), whereas the true fixed-beta label count is already O(p) because a is determined mod p by v. No signed improvement of the actual complete coupled sum follows by this absolute route.

There is an analogue of §5 for the isolated recombined p² factor (11). Fix a,v intervals of lengths A_len≲p²,V_len≲p and allow O(1) permitted residual lift pairs r_i per beta (as on the comparable full-width stationary support |r_i|≲p). For each such beta and residual lift, group the local integer phase numerator
    n = a C E(v)²+r₁r₂ a_bar mod p².
Modulo p this reduces exactly to 2 beta C E(v)=2 epsilon beta C v². Since p≥5 and beta,C units, for fixed beta,n there are at most two v classes mod p, hence O(1) actual v. The a class is determined mod p but, due to the stationary a-lift behavior, NOT uniquely mod p²; there can be O(1+A_len/p) actual a values in its interval. Thus the multiplicity per fixed beta,lift,n is O(1+A_len/p). Weighted Parseval in A modulo p² and Cauchy over the at most O(p) beta/lift groups, exactly as in §5, gives
    Σ_A |S_A|² ≪ p³ (1+A_len/p) A_len V_len
for any fixed bounded coefficient w(a,v,beta,r) independent of A and arbitrary bounded coefficients Φ_A(beta,r) in the beta/lift groups. Here S_A denotes the sum utilizing (11) over those actual groups, intervals and weights. The phase parameter subset bound on M distinct A is its square root times sqrt M. On the actual isolated prime-square parameter set A=−d_bar and at the high top scales D≈Q, a length ≈D/F, v length ≈p and M≈D, the relative ratio to trivial mass is at most
    p sqrt F sqrt(1+D/(F p)) / D,
which is O(K^-1/2) at exact balance, and can similarly be read literally on skew scales. This is a faithful residual-including isolated LOCAL parameter average, retaining the inverse-a term; it still excludes the jointly varying second d-CRT factor and real residual in (10).

No complete modulus d p² Kloosterman estimate or factorization of their actual physical coefficients has been asserted here. The new exact stationary-a-lift formula (12) and recombined (10) identify a more natural joint Kloosterman-in-a/d framework for a future very-far Gram argument. They do not settle the full incomplete modulus d p² or global signed estimate.

Independent mathematical cross-check and root review of §6: PASS.

Independent Review14 second PASS on §5 incomplete parameter average, including fixed beta,n multiplicity, Parseval, subset and adaptive interval/smooth mode bounds, distinct d mapping and actual isolated scale. Both Arithmetic and Review14 require exclusion of the other CRT and residual real factors; no coupled transfer claimed.

Independent Arithmetic FULL PASS on §6 exact H cross-term cancellation and second reciprocity, stationary a lift and unit v derivative, normalized support/cardinality and L1, fixed-beta local parameter average with bounded extra a-lift multiplicity, top scale. Scope remains isolated local and fixed residual; no coupled second modulus transfer.


## 7. Complete mixed correlations of the residual-including local Kloosterman factor

For completeness the recombined local factor has its own sharp complete correlation, with a LARGER exact degeneracy locus than the isolated quartic in §3. This difference comes from the real arithmetic residual and stationary a lift. Fix the same E(v)=epsilon v²+p eta v and unit C=b₁b₂ across the comparison. Let beta,beta′ units mod p, R=r₁r₂,R′=r₁′r₂′ mod p² satisfying R≡C beta² and R′≡C beta′² modulo p. Define G_{A,beta,R} as (11), with those fixed residual products. Use its normalized Fourier transform ghat as in §6.

For parameters A,A′ units mod p² and coordinate shifts q,ell and Fourier shifts/modulation h,k, consider the complete correlation
    Σ_{i,j mod p²} ghat_{A,beta,R}(i+h,j+k)
       conjugate(ghat_{A′,beta′,R′}(i,j)) e_{p²}(q i+ell j).
By exact Fourier orthogonality this is
    p^-4 Σ_{a,v mod p²} G_{A,beta,R}(a,v)
       conjugate(G_{A′,beta′,R′}(a−q,v−ell)) e_{p²}(−h a−k v).    (13)
It vanishes whenever h is nonzero mod p because of the exact stationary a-lift constraint for both local factors (equivalently the sparse h support (12)).

On the remaining base support modulo p, both beta constraints hold:
    a₀ epsilon v₀²=beta,    (a₀−q₀) epsilon(v₀−ell₀)²=beta′.
After solving for a₀ in the first, this implies the exact polynomial equation
    (beta−epsilon q₀ v₀²)(v₀−ell₀)²−beta′ v₀²=0.
This polynomial is identically zero only when q₀=ell₀=0 and beta=beta′ (compare degree four coefficient, then linear and quadratic coefficients; p odd and beta nonzero). Outside that case there are at most four base v₀, each uniquely determining a₀. The lift sums each contribute at most p²; after normalization (13) is O(p^-2), regardless of other constraints.

If q₀=ell₀=0 and beta=beta′, the remaining lift constraint in v is
    4 epsilon C beta (A₀−A′₀) v₀=k₀.
If A₀≠A′₀ this has at most one base root, giving O(p^-2); if A₀=A′₀ but k₀≠0 the complete sum vanishes. Thus the only remaining branch has same beta, q,ell,h,k all divisible by p, A≡A′ mod p and R≡R′ mod p automatically.

Write in that branch the exact lifts
    q=p q₁, ell=p ell₁, h=p h₁, k=p k₁,
    A−A′=p C₀, R−R′=p R₀.
Let Q_R(a,v)=a C E(v)²+R a_bar mod p². The a derivative C E²−R a_bar² vanishes on the base support modulo p, so replacing a by a−p q₁ has NO first-order phase effect modulo p². The v derivative is 4a C v³. Therefore exact first-order expansion yields
    A Q_R(a,v)−A′ Q_{R′}(a−p q₁,v−p ell₁)
       ≡ p[C₀ Q_R(a,v)+A₀(4a C ell₁ v³+R₀ a_bar)] mod p².
Using the beta support a₀=epsilon beta/v₀², hence a_bar≡epsilon v₀²/beta and Q_R mod p=2 epsilon beta C v₀², the normalized (13) is exactly
    p^-2 Σ_{v₀ mod p}^* e_p(P v₀² + L v₀ − S/v₀²),           (14)
where
    P=epsilon(2 C₀ beta C + A₀ R₀/beta),
    L=4 A₀ epsilon beta C ell₁−k₁,
    S=epsilon beta h₁.
If at least one of P,L,S is nonzero, rational additive Weil (or the trivial nonzero linear Gauss identity) gives O(p^-3/2). If P=L=S=0 the complete correlation is exactly (p−1)/p². In particular q₁ is unrestricted in this exact degeneracy, reflecting the true stationary a-lift invariance, and shifts in A,R or ell,k can compensate via these displayed equations. It would be false to assert that only literally identical complete local parameters have the diagonal-size correlation for this recombined family.

This is a fully explicit local mixed correlation with a genuine residual-linked exceptional locus, rather than an assumed independent quartic trace. Its earlier generic O(p^-2) bound and congruent nondegenerate O(p^-3/2) are relative to complete diagonal mass ≈1/p. The other d-CRT factor and incomplete physical intervals still have not been transferred, and no very-far Gram estimate follows from this complete identity alone.

Independent mathematical cross-check and root review of the exact recombined mixed-correlation degeneracy: PASS.

Finite diagnostic on §§6–7: p=5,7,11,13, explicit summation over both p² variables, 240 sampled parameter/shift cases including stationary lift degeneracies. Maximum correlation identity discrepancy 1.20e−15 and normalized exact Fourier support magnitude discrepancy 6.90e−15. Algebra/sign check only, not incomplete transfer or global proof.

Independent Review14 FULL PASS on both recombined §§6–7: exact mixed residual cross-term and second reciprocity, stationary a lift and exact sparse Fourier support, residual-aware incomplete isolated average with multiplicity, shifted beta-support polynomial, fully congruent P,L,S phase and enlarged degeneracy. No literal-diagonal-only assertion and no coupled d-CRT transfer.


Root checked the actual second reciprocity, exact stationary a-lifts, residual multiplicity, and larger complete correlation degeneracy. These local identities still do not transfer to the jointly varying d-CRT and physical phase.
