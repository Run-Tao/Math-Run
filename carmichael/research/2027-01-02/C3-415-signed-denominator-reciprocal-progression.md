# C3-415 — Third signed direction in the actual rescaled mixed arc: reciprocal progression in d

Independently reviewed, January 2, 2027. Builds specifically on independently audited [C3-407 §8](C3-407-mixed-bilinear-rescaled-rational-arcs.md), not on the unrelated physical x conormal arcs. It gives a fixed-power contraction on the high-detuning dyads of a full-width low-denominator arc band by keeping the signed rational denominator d as an additional summation variable. This is a real reciprocal progression after exact reciprocity, not a claim that the real quartic phase is bounded variation. No full high-denominator complement or global exponent is proved.

## 1. Exact d-compatible stationary action

Use the high adjacent top scales Z, 0≤δ≤.1,
    T=Z^(3−δ), K=Z^(1+4δ/3), Y≈Z³K,
    Q=TK=Z^(4+δ/3), F=T K²/Y≈Z^(1+δ/3).
The actual far separated weight derivative norm V≲Z^(δ+ζ) for arbitrarily small fixed ζ>0. As in the original arc theorem, take ordinary coprime v,w≈T, E=vw, u=σw+τv with |u|≈T, R=E Q²/X0. Full-width reduced rescaled arcs |α−a/d|≤1/(dQ), α=u t/R≈1/F, have d≈D and nonzero signed |a|≈D/F. Assume |a|K≪T by fixed power, which holds on the present low-denominator band.

We improve the smooth arc family by one more signed summation. Take a smooth dyadic partition in d/D. Define the exact detuning variable
    η=dQ(α−a/d)=d λ/Q, λ=Q²(α−a/d).
The full-width cutoff is a fixed smooth function of η, equal to one on |η|≤1 and zero outside |η|≤2. Decompose into smooth detuning shells |η|≈η₀≤2, with normalized η/η₀ derivatives O_j(1), plus the natural center handled earlier. Here we study the high detuning range η₀≥Z^(−s₀), s₀=1/4000. Put L_d=Q η₀/d and L=Q η₀/D. One has exactly
    t=(R/u)(a+η/Q)/d.
For fixed u,E,a and η-shell, t is smoothly varying on the d/D scale with bounded fixed-order derivatives, including the t cutoff. The ordinary original modulation remains in the smooth amplitude.

After the two q-Poisson sums, fix their actual integer indices m,n via the residuals
    r₁=a E b₁−u n,   r₂=a E b₂−u m.
The central grid window can be chosen for the WHOLE d-dyad as |r_i|≲X^ζ η₀ T, independent of d, since the grid width in §8 is (V+L_d) X^ζ d/Q≈η₀ X^ζ here. This uses L_d≫V by fixed power on the denominator range below. Far grid modes have arbitrary nonstationary decay uniformly in d, exactly as in the earlier proof. All actual central modes are retained, including multiple integer representatives modulo u, and their multiplicities are counted by §6 of the previous note. In particular fixing these labels before summing d does not discard the dependence of a sharp nearest-grid mask on d (there is no such sharp mask).

Write c_i=E b_i/(uQ)≈±1. The exact q Gaussian leading action is
    −B C/λ = −(Q/d)[c₁c₂ η+(c₂r₁+c₁r₂)/u+r₁r₂/(u² η)].
Its leading stationary q amplitudes are f evaluated at
    (−c₁−r₁/(uη), −c₂−r₂/(uη))
(up to harmless interchange of coordinates), which are independent of d at fixed η. They retain the actual smooth raw product weights, with the t dependence specified above. The stationary replacement errors and total earlier comb errors are kept separate.

Use y=η/η₀. The phase after q Gaussian has parameter L_d and smooth rational y-phase of the form
    φ(y)=−c₁c₂ y−r₁r₂/(u² η₀² y)
apart from its constant part. If the leading amplitude or its derivatives are nonzero anywhere on this shell, both r_i/(uη₀) are bounded by fixed constants, since the stationary q arguments must lie in a fixed compact positive comparable box. Otherwise that leading term vanishes. Consequently φ and the amplitude have uniform fixed-order derivatives on a slightly larger same-sign y interval, with amplitude derivative scale V. If φ has no stationary point in a fixed enlargement of the cutoff support, integrations by parts yield arbitrary decay. In the central case its stationary point y_* is independent of d, curvature bounded away from zero since c₁c₂ is bounded away from zero and the stationary point is comparable to 1 in absolute value, and the Morse coordinate is uniformly smooth. Extend the amplitude smoothly by zero to allow a stationary point just outside its support. Ordinary one-dimensional stationary phase gives a leading evaluation at that point, with error O(V^(5/2) L_d^(-3/2)) in the normalized y integral. To justify the growing seminorm error directly, the quadratic Morse Fourier formula has multiplier e(O(ξ²/L_d)), and its first omitted term is bounded by L_d^-1 times the weighted Fourier L1 integral ∫|ξ|² |fhat(ξ)| dξ ≪V^(5/2), using Plancherel on |ξ|≤V and sufficiently high fixed derivative tails. The common Gaussian factor is L_d^-1/2. The nonstationary branches can be made smaller by taking any sufficiently large fixed derivative order.

