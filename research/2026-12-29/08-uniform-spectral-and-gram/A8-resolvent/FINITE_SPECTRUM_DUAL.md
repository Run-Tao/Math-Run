# A8: finite-spectrum resolvent dual certificates for a real quadratic character

**Status.** Exact finite rational certificate + analytic tail + standard zero-free/repulsion theorems. Not a proof of Goldbach. It applies to one real quadratic character, a conjugate-symmetric retained spectrum whose scaled heights satisfy |g|≤12, and the cross-scale approximation described below. It is not licensed to discard other characters or scaled heights >12.

## 1. The precise analytic constraints

Let X→∞, L=log X, and let χ be a primitive nonprincipal real quadratic character of conductor r≤2X^(1/4). Set d=(1−Re ρ)L≥0, g=Im ρ·L for each retained nontrivial L(s,χ) zero, counted with multiplicity. Retain conjugate pairs. Define

    C(t)=Σ e^(−dt) cos(gt),
    R(a,b)=Σ (a+d)/((a+d)^2+(b−g)^2),  a>0.

For a,b fixed independently of X, the real completed log-derivative identity, dropping positive terms from non-retained zeros, gives R(a,b)≤1/a+1/8+o(1). In particular R(4,0)≤3/8+o(1). The standard nonnegative trigonometric polynomial 3+4cos θ+cos 2θ≥0 gives the additional quadratic-character bound

    R(a,b) ≤ B(a,b)+o(1),
    B(a,b)=3/(4a)+a/[4(a^2+4b^2)]+1/8.                 (1)

Indeed, apply the polynomial to the Euler-product prime-power angles χ(n)e^(−i b log n/L), at σ=1+a/L; its logarithmic-derivative sum is nonnegative. The principal terms in −3ζ′/ζ and −Re L′(σ+2ib/L,χ²)/L have normalized polar parts 3/a and a/(a²+4b²). The four copies of the nonprincipal completed log derivative contribute at most 4(log r)/(2L); gamma factors and finite Euler terms are o(1) after division by L (the omitted primes dividing r contribute O(log log r)). This proves (1); the coefficient 1/8 follows from log r/L≤1/4+o(1).

More generally a nonnegative polynomial P=a₀+Σ a_k cos(kθ), a_k≥0, yields a coupled inequality with R for the primitive characters inducing χ^k at shifts kb; see A7. This is not a free inequality for any synthetic positive spectrum; herein it is an actual arithmetic constraint imposed as a hypothesis on that spectrum.

Because the roots are symmetric, R(a,b)=Σ r_{a,b}(d,|g|), with

    r_{a,b}(d,g) = (a+d)/2 * [1/((a+d)^2+(b−g)^2) + 1/((a+d)^2+(b+g)^2)].

This representation sums over every individual root, not over pairs. It is also valid for positive weights symmetric in g; only the Dirichlet interpretation uses multiplicities.

## 2. Preliminary inverse lemma

Write v(d,g)=e^(-d) cos g and p(d,g)=e^(-d)(−d cos g−g sin g); these are the contributions to C(1),C′(1). If all |g|≤π/2, then C(1)≥0. In a real two-element quotient the normalized densities are f_t(c)=1−χ(c)C(t). If χ(−1)=−1, their reflection overlap is 1−C(t)^2. Exact reflection separation at t=1 together with nonnegative densities for t in an open neighborhood of 1 gives C(1)=1 and C′(1)=0. Every summand in C′(1) is nonpositive. It vanishes only at d=0,g=0, including the endpoint check g=±π/2, where g sin g=π/2>0. Thus the spectrum consists of one zero exponent (d,g)=(0,0) counted once, assuming unit integer multiplicities. The statement C(1)>0 without the separation hypothesis would be false (empty spectrum or all |g|=π/2). A nonexception separation therefore requires at least one |g|>π/2. This is a limiting geometric statement: d=0 is not an actual nontrivial Dirichlet zero.

## 3. Pointwise rational dual certificates for all d≥69/50 and 0≤g≤12

**Theorem A8.1.** On the specified continuous strip, the inequalities

    v − (7/200)p  ≤  (9/4) r_{7,6} + (3/2) r_{7,7},      (D+)
   −v − (23/1000)p ≤ (33/20) r_{6,8} + 2 r_{7,7}          (D−)

