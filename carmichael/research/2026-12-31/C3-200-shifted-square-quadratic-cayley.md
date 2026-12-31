# Common shifted-square conic, ternary quadratic reduction, and Cayley rank-two counts

Independently AI-audited analytic research, December 31, 2026. This gives a new exact generic balanced-scale stationary reduction for signed four-root configurations, a fixed-curvature bound for untwisted integer matrix labels, and a power-sparse exact rank-two sector for the actual single rational twist. It does NOT estimate the generic nonzero determinant with rational twist, nor the full anisotropic/hard-endpoint transfer.

## 1. Symmetric common shift and exact root

Write four integers as
    n_1=n, n_2=n+p+q, n_3=n+p+c, n_4=n+q+c.
The inverse shifts are p=(n_2+n_3−n_4−n_1)/2 and cyclic variants; p,q,c are either all integers or all in Z+1/2. Split into the two parity lattice cosets. Put
    L_0=pq+cp+cq,  R=L_0²+4pqc n.
For nonzero pqc, the common algebraic root candidate is
    n_* = −L_0²/(4pqc)
         =−(pq/c+cp/q+cq/p)/4−(p+q+c)/2.
All four shifted values have numerators that are signed-linear-square variants of L_0: e.g.
    −4pqc(n_*+p+q)=(pq−cp−cq)²,
    −4pqc(n_*+p+c)=(pq−cp+cq)²,
    −4pqc(n_*+q+c)=(pq+cp−cq)².
At an actual n, all four share the same residual R when their corresponding squares are added to 4pqc n_i. These polynomial identities are exact; equality of the desired signed square roots requires the correct sign branch.

We work in the balanced compact region n_i≈N (fixed positive comparison constants), A≫1, A≲N, H=A√N, with smooth normalized weights. For the one-positive-versus-three-negative signed phase
    Δ(n)=√n−√(n+p+q)−√(n+p+c)−√(n+q+c),
near equality at |Δ|≲W/H (W≤a sufficiently small fixed power) forces n to be the largest root square and p,q,c all negative of size ≍N: replace n by (√n_2+√n_3+√n_4)², differing from n by O(W/A), and expand the three half-integer shifts; each is minus one of the smaller n_i minus the three positive root products. Therefore put
    p=−XY, q=−XZ, c=−YZ,
    X=√(−pq/c), Y=√(−pc/q), Z=√(−qc/p),
where X,Y,Z≈√N and all three triangle deficiencies Y+Z−X, X+Z−Y, X+Y−Z are ≍√N. At exact equality this follows from X,Y,Z being the three pairwise sums of the smaller roots, and the near case follows by the O(W/A) perturbation and smooth formulas on the compact region. The root is
    n_*=(X+Y+Z)²/4,
and the other three are (−X+Y+Z)²/4, (X−Y+Z)²/4, (X+Y−Z)²/4. Strict triangle inequalities give exactly the desired one-versus-three equality. In these compact conditions the root derivative d_*=Δ'(n_*) is negative with |d_*|≈N^(−1/2) (the reciprocal of the largest root minus three smaller reciprocal roots, each comparable), and |Δ''|≪N^(−3/2). Thus near |Δ|≲W/H implies |n−n_*|≪W/A, and Taylor linearization Δ(n)=d_*(n−n_*)+O((n−n_*)²/N^(3/2)) is uniform.

For an ordinary two-versus-two fourth moment one may separately restrict to the generic nondegenerate sign branch p,q>0,c<0 and X,Y,Z as above but with p=XY,q=XZ,c=−YZ, X>Y+Z by a fixed √N margin. Then n_*=(X−Y−Z)²/4 and the other three are (X+Y+Z)²/4, (X+Y−Z)²/4, (X−Y+Z)²/4; the two-versus-two equality holds there and d_* is positive ≍N^(−1/2) by the identity
    d_*=8XYZ/[(X²−(Y+Z)²)(X²−(Y−Z)²)].