Thus, after restoring the q Gaussian factor, t Jacobian, and original K^-2, the stationary contribution at fixed a,u,E,b_i,r_i,d has prefactor of size
    K^-2 F/(d sqrt(L_d))
times a smooth bounded amplitude in d/D. Each fixed normalized derivative of this smooth leading amplitude costs O_j(V^j). This follows directly from the chain rule: y_* and the normalized stationary q arguments there are independent of d; t=(R/u)(a+η_*/Q)/d and the smooth physical cutoff vary at the normalized d-scale; L_d/d is a simple power; the dyadic d cutoff contributes O(1) derivatives. No rapid real phase has been placed inside this amplitude.

The exact remaining phase is
    e_d(−a_bar mn) e(−C_*/d),
    C_* = E/u² [b₁ r₂+b₂ r₁+2 s sqrt(b₁b₂r₁r₂)],
where s is the stationary sign and the square root is real in this branch (b₁b₂r₁r₂>0 is necessary). This follows from stationary λ action at the unique relevant signed η_*. Reciprocity for reduced a/d gives exactly
    e_|a|(sgn(a) d_bar mn) e(−H_*/d),
    H_* = mn/a+C_*.
This uses only gcd(a,d)=1, no gcd condition on u,d. The rational term has modulus |a|; for |a|=1 it is identically 1 by convention. At fixed a,u,E,b_i,r_i all parts of H_* are independent of d. Since m,n≈±a Q by their definitions and the retained |r_i|≤X^ζ η₀ T with η₀≤2, we have
    |mn/a|≈|a|Q²,    |C_*|≪X^ζ η₀ Q.
The latter is power-smaller than the former. Therefore |H_*|≈|a|Q² with no cancellation uncertainty, even when phase signs differ.

The q Gaussian first-omitted error relative to the crude F/d prefactor is O(V³/L_d) by §5; relative to the retained signed F/(d sqrt L_d) scale it is O(V³/sqrt L_d). The λ stationary error relative to the retained signed scale is O(V^(5/2)/L_d). On η₀≥Z^-s₀ and D≤Z^(4/3+δ/9+s₀/3), one has L_d≥Z^(8/3+2δ/9−4s₀/3), so these errors are power-small by much more than s₀. Sum them absolutely over the same central arithmetic label count; they do not acquire an unproved d-average gain. Earlier total replacement errors remain controlled as before.

## 2. Uniform arithmetic progression contraction for the real reciprocal phase

Fix the labels from §1, including a and H_*. Sum over reduced rational denominators d≈D with gcd(d,a)=1 and actual smooth leading amplitude. Split into residue classes modulo |a|. For each such class its modular factor e_|a|(sgn(a) d_bar mn) is constant, so only the true real phase −H_*/d remains. Write d=d₀+|a| j, with j in an interval of length O(D/|a|)=O(F). Put f(j)=−H_*/(d₀+|a|j). Its eighth derivative satisfies uniformly
    |f^(8)(j)|≈ |a|Q² |a|^8/D^9 ≈ Q²/F^9 ≈ Z^(−1−7δ/3),
with constant sign. This is not a small-derivative or slow-variation phase overall: its total scale is Q²/F≈Z^(7+δ/3). We now use a high derivative test on genuine progressions.

Split each progression into blocks of length M≈F/max(1,V). In such a block the smooth normalized leading amplitude has total variation O(1), after its common uniform size prefactor K^-2 F/(D sqrt L) is factored out: normalized derivative in j costs V/F. It suffices by partial summation to bound every unweighted subinterval sum in a block by O(M Z^-s₀). If the subinterval has length N<M Z^(-1/30), this is trivial. Otherwise N≥Z^(.9−O(ζ)), uniformly since F≈Z^(1+δ/3) and V≲Z^(δ+ζ).