hold. They use nonnegative rational weights, and work for any number of modes. The following reproducible exact rational proof is supplied in certify_dual.py. The LP in explore_lp.py was only used to find the duals and is not relied on for proof.

**Compact part d∈[69/50,6], g∈[0,12].** Evaluate at the grid of spacing 1/50 in both variables, including endpoints (232×601 = 139432 points per inequality). The program bounds each exp(−d), cos g, sin g by its degree-80 Taylor polynomial plus/minus the Lagrange remainder x^81/81!, then rounds outward to a rational of denominator 10^12. Derivatives of these three functions have absolute value ≤1 on the appropriate nonnegative interval, so the remainder bound is rigorous. All subsequent products and comparisons use Python Fraction, no floating point. At every grid point RHS minus the upper bound on LHS is ≥3/250. The minima of the verified lower bounds, rounded down to 10^−12, are at least 19203232329/10^12 (D+) and 13079138078/10^12 (D−).

For continuous coverage, e^(−69/50)<13/50 follows from five terms after the constant in the positive exponential series. Each partial derivative of the left side has absolute bound (13/50)(1+(7/200)·17) since |d−1|+g≤17. Each partial derivative of x/(x²+y²) with respect to x or y has absolute value ≤1/x² (differentiate, then use |2xy|≤x²+y²). Here x=a+d>7, and both RHS total weights are ≤15/4. Thus each coordinate derivative of the slack has absolute value at most

    (13/50)(1+(7/200)*17) + (15/4)/49 < 1/2.

Every point is within 1/100 in each coordinate of a grid point. Slack therefore remains ≥3/250−1/100=1/500. This is a proof on the rectangle, not a sampled numerical claim.

**Tail d≥6.** Here a∈{6,7}, |b±g|≤20, x=a+d≥12, and y²≤3x². Consequently every r≥1/[4(d+7)]. The left-side absolute bound is e^(−d)[1+(7/200)(d+12)], and (d+7)[1+(7/200)(d+12)]e^(−d) decreases for d≥6: its logarithmic derivative is at most 1/13+7/200−1<0. Its value at 6 is <73/80, proved by the same rational Taylor enclosure. Since the smaller total RHS weight is 73/20, this proves the full unbounded d-tail.

**Summed consequence.** For any positive symmetric measure satisfying the three distinct R2 probes and supported on the strip, summing the inequalities gives

    C(1) − (7/200)C′(1) ≤ 27843/30880+o(1),
   −C(1) − (23/1000)C′(1) ≤ 73547/81760+o(1).

The budgets are <451/500=.902, with exact rational values checked by code. In particular

    |C(1)| ≤ 451/500 + (7/200)|C′(1)| + o(1).             (2)

No cancellation estimates on unknown zeros or independence assumptions are used. This is not simply numerical verification of particular root packets; it is a pointwise dual majorant on an entire two-dimensional continuum.

## 4. The actual zero-free and exceptional-zero input

Primary source: D. R. Heath-Brown, *Zero-free regions for Dirichlet L-functions, and the least prime in an arithmetic progression*, Proc. LMS 64 (1992), 265–338, DOI 10.1112/plms/s3-64.2.265. Author manuscript Oxford repository:
https://ora.ox.ac.uk/objects/uuid%3Ab63b8b4f-ad21-4de4-a86b-c82fdfc87997/files/m23439806c997d19e6ad333ac00b75a12

Theorem 1 applies to the product of all Dirichlet L-functions modulo a sufficiently large q, with |Im ρ|≤1 and (1−Re ρ) log q≤0.348. It allows at most one zero, necessarily real, simple and in a nonprincipal real character. Apply with q=r (or a common modulus, when appropriate). For r≤2X^(1/4), the scaled nonexceptional zeros with bounded |g| obey d≥1.392−o(1)>69/50. If r remains bounded, fixed L-functions have no zeros on Re s=1 and finitely many zeros in the compact region at issue; hence no root can have bounded d,g along X→∞. Theorem 2 in the same paper also gives at most two roots counting multiplicity in the analogous region with 0.696 instead of 0.348, giving the safe scaled count cap d≤2.77 for one modulus; A8.1 does not need it.

**Important correction to A7:** the two four-root model packets there, and the two-root synthetic packet in §6 here, already fall inside this stronger classical zero-free region in the stated conductor regime. They diagnose information content of R0/R2 separately; their exclusion is not a new zero-free region and not a newly excluded mathematically allowable actual Dirichlet configuration. Heath-Brown's proof and constants are used as published analytic theorems; the independent rational certificate above is for the new dual, not a fresh formalization of all his numerical work.