The following integer-label argument works in either such fixed generic compact branch. No assertion that all two-versus-two degeneracies are covered is made.

## 2. Poisson common n and transform shifts to a ternary quadratic form

Consider a signed integral of the form Σ_{n,p,q,c}∫ smooth_weight e(ω Δ(n)) dω, ω≈H, with uniform normalized smooth seminorms in n_i/N,ω/H on the stated balanced generic branch. It may retain any bounded smooth evaluated correction, including the balanced harmonic correction, in its generally complex amplitude. For the ordinary untwisted case all integer variables have smooth weights; for the actual single divisor-weighted n expand its mask as Σ_{k~K} k^(-1) Σ_{ell mod k} e(ell n/k), with n/k and k smooth. This is a smooth b=1, ordinary k-block argument; narrow Fejér or hard k-endpoint derivative scales are not silently treated as uniform. Throughout this note the hard scales are balanced or fixed comparable; no anisotropic λ-power uniformity is asserted.

The radial smooth integration permits restricting |Δ|≤X^η/H with arbitrarily small fixed η and negligible tails, by integration by parts. On this near strip each shift triple has O(1) possible integer n since width O(X^η/A) is small in the hard regime. Freeze the smooth amplitude at n_* and replace Δ by d_*(n−n_*). The pointwise phase and normalized amplitude errors are O(X^(2η)/(AN)) after factoring H. The trivial number of shift triples is O(N³); in the one-weighted case the absolute Fourier-mask sum costs O(K). Thus total error ≪H N² (K/A) X^(2η), negligible at the balanced K≪A by a power (untwisted omit K). Off-shell tails for the linearized kernel are likewise negligible. The compact generic conditions and positive smooth radial support justify zero extension; root branch boundaries are separated by fixed normalized margins.

Poisson in common n is exact after this linearization. Write θ=ell/k for the single twist, θ=0 untwisted. With Fourier convention hat w(ξ)=∫w(t)e(−ξt)dt, the transform of H hat w(−H d_*(n−n_*)) at ξ is |d_*|^(−1)w(ξ/(H d_*))e(−ξ n_*). The same holds when the frozen smooth radial weight depends on shifts. Thus the n summation gives dual labels h∈Z with κ=h−θ of the sign of d_* and |κ|≈A, phase e(−κ n_*), and amplitude ≍√N with smooth normalized dependence on shifts and κ/A. For the one-versus-three case d_*<0, hence κ<0 and the phase is positive |κ|n_*.

Now Poisson the three shifts p,q,c on either parity coset; the half-integer coset contributes only unit phases on dual labels. Remote shift-dual integers outside O(A) are negligible by repeated integration by parts, since n_* is homogeneous of degree one and has bounded normalized derivatives on the compact shift/N region and |κ|≈A. The phase for fixed labels is
    −κ n_*−ℓ_p p−ℓ_q q−ℓ_c c,
with integer ℓ_p,ℓ_q,ℓ_c of size O(A). (A twist only on common n introduces no separate p,q,c linear modulations.)

Change real variables to X,Y,Z above, all ≍√N, Jacobian absolute 2XYZ. The phase becomes a ternary quadratic form; multiplying by a fixed factor 4 and overall sign gives a symmetric matrix B with equal positive diagonal d=|κ|≈A, all off-diagonal entries O(A). In the one-versus-three all-negative shift branch it is explicitly a rank-one diagonal-carrier term d·11^T plus a zero-diagonal integer off-diagonal matrix (entries ±2ℓ labels, according to the overall sign). In the two-versus-two branch the rank-one carrier uses sign vector (1,−1,−1), still with equal diagonal d. For θ=0 all equal-diagonal entries are integers. For the single twist, after the harmless sign conjugation if needed, offdiagonals differ from the rational d by integers, hence have the same reduced denominator divisor and congruence after clearing denominators.

## 3. Uniform quadratic integral bound and curvature surfaces

