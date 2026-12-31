# Uniform anisotropic common-shift quadratic stationary reduction, including the corrected endpoint

Independently AI-audited research note, December 31, 2026. This extends the generic one-vs-three portion of the common shifted-square quadratic/Cayley reduction to the actual anisotropic balanced-adjacent harmonic box and the Fejér endpoint. It recovers the already identified corrected near-Korselt counting problem by a different exact geometry, and gives a uniform sparse exact-determinant sector. It does not prove the generic nonzero near-residual count.

## 1. Normalized anisotropic chart

Use the signed harmonic integral and correction from the direct signed transfer note, with H=A sqrt(N), s,t≈λ²N, r,n≈N, k≈K, j=n/k≈J0, N≈J0 K. We restrict to the actual one-positive-versus-three-negative branch and to dyadic supports with all positive comparison constants fixed. Assume λ≤1 and λ²N grows by a power, as it does on the balanced and sufficiently small adjacent rays. The two smaller root sizes are comparable to λ sqrt(N). On the Fejér endpoint block b, the n support has interval width O(bN), the weight is O(b), and normalized derivatives in that variable cost powers of 1/b; b=1 away from the endpoint and b≥1/J on the endpoint.

Write n_2=s=n+p+q, n_3=t=n+p+c, n_4=r=n+q+c. Near the harmonic equality √n−√r−√s−√t=0 the shifts p,q,c are all negative, with p≈−N, q,c≈−λN and |q−c|≪λ²N. At equality put p=−XY, q=−XZ, c=−YZ, where X=√r+√t, Y=√r+√s, Z=√s+√t. Thus
    X=R+U, Y=R−U, R≈sqrt(N), U=O(λ sqrt(N)), Z≈λ sqrt(N),
    Z±2U≈λ sqrt(N), 2R−Z≈sqrt(N).
These conditions also hold on a fixed enlarged near-root support. Indeed replacing n by (√r+√s+√t)² changes n and all shifts by O(W0/A) when |Δ|≪W0/H. This error is small relative to λ²N in our parameter ranges. Set
    v=(q+c)/2=−RZ, w=(q−c)/2=−UZ,
    n_*=(2R+Z)²/4=−p−v+U²+Z²/4.
The normalized map (ρ,υ,ζ)=(R/sqrt(N),U/(λ sqrt(N)),Z/(λ sqrt(N))) to
    (p/N,v/(λN),w/(λ²N))=(−ρ²+λ²υ²,−ρζ,−υζ)
is a smooth local diffeomorphism with uniform bounded inverse derivatives across the compact supports; its Jacobian is bounded away from zero since ρ,ζ≈1 and ρ²−λ²υ²≈1. The positive-root formulas from the common shifted-square note therefore recover the unique n_* on this branch. In particular the initial perturbation O(W0/A) in the shifts changes n_* by O(W0/A): this also follows directly by differentiating its rational formula using q/c=1+O(λ). All four shifted roots stay in the stated boxes. The derivative of Δ(n)=√n−√(n+p+q)−√(n+p+c)−√(n+q+c) at n_* is negative of size 1/(λ sqrt(N)), and Δ''≪1/(λ³N^(3/2)) near it. Hence
    |n−n_*|≪λ W0/A.
The absolute shift-volume scale is λ³N³: |Jac(X,Y,Z→p,q,c)|=2XYZ≈λ N^(3/2), and dR dU dZ has volume λ² N^(3/2). The same scale bounds the number of lattice shift triples when λ²N exceeds a fixed constant.

## 2. Common-n Poisson and error on the actual harmonic amplitude

The evaluated correction before this reduction is e(−2j sqrt(r) ψ*/ω), where u=√(s/n), v_0=√(t/n), φ=1−u−v_0 and ψ*=u+v_0+u v_0/φ. In this one-vs-three box φ≈1, u,v_0≈λ. Let U0=1+Nλ/(kA), a bound for the correction and its ordinary normalized derivatives (and radial derivatives) on the box; the derivative bounds of the exponential cost fixed powers of U0. On a b endpoint block its n cutoff is restricted as above. The compact dyadic weights otherwise have uniformly bounded normalized seminorms. This argument concerns the actual coupled smooth correction, not separated arbitrary Fourier weights.