Take H₀=floor(Z^(1/30)), and apply the elementary van der Corput differencing inequality six times with shifts 1≤h_i≤H₀, restricting each differenced sum to the common physical interval. At each stage the loss term is O(1/H₀) in the normalized squared bound; H₀²≪N. After six differences the resulting second derivative is an integral of f^(8) over a six-dimensional translation box of side lengths h_i, hence has constant sign and comparable magnitude
    λ₂≈(Q²/F^9) ∏_{i=1}^6 h_i.
On all permitted shifts and adjacent δ, one has
    c Z^(-1−7δ/3) ≤ λ₂ ≤ C Z^(-4/5−7δ/3).
The standard real second-derivative sum estimate gives a normalized bound O(sqrt λ₂ + 1/(N sqrt λ₂))=O(Z^(-.27)) with small ζ, uniformly. The shortened common intervals remain comparable in length to N, since a bounded number of shifts ≤H₀ is negligible. Iterating the normalized differencing inequality back six times yields O(Z^(-(1/30)/64))=O(Z^-1/1920) for the original normalized subinterval sum, up to fixed constants. Thus s₀=1/4000 is a conservative uniform saving. This proof uses only six elementary differencing steps and the ordinary second derivative test, not an unverified specialized exponent pair.

The trivial short subinterval case and partial summation on M-sized blocks give O(F Z^-s₀) for the whole arithmetic progression with the normalized smooth weight. Sum the ≪|a| residue classes by triangle; their total is O(D Z^-s₀). The full common-size prefactor from §1 is restored afterwards. This is a genuine third signed average in d, while keeping the exact stationary real phase.

## 3. Transfer back to the actual smooth arc family

The §6 integer determinant/ordinary quadratic-root count is valid for fixed u,a and the d-independent common residual interval chosen in §1. Summing u averaged gcd and both actual b bands yields the same number of possible (u,v,w,b₁,b₂,r₁,r₂) as the old arc proof, with D in the formulas denoting the external d dyad and L≈Qη₀/D. In particular it can be used after the d progression sum, and a range |a|≈D/F still has O(D/F) values. We now pay D Z^-s₀ instead of D trivial denominator choices. The two stationary amplitude prefactors are the same as in §8, and their power-small errors are summed separately as stated. It follows that the normalized diagonal ratio in high detuning shells gains Z^-s₀ over the bound (9), namely
    ≪ X^ε Z^-s₀ [ sqrt(L) D²/(T K²)
                    + L^(3/2) D³/(T² K²) ]
plus power-smaller errors. No arbitrary product q mask or unrelated physical arc partition has been inserted.

Let Bcal be the genuine smooth far outer multiplier. At full width L≈Q/D the old ratio is ≪ Bcal D^(3/2)/sqrt Q. The new high-detuning estimate suffices uniformly through
    D ≲ Q^(1/3) Bcal^(-2/3) Z^(s₀/3),
up to fixed constants and arbitrarily small absorbed exponent margins. Indeed the old ratio at that D is at most Z^(s₀/2), while the new signed d gain is Z^-s₀. Intermediate detuning shells η₀≤Z^-s₀ still satisfy the earlier bounds without d cancellation: in §8, their second term acquires η₀^(3/2), overcoming Z^(s₀/2), and the first term was already smaller at full width by K; near-natural and L≤V⁶ shells were previously power-small uniformly and survive this tiny D enlargement. The support conditions DK/F≪T and signed stationary validity remain true throughout the slightly enlarged range. Expanded low-denominator full-width arcs are mutually disjoint since their widths are O(1/(dQ)) and the reduced rational spacing is ≥1/(dd′), so a fixed smooth bump plus its exact complementary partition realizes this estimate simultaneously across the selected arc family. All dyadic and smooth partitions retain at most logarithmic losses.

At exact balance D reaches K^(4/3) times a tiny fixed power of Z; on the adjacent top one may take D≤Z^(4/3−2δ+s₀/3) with small margins. The important advance is not numerical cutoff tuning but a new contraction in the genuine post-stationary signed d average. Generic substantially larger denominators, especially of size near Q, are not solved, and no global C3 bound changes.

Independent hostile review requested.
Independent Arithmetic FULL PASS: signed C_* and negative-a reciprocity, |H_*|≈|a|Q², stationary y_* independent d, d-independent central multiplicity count, total q/λ stationary error budget, f^(8) and six differencing exponents; N sqrt λ₂≥Z^.28−O(ζ), .27 uniform. Small detunings still safe at enlarged D, and high-detuning gain is valid only on the stated smooth d/arc families. No arbitrary sharp d or α masks, no global closure.

Independent Review14 second FULL PASS on the third signed direction, exact η stationary d-compatible action, reciprocity, residual sup window, smooth block partial summation, differencing construction, separate stationary errors and endpoint budget. Arithmetic and Review14 both independently verified the stated smooth arc family; generic high denominator unresolved.