Write B=[[d,x,y],[x,d,z],[y,z,d]]. A nonnegligible shift integral requires some normalized positive vector (X,Y,Z)/√N on the branch to have B times that vector small relative to A; otherwise its quadratic gradient is bounded below by a fixed multiple of A and repeated integration by parts after scaling gives arbitrary inverse powers of AN. At an exact positive null vector, solving the three linear equations gives
    x/d=−(X²+Y²−Z²)/(2XY),
    y/d=−(X²+Z²−Y²)/(2XZ),
    z/d=−(Y²+Z²−X²)/(2YZ).
The same holds with O(η) errors for gradient ≤η A by invertibility of the three-equation system for the offdiagonals (all X,Y,Z normalized bounded away from zero). Thus one-vs-three strict triangle branch has all |x/d|,|y/d|,|z/d|<1 with uniform margins; the two-vs-two X>Y+Z branch has x/d,y/d<−1,z/d>1 with uniform margins. In either case a principal two-by-two minor d²−x² has magnitude ≍A², and operator norm O(A) gives two eigenvalues of magnitude ≍A. A rank-one-like matrix cannot have small gradient on these supports.

For such matrices orthogonally diagonalize the real quadratic phase in normalized coordinates. Smooth stationary phase in its two large eigen-directions gives a factor (AN)^(-1), while the change of variables and normalization supply volume scale N³. Along the remaining direction the stationary-evaluated support is away from zero, since the original positive X,Y,Z support is away from zero and we set the other two coordinates to zero. Integration by parts in that remaining coordinate gives arbitrarily rapid decay if N times the small eigenvalue is large. The third eigenvalue has magnitude comparable to |det B|/A². Thus the integral is bounded by
    ≪_D (N²/A)(1+N|det B|/A²)^(-D)
plus an arbitrarily small polynomial-height-summable remainder. This follows from the ordinary uniform quadratic stationary phase expansion in the two fixed large directions (orthogonal changes preserve seminorms) and smooth zero extension; no derivative of eigenvectors as labels vary is used. Outside the small-gradient matrix sector use the preceding nonstationary bound. Rank-defective exceptional matrices outside the compact branch are not included.

The determinant-zero surface in normalized u=x/d,v=y/d,w=z/d is
    1+2uvw−u²−v²−w²=0.
In the one-vs-three triangle branch, |u|,|v|,|w|<1 and the relevant graph is
    w=f(u,v)=uv−√(1−u²)√(1−v²).
Indeed u,v,w are negatives of the cosines of the three strict triangle angles. Put s=√(1−u²),t=√(1−v²). Direct differentiation gives
    det Hess f=[1−(st−uv)²]/(s²t²)>0
uniformly on the compact branch, since st−uv is the cosine of the remaining angle up to sign, bounded away ±1. In the two-vs-two branch use u'=−u>1,v'=−v>1 and
    w=u'v'+√(u'²−1)√(v'²−1).
The plus sign follows by expanding the null-vector formulas: w−u'v'=[(X²−(Y+Z)²)(X²−(Y−Z)²)]/(4X²YZ)>0. With s=√(u'²−1),t=√(v'²−1), the Hess determinant is [1−(st+u'v')²]/(s²t²)<0, uniformly nonzero. Both are fixed compact smooth nonvanishing-curvature graphs.

If |det B|≤W A²/N in the small-gradient sector, the correct graph root remains uniformly separated from the other root, because ∂det/∂z=2xy−2dz has magnitude ≍A² on this branch. Thus
    |z−d f(x/d,y/d)|≪W/N
(with u',v' convention in the other branch). For θ=0, d,x,y,z are integers of scale O(A), d≈A. Apply Jing-Jing Huang, The density of rational points near hypersurfaces (Duke Math. J. 169 (2020), primary arXiv:1711.01390, Theorem 1 or its graph form): for a fixed compact nonvanishing-curvature graph in R³, points with denominator≤O(A) and vertical numerator error δ have count ≪δ A³+A² exp(O(√log A)). The graph here is fixed independently of A, no growing dilation. For W/N small this gives O_ε(X^ε (A³ W/N+A²)) labels. For W/N bounded below use the trivial O(A³(1+W/N)) choices, which fits the same bound with constants. Summing dyadic W against rapid decay, A≲N, shows O_ε(X^ε A²) weighted label mass. Multiplying by the common-n √N factor and shift integral N²/A yields
    O_ε(X^ε A N^(5/2))=O_ε(X^ε H N²).