Suppose exactly one retained root has d_e<69/50. Then it is real and simple. If d_e has a fixed positive limiting value, Theorem 4 gives repulsion: with λ_e=(1−β_e)log r, λ_e≤0.348, the other zeros with |γ|≤1 must satisfy

    (1−β)log r ≥ min{(12/11−ε)log(1/λ_e), (1/3)logloglog r}.

This theorem is again from the author manuscript just cited, and is used only at |γ|≤1. Since τ=log X/log r≥4−o(1), λ_e=d_e/τ, choose ε=1/50; for d_e bounded away from zero and ≤69/50, both terms after multiplication by τ eventually exceed

    D = 4 log((19/5)/d_e).

Indeed τ≥3.99 eventually, τ(12/11−1/50)>4 and τ>19/5; the other term tends to infinity. This also treats r smaller than X^(1/4), as long as r→∞. The argument does not presume absence of the exceptional zero.

For retained other roots with |g|≤12, use R(4,0):

    Σ_other e^(−d)
    ≤ (3/8+o(1)) sup_{d≥D} e^(−d)[d+4+144/(d+4)]
    ≤ (3/8+o(1)) e^(−D)(D+22).

Here D≥4; e^(−d)(d+4+144/(d+4)) decreases for d≥4, and 144/(D+4)≤18. Put u=d_e/(19/5)≤69/190. The ratio of the expression with 3/8 to d_e increases with u, since it is a positive constant times u³(22−4log u); derivative u²(62−12log u)>0. At u=69/190, 4<D<4.1, verified exactly by the Taylor enclosures for exp(−1), exp(−41/40). Therefore the ratio is ≤257222547/2085136000<1/8. We conclude, for d_e bounded away from zero,

    |C(1)| ≤ exp(−d_e)+d_e/8+o(1) ≤ 1−d_e/4+o(1).      (3)

The last inequality uses 1−e^(−d_e)≥d_e/(1+d_e) and d_e≤69/50. If d_e→0, both terms of the normalized repulsion bound instead tend to infinity; the other bounded-g roots escape any finite d-strip, and the same R(4,0) estimate implies their total e^(−d) contribution tends to zero. Then C(1)→1 is possible only through the actual single exceptional root. This latter statement does not assert relative errors o(d_e), which require additional input.

Combining (2) and (3): for one real quadratic character whose **entire relevant retained scaled-height block** lies in |g|≤12, an exact stationary separation limit is impossible in the absence of an exceptional root with d_e→0. It is a stronger statement than eliminating one or two synthetic packets. It neither eliminates arbitrary many characters nor controls unrestricted g.

## 5. Stable cross-scale interface and missing tail requirement

At a fixed real scale t, if the true normalized nonnegative residue density is dominated by this character component, its two fibre means have the form 1∓C(t)+error after the multiplicative smoothing from A6/A7 (the error must be independent of differentiation). More generally a nonnegative mean-one density has every character Fourier coefficient of modulus ≤1; this fact controls a single real coefficient without proving the complete reflection overlap in a larger quotient. For an actual zero block with bounded d and g, the Mellin factor at physical u tends uniformly to 1 and X^{t(ρ−1)}=e^(−td+itg). To use (2) at a limiting separation, the omitted part in the approximation to that coefficient must be uniformly o(1) on t∈[1−h,1+h]⊂(1/2,∞), including the omitted g>12 roots. The existing fixed physical height cutoff |γ|≤H is not a bound on scaled |g|=|γ|log X. No unproved tail assertion is supplied here.

One need not assume convergence of derivatives of the error. For the bounded-g block itself, t≥1/2 and R(4,0)≤1/2 for sufficiently large X yield

    |C″(t)| ≤ R(4,0) sup_{d≥0} e^(−d/2)(d+12)^2(d+40) ≤ 2880.

The supremum is at zero, because 2/(d+12)+1/(d+40)−1/2<0. The bound follows by multiplying each root contribution to R(4,0) by exp(−td)(d+|g|)^2[(d+4)+g²/(d+4)]. If |C(t)|≤1+ε uniformly across the interval and s∈(0,h], then

    |C′(1)| ≤ [1+ε−|C(1)|]/s + 1440s.