By repeated radial integration by parts the portion |Δ|>W0/H is negligible upon taking W0=X^η U0 for a sufficiently small fixed η and enough integrations. The total original correction-derivative cost does not force widening beyond W0. On the near strip freeze the amplitude at n_* and linearize Δ around n_*. The phase error after factoring H is O(W0²/(AλN)). The smooth amplitude error is bounded by O(b U0 W0/(AλN)+λ W0/(AN)); the second term accounts for a derivative of the endpoint factor of size O(b)/(bN), rather than silently treating it as an ordinary scale-N derivative. These bounds hold also for the evaluated correction before radial Poisson. There are O(1) possible integer n per shift triple if λ W0/A≪1, as on the stated rays. Expand the divisor mask Σ_{ell mod k} e(ell n/k)/k; its total absolute weight over k≈K is O(K). Summing all errors and b blocks thus costs at most
    X^ε H λ² N² K W0²/A
(up to an absorbable log and constants), before the outer harmonic prefactor A/(J N^(3/2) λ³). Relative to the sufficient main target A³K/(Jλ²) this is O(X^ε Nλ W0²/A²), a power saving on balanced and sufficiently small adjacent rays. The linearized tails may be extended smoothly since n_* remains well inside the enlarged positive root boxes.

For a fixed k, ell/k=theta, exact common-n Poisson as in the balanced note yields κ=h−theta<0, d=−κ≈A/λ, phase e(d n_*), prefactor |Δ'(n_*)|^(-1)≈λ sqrt(N), and the original radial amplitude evaluated at
    ω=d/|Δ'(n_*)|.
The correction therefore becomes exactly e(C(X,Y,Z)), homogeneous of degree two in X,Y,Z for fixed d,k; this is because n_*, j scale quadratically, sqrt(r) and ω linearly, and ψ* is degree zero. Its normalized angular/radial seminorms cost O(U0) for the phase C itself. The Fejér endpoint amplitude still depends on n_*=N(ρ+λζ/2)², hence on the single linear radial coordinate τ=ρ+λζ/2.

## 3. Shift Poisson, uniform normalized matrix, and curvature

The shifts p,q,c are the two cosets Z³ and (Z+1/2)³ with the same post-n-Poisson weight and phase. Poisson them with labels ℓ_p,ℓ_q,ℓ_c. The sum of coset characters is exactly 1+(−1)^(ℓ_p+ℓ_q+ℓ_c); all odd total labels cancel. This cancellation is valid because the original divisor mask is only on n, and all other weights are identical smooth functions on both cosets. Retained labels have even total and a fixed factor two.

The quadratic raw phase is d n_*−ℓ_p p−ℓ_q q−ℓ_c c, or one-fourth the quadratic form in X,Y,Z with equal diagonal d and offdiagonals x=d+2ℓ_p, y=d+2ℓ_q, z=d+2ℓ_c. Write
    a_0=d+ℓ_p, b_0=d+ℓ_q+ℓ_c, c_0=ℓ_q−ℓ_c, Λ=N d λ²≈AλN.
Using n_*=−p−v+U²+Z²/4 and the normalized shift diffeomorphism, remote labels outside
    |a_0|≪dλ², |b_0|≪dλ, |c_0|≪d
are negligible by repeated normalized integration by parts, provided bΛ grows by a power (the cutoff derivative costs ≤1/b and correction phase derivatives are O(U0)≪Λ). The same applies to any retained label whose normalized raw gradient is bounded below by ε Λ across the support, for sufficiently small fixed ε: the total phase gradient remains comparably large. Derivatives of the normalized raw phase and C are controlled at their respective scales, and repeated integrations yield arbitrarily small polynomial-height-summable errors.

The raw normalized quadratic form matrix (phase N/4 times its form) is
    tilde B=[[4a_0,0,2λb_0],
             [0,−4λ²ℓ_p,2λ²c_0],
             [2λb_0,2λ²c_0,λ²d]].