This is a rigorous generic integer-label ordinary signed estimate (a new proof within this smooth compact sector, not a needed new ordinary L4 result). It does not apply unchanged to rational d=h−θ, nor to narrow anisotropic weights.

## 4. Exact determinant zero with the actual single rational twist

Even for rational d, exact genuine rank two in the same compact branch is very sparse. The equal-diagonal determinant is
    det B=d³+2xyz−d(x²+y²+z²).
The invertible Hadamard linear change
    U=(d+x+y+z, d+x−y−z, d−x+y−z, d−x−y+z)
satisfies e_3(U)=4 det B, by expansion. Thus det B=0 is Cayley's cubic surface. Heath-Brown, The Density of Rational Points on Cayley's Cubic Surface (primary arXiv:math/0210333, Theorem) gives O(B_0(log B_0)^6) primitive integral rational point representatives of height B_0 off its nine lines. The six lines with two U_i=0 force some offdiagonal equal ±d, excluded by either compact branch; the three opposite-pair-sum lines force d=0, excluded. The linear change and inverse have fixed denominators and comparable heights; primitive normalization loses only absolute factors. Hence the same O_ε(B_0 X^ε) primitive bound applies to our branch.

For the one-vs-three actual single twist, let d=n'/d_0 in lowest terms (d>0, d_0≤O(K), gcd(n',d_0)=1), and x,y,z differ from d by integers. Multiplying the matrix labels by d_0 gives an integer vector with entries all congruent to n' modulo d_0. Divide their gcd g, necessarily coprime to d_0, to obtain primitive v=(D,X',Y',Z') of height B_0 and X',Y',Z'≡D mod d_0. Thus d_0 divides the fixed nonzero gcd of their differences (nonzero since the all-equal rank-one point is excluded). There are divisor-many d_0 per fixed primitive v. The original scale d≈A (and compact offdiagonal ratios) requires g≲A d_0/B_0, with no additive endpoint: positive g exist only if this ratio is at least an absolute positive constant. For fixed reduced fractional twist θ of denominator d_0, the sum of actual weights 1/k over k≈K multiples of d_0 is O(1/d_0); the corresponding ell for that k is unique. Given v,d_0,g, the rational d determines h and its fractional theta (up to harmless sign/endpoint conventions) and the integral offdiagonal differences determine the three Poisson integers. Hence the weighted multiplicity per primitive v for a fixed d_0 is O(A/B_0), and divisor-many d_0 cost X^ε.

Sum dyadic B_0≲A K using the Cayley primitive point theorem. The weighted exact rank-two matrix label mass is consequently
    ≪_ε A X^ε.
Even a coarser O(A K X^ε) bound obtained by dropping the congruence restriction and counting all integer multiples after scaling a k-block would suffice; the gcd argument gives the stronger estimate. The generic compact branch excludes rank one by its two-by-two principal minor margins. Combining with the same stationary integral bound, the exact determinant twist sector costs only O_ε(X^ε N^(5/2)), below the desired HN² by factor A.

This count is for determinant exactly zero. The needed nonzero rational determinant shell has tolerance |det B|≲A²/N (or, after multiplying by the reduced denominator and using the rank-one identity, an integer residual of scale d_0 A²/N). Heath-Brown's exact surface theorem does not count those nearby rational labels. Nor does the integer-denominator Huang argument lose no factor when the denominator is a rational h−theta. The main weighted near determinant problem remains open.

## 5. Weighted Huang transform and exact return cycles (obstruction, not weighted solution)