This is the two-sided Taylor comparison for sign(C(1)) C(t), choosing the direction of the derivative. In the limit |C(1)|→1 and ε→0 it forces C′(1)→0 by first fixing s then taking s→0. Quantitatively, in the nonexceptional case,
    1−|C(1)| ≥ [1−451/500−(7/200)(1440s+ε/s)−o(1)] / [1+(7/200)/s].
A fixed sufficiently small s and sufficiently small ε give a strict positive margin. For the ideal exact stationary C2 model, 1−C(1)^2≥1−(451/500)^2>0.186. This helps only if the real Goldbach reduction achieves the necessary finite block and tail accuracy; the full original signed small-arc bound is not deduced.

## 6. Exact obstruction to R0/R2 alone: two-root synthetic model

Let φ∈(0.22,0.23) solve (π−φ)tan φ=log(2 cos φ), let g=π−φ, d=log(2 cos φ), and take just the two roots (d,±g) with unit weights. The rational Taylor/Machin endpoint checks in the supplied code prove existence by IVT and d∈[0.66,0.68], g∈[2.91,2.93]. Numerically φ≈0.2250267007, d≈0.6676120665, g≈2.9165659529. The model function C(t)=2e^(−dt)cos(gt) obeys C(1)=−1,C′(1)=0.

For all t≥1/2, |C(t)|≤1. In the initial interval gt∈[g/2,π/2], |C|≤2 sin(φ/2)<0.23. In π/2<gt<3π/2, log(−C) is strictly concave, with derivative −d−g tan(gt) zero at t=1, so −C≤1. Beyond 3π/2 we have t>1.5, and 2e^(−dt)<2e^(−0.99)<1. Thus both synthetic densities 1±C are nonnegative on the full half-axis, yet their odd reflection separates at t=1.

This model satisfies **all** R2(a,b) inequalities, without asymptotic error. As R2 is stronger than R0, it also passes all R0. Here

    R(a,b)=x/[x²+(b−g)^2]+x/[x²+(b+g)^2], x=a+d.

Restrict b≥0 by symmetry. For 0<a≤1, R≤1/(a+0.66)+1/(2·2.91); the surplus 3/(4a)−1/(a+0.66) is ≥(3·0.66/4−1/4)/(1+0.66)>1/(2·2.91)−1/8. If a≥16 use R≤2/a≤1/8; if b≥16 use R≤1/(b−2.93)<1/8. For 1≤a≤16 and 0≤b≤16 the 24,000 boxes of width 1/10 used by certify_dual.py include the full uncertainty intervals of d,g. With x in [x_lo,x_hi] and |y|≥y_min, x/(x²+y²) has its maximum at x clipped to y_min; the resulting rational upper bound for R and lower bound for B are compared exactly on each box. The verified minimum lower slack, rounded down to 10^−12, is 25723018182/10^12>1/100. Thus the proof covers continuous all a,b and every permitted parameter value. The endpoint code supplies π bounds via Machin's identity and alternating atan series, and compares signs using exp(−a) rather than approximate logarithms.

**Higher powers:** exploratory_higher.json records deterministic seeded floating-point differential evolution for P=(1+cosθ)^m, 1≤m≤20 in a∈[.04,32], b∈[0,20]. No violations were found (largest numerical excess ≈−.01097 for m=20), but this is not a proof for these higher powers, all parameters or all RP. This synthetic pair is already disallowed by the stronger classical Heath-Brown Theorem 1. It proves only that R0, R2 and cross-scale nonnegativity alone, without a zero-free constraint, cannot imply nonseparation.

## 7. Reproduction

Run *python certify_dual.py* (standard library only), which asserts all Taylor, derivative, tail, exact-grid, whole-box and endpoint checks, and writes certificate_results.json. A separate scipy exploratory script explore_lp.py records how the candidate rational duals were found. explore_higher.py is an explicitly nonrigorous search, independent of all asserted results.

No Lean theorem was added or compiled in this round. The mathematical content is limited to the proof above and exact rational computation. No actual new L-function zero has been found, no unconditional estimate for unrestricted heights or multi-character reflection is implied, and the original strong Goldbach conjecture remains unproved. Next needed: either a comparable dual that controls high scaled heights and coupled low-order characters with real tail precision, or a different arithmetic reduction. In particular, fixed physical height and bounded scaled height are not interchangeable.