It is obtained by congruence from B under X=R+U,Y=R−U and scaling U,Z by λ; hence det tilde B=4λ⁴ det B. All entries are O(dλ²). Let A0=a_0/(dλ²), B0'=b_0/(dλ), C0=c_0/d. The scaled matrix tilde B/(dλ²) is
    [[4A0,0,2B0'],[0,4−4λ² A0,2C0],[2B0',2C0,1]].
For a normalized support vector (ρ,υ,ζ), the three linear equations setting this matrix times the vector to zero have coefficient determinant −16ζ(ρ²−λ²υ²), bounded away from zero. Thus at a point of normalized raw gradient ≤εΛ, the three scaled labels differ by O(ε) from the exact positive-null-vector labels. The exact labels satisfy
    (1+x/d)=(Z²−(X−Y)²)/(2XY)≈λ²,
    c_0/d=(y−z)/(2d)=−U(4R²−Z²)/(2(R²−U²)Z)=−2U/Z+O(λ²),
with |2U/Z| bounded away from 1. For small λ this gives bottom two-by-two principal minor ≍(dλ²)² and positive trace, so two positive eigenvalues ≍dλ². The same conclusion for λ bounded away from zero follows by the fixed compact triangle case (its positive rank-two matrix has kernel R coordinate bounded below in the transformed variables). In particular the approximate positive-null region stays away from all nine Cayley lines, even though x/d approaches −1 at rate λ².

The graph solving det=0 in the A0 coordinate is
    A0(1−λ² A0−C0²)=B0'²(1−λ² A0).
On the exact support A0≈1, |B0'|≈1, |C0|<1 with compact margins for uniformly small λ, so the first root is simple and its implicit graph g_λ(B0',C0) is uniformly smooth. As λ→0 it tends in smooth norm to B0'²/(1−C0²), whose Hessian determinant is 4 B0'²/(1−C0²)^3>0. Thus after the anisotropic normalization there is a fixed uniform nonvanishing-curvature family. It gives near graph error
    |a_0−dλ² g_λ(b_0/(dλ),c_0/d)|≪W/N
when |det B|≪W d²/N. For λ bounded below work instead with the original fixed compact graph; the comparable-scale conclusions agree. The rescaled numerator lattice has different mesh in each coordinate, and d is rational with the Farey twist. Uniform curvature in itself does not supply the missing anisotropic weighted lattice count.

## 4. Joint angular stationary phase and radial endpoint

In the small-gradient sector choose the exact rank-two matrix B^0 by varying ℓ_p alone to the nearby graph root. This is possible for all compact triangle λ: ∂_{ℓ_p}det B^0=4(yz−dx) is comparable to d² by the null-vector formulas (or the positive cofactor expression below); the scaled graph is uniformly simple. Write δℓ=ℓ_p−ℓ_p^0 and E=N δℓ. Small-gradient localization gives |E|≪ε Λ. The normalized positive null vector of tilde B^0 lies in the enlarged compact support. Choose its normalization v_* so that L(v_*)=1, where L(ρ,υ,ζ)=ρ+λζ/2. In normalized coordinates write the vector as τ(v_*+y), y in the two-dimensional plane ker L, and τ≈1. On ker L the restriction of tilde B^0 has two positive eigenvalues comparable to dλ², uniformly: the full matrix is positive rank two, and L is separated by a fixed angle from annihilating its null line. This radial chart has smooth uniformly bounded Jacobian on the relevant supports; the plane basis can be chosen orthonormal and changes preserve the seminorm estimates.

The total phase, including the evaluated correction, becomes exactly τ² F(y). Here F consists of the raw B^0 transverse quadratic of Hessian size ≍Λ, the additional raw term E times a uniformly smooth quadratic angular function G (G(0)=X_*Y_*/N≈1), and the normalized correction C with derivatives O(U0). On a fixed enlarged angular neighborhood of y=0 all root deficiencies retain positive compact margins, hence this latter phase is smooth. Since |E|≪εΛ and U0=o(Λ), the total angular Hessian is positive definite comparable to Λ. A unique angular critical point y_* exists near zero by the inverse contraction argument applied to the positive quadratic Hessian and the smooth perturbation. It satisfies
    |y_*|≪(|E|+U0)/Λ,
    F(y_*)= E G(0)+C(v_*)+O((|E|+U0)²/Λ).