In the one-vs-three sign convention of Section 2, the quadratic phase multiplied by 4 has x=d+2ℓ_p, y=d+2ℓ_q, z=d+2ℓ_c. Thus the fixed curved graph can equally be written
    ℓ_c = d f_0(ℓ_p/d,ℓ_q/d)
where f_0 is obtained from the preceding f by fixed affine changes of both input and output. On sufficiently small fixed compact patches its Hessian is nondegenerate, the Legendre map is a diffeomorphism, and its dual Hessian is nondegenerate. The actual normalized shift phase is
    F = d n_*(p,q,c) − ℓ_p p − ℓ_q q − ℓ_c c.
At rank two it is stationary in the three shift coordinates and has F=0 by homogeneity. Implicit differentiation of F=0, allowing the stationary coordinates to vary (their coefficients vanish), gives
    ξ=∂_u f_0=−p/c, η=∂_v f_0=−q/c,
    u=ℓ_p/d, v=ℓ_q/d.
Consequently the Legendre dual satisfies the exact identity
    f_0*(ξ,η)=ξu+ηv−f_0(u,v)=−n_*/c
             =(ξη−ξ−η)²/(4ξη).
Here ξ,η are both negative on this branch, compactly bounded away from zero. The last equality follows directly from the expression for n_* in Section 1, substituting p=−ξc and q=−ηc. In particular f_0*>0 is uniformly bounded away from zero on the fixed patches. For dual integer labels j,u_1,v_1 the phase
    Λ = j f_0*(u_1/j,v_1/j)
      = (u_1 v_1−j u_1−j v_1)²/(4j u_1 v_1)
is exactly a shifted-square rational function of the original common-shift type. This is a geometric return, not a new generic small-residual estimate.

To see the arithmetic issue, consider a positive graph-count majorant with smoothly truncated d≈A and first two numerator labels, rational d=h−θ, and the Farey weights Σ_{k~K} k^(-1) Σ_{ell mod k} with θ=ell/k (a sign reversal of theta is harmless). Write δ for the vertical numerator tolerance; the desired balanced scale is δ=1/N, N≈AK. Use a smooth periodic majorant with Fourier coefficients ≪_D δ(1+|j|δ)^(-D). Its j=0 contribution is O(δ K A³), the required A² at δ=1/N. For j≥1, Poisson in the first two numerator labels and stationary phase on fixed small curved patches yield factor d/j and dual labels |u_1|,|v_1|≍j, with phase e(−dΛ), Λ as above. The amplitudes are smooth in d/A and the normalized dual labels. The next stationary phase term is O(j^(-2)) per mode, since the input integral scale d² has leading factor (jd)^(-1) and next factor (jd)^(-2). Absolute summation of this error over O(j²) labels, all d and Farey weights, and the rapidly decaying Fourier coefficients costs at most O(AK), below A² at balance. Remote modes are negligible by smooth localization.

There is an exact useful simplification of the leading d average when the positive majorant amplitudes depend only on d, not separately on h or theta. Factor out A/j, write the remaining d weight as Φ(d/A) for a uniformly smooth compact Φ, and use Poisson in h:
    Σ_{k~K} 1/k Σ_{ell mod k} Σ_h Φ((h−ell/k)/A)e(−(h−ell/k)Λ)
       = A Σ_{l∈Z} R(l) hat Φ(A(Λ−l)),
    R(l)=#{k~K:k divides l}.
There is no approximation in this identity. On the fixed Legendre patches Λ≈j>0; l=0 is remote and Schwartz decay absorbs its exceptional weight R(0)≈K. Every other R(l) is divisor-bounded at polynomial height; remote l are again negligible. Thus the previous K weight disappears from the nonzero nearby dual Fourier modes, at the price of a divisor weight on the vertical dual numerator.

The remaining unsigned bound, however, is insufficient. On j≈J the ordinary fixed-surface Huang upper estimate bounds the weighted near-dual labels by X^ε(J³/A+J²), after dyadic Schwartz localization of |Λ−l|≤O(1/A) and using R(l)≪X^ε. Including the factor A²/J from the two Poisson/linearization steps and ignoring the decaying multiplier for Jδ≤O(1), this gives
    X^ε δ(A J² + A² J).