## 4. Wider uniform contraction, without the DK/F small-residue cap

The same d-progression argument is not restricted to denominators near the low-denominator endpoint. It gives the contraction on the wider high-detuning shell family with F≲D≤Q and η₀≤2, provided
    L=Qη₀/D ≥ V⁶ Z^(10 s₀).
This condition already ensures D≪Q by a fixed power and is compatible with the genuine disjoint smooth rescaled arc partition for all such denominators. If summing over a family with varying D and η₀, use the same dyadic cutoffs; the bound below is per such shell, not an arbitrary sharp d subset.

The previous DK/F≪T condition was used solely to rule out both raw integer residuals r₁=r₂=0 in the zero cross-determinant branch. Those exact residuals are now removed directly by signed nonstationarity, without a divisor-size condition. Indeed, at r₁=r₂=0 the exact q continuous integral and η shell, before either Gaussian expansion, have normalized phase
    L_d y [s₁s₂+c₂s₁+c₁s₂]
       = L_d y [(s₁+c₁)(s₂+c₂)−c₁c₂].
Here y=η/η₀≈±1 and each c_i is bounded above and below in magnitude; the q variables s_i remain in fixed compact comparable positive intervals. This phase is uniformly nonstationary in (s₁,s₂,y). If both q partial derivatives are small, both s₁+c₁ and s₂+c₂ are small, and the y derivative is bounded away from zero by the nonzero c₁c₂ term; otherwise one q derivative is bounded away from zero. All phase derivatives are uniformly bounded on the compact box, and the amplitude has fixed-order normalized derivative costs O_j(V^j) including the t substitution. Repeated multivariable nonstationary integration by parts therefore bounds the normalized integral by O_j((V/L_d)^j), for every fixed j, uniformly. The exact finite q-Poisson factor is independent of these integration variables. Because L_d/V grows by a fixed power, the total such modes are negligible even against polynomial label counts. This deletion uses the actual signed joint q and detuning integration, not an assumption on the sign or magnitude of a divisor residue.

For zero cross determinant but nonzero residue pair the earlier line proof is unchanged: r_i=(b_i/g)r with r≠0, and the nonzero integer multiples of h count gives O(X^ε H g/K). The nonzero determinant branch is unchanged as well. Thus §6 of the prior arc note remains valid without DK/F≪T after the joint nonstationary branch just removed. The average over signed |u|≈T obeys Σ_u gcd(a,u)≪X^ε T for all nonzero polynomial-height a, not only |a|≪T: expand gcd(a,u)=Σ_{ℓ|a,u} φ(ℓ), restrict ℓ≤CT automatically, and count O(T/ℓ) multiples, giving O(T τ(|a|)). The raw label count is still independent of d on each η₀ and D dyad.

All d-progression estimates of §2 persist because |a|≈D/F and |H_*|≈|a|Q², true for this broader band as well: |r_i|≲X^ζ η₀ T is much smaller than |a| E|b_i|≈|a| T²K, and m,n=(a E b_j−r_j)/u≈|a|Q. The first stationary error relative to the retained signed q+λ amplitude is V³/sqrt L≤Z^(-5 s₀); the second relative error V^(5/2)/L is even smaller. Both are negligible relative to the actual d gain Z^-s₀ on the old positive arithmetic count.

Accordingly the uniform contraction of §3 holds on these wider high-detuning shells:
    ≪ X^ε Z^-s₀ [ sqrt(L) D²/(T K²)
                    + L^(3/2) D³/(T² K²) ]
for their normalized diagonal ratio, without DK/F≪T. This is a real saving even in substantially higher-denominator families, not a claim that they have reached the endpoint. At full Dirichlet shell width the bound still loses the large factor D^(3/2)/sqrt Q before this relatively small contraction. The small-detuning/high-denominator complement and a substantially stronger generic d/a/u signed average remain open.

Independent hostile review requested of this broader scope and exact deletion of the zero residue joint branch.

Independent Arithmetic and Review14 both FULL PASS on §4 wider uniform contraction: exact joint nonstationary deletion of r₁=r₂=0 before Gaussian, arbitrary polynomial a gcd average, remaining line counts, derivative and stationary error margins, and smooth arc scope. Generic high-denominator endpoint still open.


Root review: PASS for the exact d-compatible stationary action, signed reciprocity, d-independent residual multiplicity, elementary differencing contraction and nonstationary joint deletion in the higher-D extension. The result gives a genuine third signed factor in the actual smooth rescaled arc component, not a pointwise estimate on arbitrary physical q/d masks, and no full high-denominator or global conclusion.