One may choose a fixed small neighborhood, with smooth angular localization, and use angular integration by parts outside it; strict positive Hessian and the displayed gradient bounds give negligibility there. If the critical point is outside the amplitude support, smooth zero extension applies. The angular critical point is independent of τ by homogeneity.

Apply ordinary uniform two-dimensional stationary phase to the angular integral with parameter Λτ² and normalized phase F/Λ. Its leading factor is Λ^(-1); all higher terms have further inverse powers Λ and uniformly bounded angular symbol derivatives. After extracting e(τ² F(y_*)), their τ derivatives at scale b are bounded by O(b) times these powers: the only narrow cutoff is n_*=Nτ², independent of angle, and all remaining smooth amplitudes have bounded ordinary seminorms. Thus the potentially large correction is not left in the radial symbol. Choose the stationary expansion order large enough that errors are negligible after all polynomial-height label sums; derivatives in the angular integration do not hit the narrow radial cutoff. On the radial interval of length O(b) the weight is O(b); repeated integration by parts in e(τ² F(y_*)) gives
    ≪_D (λ³N³/Λ) b² (1+b |F(y_*)|)^(-D)
      = (λ²N²/A) b² (1+b |F(y_*)|)^(-D)
for the shift integral after the common n prefactor is factored out. This is uniform under the parameter margins stated below. No correction Fourier separation or artificial U0 widening of the final shell is used.

It suffices by dyadic integration to retain b |F(y_*)|≤W with W between 1 and X^η (larger W tails are negligible, using arbitrary expansion/integration orders). The critical-value formula first implies |E|≪U0+W/b because G(0)≈1 and ε is small. Consequently its error O((|E|+U0)²/Λ) is o(W/b) when
    b U0²/(Λ W)+U0/Λ+W/(bΛ)=o(1).
These conditions hold uniformly on the relevant rays: Λ=AλN; at b=1/J and N≈JK, bΛ≈AλK grows by a large power; U0≤1+Jλ/A. In the balanced case U0=O(1), and along the adjacent ray U0≪T^(δ/2). Take fixed η sufficiently small, then adjacent δ sufficiently small. All linearization and tail conditions above also hold there. If the dyadic parameters are outside these margins, no corresponding uniform claim is made.

## 5. Exact harmonic correction to the Cayley determinant

Evaluate on the positive null line of B^0. To avoid confusion with the large coordinate R, write the actual positive roots for this line as r0=√r, s0=√s, t0=√t, L0=r0+s0+t0. Put Q_r=r0 s0+r0 t0+s0 t0, P_r=r0 s0 t0; then X=r0+t0, Y=r0+s0, Z=s0+t0 and XYZ=L0 Q_r−P_r. At this line,
    |Δ'(n_*)|=(Q_r/P_r−1/L0)/2,
    r0 ψ*=Q_r/L0.
Hence the exact common-n-Poisson-evaluated correction is
    C=−2(L0²/k) r0 ψ* |Δ'|/d
     =−Q_r XYZ/(k d P_r).
The raw perturbation away from B^0 is exactly δℓ XY since only ℓ_p was varied. Thus Section 4's radial shell is
    |δℓ−Q_r Z/(k d P_r)|≪W/(bN).
The shift is degree zero, independent of null-vector scale.

The cofactor matrix adj B^0 has rank one and equals γ (X,Y,Z)(X,Y,Z)^T, with
    γ=4d² L0 P_r/(X²Y²Z²).
Indeed its (3,3) entry is d²−x²; the cosine law and Heron formula for the triangle with sides X,Y,Z give d²−x²=4d² L0 P_r/(X²Y²). Since only x changes by 2δℓ, the determinant derivative is 4γ XY. Its value times the correction shift above is exactly
    (4γ XY) Q_r Z/(k d P_r)=16d L0 Q_r/(k XYZ).
For the Hadamard coordinates U_i=d±x±y±z as in the Cayley note the exact null-line values are
    U_1^0=−4d P_r/(XYZ),
    U_2^0=4d s0 t0 L0/(XYZ),
    U_3^0=4d r0 s0 L0/(XYZ),
    U_4^0=4d r0 t0 L0/(XYZ).