At J≈N=AK and δ=1/N it is O(X^ε(A²K+A²)), not the desired A². Choosing a larger positive majorant width δ and balancing its zero-mode density δ K A³ with the highest-frequency term A/δ gives scale δ≈1/(A√K), and the bound A²√K. This describes the loss of this unsigned argument, not a lower bound on the actual arithmetic count.

The problematic J³/A term is a volume term. Because Φ is supported away from zero, its Fourier transform has integral zero, so a sufficiently precise signed equidistribution estimate in the vertical dual numerator could remove this term. Ordinary unweighted fixed-surface *upper* density does not establish it. Even an unweighted symmetric-distance asymptotic does not automatically permit the irregular R(l) weight or arbitrary complex/stationary amplitudes. A sufficient additional input would be a signed vertical-numerator discrepancy estimate, summed with R(l), of O(X^ε J²) for these compact patches, normalized width 1/A, and the displayed uniformly smooth kernels. This would give O(X^ε δ A² J) per leading dual dyad and close this specific positive balanced graph count. Such an estimate is not proved here. One cannot replace R(l) by its mean inside this signed sum without controlling its arithmetic correlation. Expanding R(l) over k and Poisson summing l=k m simply gives another shifted-denominator sum: the identity
    Σ_{m∈Z} hat Φ(A(Λ−k m))
       = (1/(Ak)) Σ_{r∈Z} Φ(r/(Ak))e(−rΛ/k)
(up to the Fourier sign convention) restores denominators of size A with fractional increments 1/k. Then the inverse Legendre transform returns the original fixed graph. Neither transform by itself supplies a power contraction.

A second exact return, already visible before the duality, uses the Hadamard coordinates of Section 4. Write x=d+u, y=d+v, z=d+w, where u,v,w are integers (in the actual chart they are even). Put
    a=u−v−w, b=−u+v−w, c=−u−v+w, S=a+b+c,
    Q=ab+bc+ca, P=abc.
The coordinates are U_1=4d−S, U_2=a, U_3=b, U_4=c. At an exact stationary matrix in the one-vs-three compact triangle branch, x/d,y/d,z/d are negatives of the cosines of the three strict triangle angles. Each of U_2/d,U_3/d,U_4/d is of the form 1−cos γ+cos α+cos β>0, because α+β<π and cos α+cos β=2cos((α+β)/2)cos((α−β)/2)>0. Compact margins make these quantities uniformly positive. Also U_1/d=1−cos α−cos β−cos γ=−4sin(α/2)sin(β/2)sin(γ/2)<0 with a uniform margin. The signs persist on the small-gradient near-rank-two region. Thus a,b,c≈A are *positive* integers, and S−4d≈A.

For rational d=n'/d_0 in lowest terms, the exact determinant identity becomes
    4d_0 det B = d_0 P − m' Q,  m'=d_0 S−4n' >0.
This is precisely a positive harmonic/Korselt-style near residual, up to a fixed parity condition and the congruence m'≡d_0 S (mod 4). The near-determinant shell |det B|≲A²/N is equivalent to
    |d_0 abc−m'(ab+bc+ca)| ≲ d_0 A²/N,
where m'≈d_0 A. No primality or pairwise-coprimality of a,b,c follows from this transform; these variables are dual labels, not actual Carmichael factors. This shows why changing to nearby rational Cayley labels does not eliminate the generic harmonic near-residual arithmetic. The exact surface result of Section 4 and the ordinary integer-label curved-surface result of Section 3 are valid restricted sectors, but neither return cycle proves the needed generic weighted signed estimate.


Independent audits: FULL PASS for Sections 1–4 (including stationary scales, fixed graph curvature and rational Cayley multiplicity) and a coordinating mathematical check of the return cycles and unsigned density limitation in Section 5. External human peer review pending. No generic weighted bound is claimed.