These are obtained by substituting the three cosine-law offdiagonals and expanding, or by the half-angle identities for the triangle. Write S_d^0=U_2^0+U_3^0+U_4^0=4d L0 Q_r/(XYZ). Therefore the determinant correction is exactly 4S_d^0/k. The determinant quadratic remainder from varying x is O(d δℓ²); using |Nδℓ|≪U0+W/b and the conditions of Section 4 makes it negligible compared with d² W/(bN). Replacing S_d^0 by the actual S_d=U_2+U_3+U_4 costs O(|δℓ|/k) in the determinant correction, likewise negligible. Thus the exact resulting shell is
    |4k det B−16 S_d|≪W k d²/(bN).

On the graph U_2^0≈dλ≈A, U_3^0,U_4^0≈d≈A/λ and −U_1^0≈dλ≈A. Perturbing ℓ_p changes them by O(|δℓ|), negligible relative to A on the significant shells; these signs/scales persist. Since retained shift labels have even total, the actual
    a_d=U_2/4=(ℓ_p−ℓ_q−ℓ_c)/2,
    b_d=U_3/4=(−ℓ_p+ℓ_q−ℓ_c)/2,
    c_d=U_4/4=(−ℓ_p−ℓ_q+ℓ_c)/2
are positive INTEGERS with those scales. Also m_d=−k U_1/4=k(a_d+b_d+c_d−d) is a positive integer (kd is integer), of scale kA. Inverting the linear equations recovers the three ℓ labels and d from a_d,b_d,c_d,m_d,k, and d plus k recovers the unique h,ell for the one-vs-three sign convention. Thus there is bounded multiplicity with the same weight 1/k. The identity e_3(U)=4 det B turns the last shell, upon division by 64, exactly into
    |k a_d b_d c_d−m_d(a_d b_d+b_d c_d+c_d a_d)−(a_d+b_d+c_d)|
       ≪ W k (a_d b_d+b_d c_d+c_d a_d)/(bN),
since that quadratic sum is comparable to d².

This is precisely the same integer corrected near-Korselt residual as in the direct signed four-variable transfer, including the correction coefficient 1 and the anisotropy. No coprimality or prime conditions on these dual labels follow. Multiplying the angular-radial bound by λ sqrt(N) from common n and by the original outer prefactor A/(J N^(3/2) λ³) gives N/J times b² times the weighted count in this shell. Hence the existing sufficient near-Korselt counting lemma would imply the same signed global estimate, with the same endpoint b/W summation. This different geometric derivation is not a proof of that missing count.

## 6. Uniform exact rank-two sector

Finally, exact det B=0 in the preceding compact stationary region excludes all nine Cayley lines even as λ→0: x/d=−1+Θ(λ²) and y,z/d remain uniformly inside (−1,1) for small λ; the comparable λ range follows the compact balanced triangle graph. The rank-two rational-denominator count of the common quadratic/Cayley note applies with height d≈A/λ, not A. After primitive normalization the reduced denominator divides a fixed nonzero gcd of coordinate differences; its weight cancels against the scale multiplicity exactly as before. Heath-Brown's Cayley primitive count gives weighted label mass O(X^ε A/λ), without dropping the rational twists or assuming pairwise coprimality. For this sector we can ignore any additional radial cancellation from the correction, using the bound b² λ²N²/A. Multiplying through the common n and original outer prefactors and summing b costs
    O(X^ε A N/(J λ)),
a factor Nλ/(A²K) below the sufficient A³K/(Jλ²) target. At balanced or small adjacent scales this is power-small. The exact determinant sector is therefore covered uniformly even with narrow endpoint and correction. Near nonzero determinants, including the significant shifted shell in Section 5, remain unproved.


Independent mathematical audit: FULL PASS of Sections 1–6, including anisotropic normalization, parity cancellation, angular stationary phase with radial endpoint, exact evaluated correction via Heron cofactors, integer recovery and the uniform exact Cayley rank-two sector. External human peer review pending. This returns the known corrected near-Korselt problem and does not solve its generic count.
