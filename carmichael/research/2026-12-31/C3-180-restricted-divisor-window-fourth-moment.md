# A local fourth-moment theorem for short restricted-divisor discrepancies

Research arithmetic theorem motivated by the weighted harmonic root sum. Independent AI-assisted mathematical audit and root verification: PASS; external human peer review pending. It controls local divisor-window fluctuations at the natural stationary-window scale; no transfer to the full oscillatory root fourth moment is asserted.

Let K≥2, put a(n)=sum_{K≤k≤2K} 1_{k|n}, c=sum_{K≤k≤2K}1/k, and for an integer U≥1 define
    D_U(x)=sum_{l=1}^U (a(x−l)−c), x∈Z.
For any integer interval I of length N≥1 and real L≥√K, we prove
    sum_{x∈I} max_{1≤U≤L} |D_U(x)|^4
      ≪_ε (N+K^4) K^ε L²
(for L of polynomial height in K, or with the logarithmic factors made explicit below). In particular the same holds for a fixed U≈L≥√K. At N≈K⁴ and L≈√K this is the fourth moment of the expected short-count fluctuation size √L. The proof is a deterministic rational-frequency calculation, not a probabilistic model.

## 1. Primitive denominator expansion

Define
    ρ_e(x)=sum_{l=1}^U 1_{e|x−l}−U/e.
The restriction sum is D_U=Σ_{k≈K}ρ_k. By finite Fourier expansion modulo k and reducing each nonzero rational frequency to lowest terms,
    D_U(x)=sum_{2≤d≤2K} α_d F_d(x),
    α_d=sum_{m:K≤dm≤2K} 1/m ≪1,
    F_d(x)=(1/d) sum_{h mod d,(h,d)=1} sum_{l=1}^U e(h(x−l)/d).
(The denominator d=1 is the removed zero mode.) The Ramanujan-sum identity
    F_d(x)=sum_{e|d} μ(d/e) (e/d) ρ_e(x)
follows by expanding c_d(x−l)=Σ_{e|(d,x−l)} e μ(d/e); the constant terms U/e sum to zero since d>1. All these functions are real and periodic.

Write E for average over a full period common to the moduli in an expression (equivalently over the lcm). For e1,e2, let g=gcd(e1,e2). The discrepancy ρ_e is an indicator of a residue interval of length U mod e, minus its density. If that interval length is u_e≤min(U,e), then |ρ_e|²≤I_e+(u_e/e)². The joint indicator probability is bounded by
    (u_e1 u_e2 + g min(u_e1,u_e2))/(e1 e2)
    ≤ (U²+U g)/(e1 e2),
by CRT and counting pairs of interval residues equal modulo g. The other terms in the squared-product expectation are ≪U²/(e1 e2), using each density ≤1. Thus
    E |ρ_e1 ρ_e2|² ≪ (U²+U gcd(e1,e2))/(e1 e2).
This bound may exceed one, which is harmless.

Applying Cauchy to the divisor expansions of F_d and then the last bound, using e≤d and gcd(e,e')≤gcd(d,d'), gives
    E |F_{d1} F_{d2}|²
       ≪_ε K^ε (U²+U gcd(d1,d2))/(d1 d2).
Explicitly the factors (e/d)^2 supply e1 e2/(d1²d2²)≤1/(d1 d2); all divisor multiplicities are absorbed in K^ε.

## 2. A four-denominator matching bound

Expand D_U^4 over denominators d_i, i=1,...,4. Its full-period expectation for fixed d_i is zero unless each rational prime's maximal valuation among d1,...,d4 occurs at least twice: in the primitive Fourier expansion a surviving term must have Σ h_i/d_i an integer with gcd(h_i,d_i)=1. A unique maximal p-adic denominator valuation makes this impossible by multiplication with the lcm and reduction modulo p. Thus it suffices to sum over these admissible denominator tuples.

Every such tuple has a canonical factorization by prime valuation level sets. For each prime p and each level j≤max_i v_p(d_i), take I={i:v_p(d_i)≥j}; always |I|≥2. Define q_I by multiplying one p for each of its levels having subset I. Then
    d_i=prod_{I containing i} q_I,
    gcd(d_i,d_j)=prod_{I containing i,j} q_I,
    sqrt(d1 d2 d3 d4)=prod_I q_I^(|I|/2).
There are eleven possible index subsets I of size at least two. The q_I need not be mutually coprime.

The edges {i,j} with pair-only factor q_{ij}>sqrt(2K) form a matching: two such factors incident to one vertex would have product >2K and divide that d_i≤2K. Choose a perfect matching of the four indices avoiding all those edges; such a matching exists since the forbidden edges themselves are disjoint. Its pair-only factors are ≤sqrt(2K). For either matched edge {i,j}, let C_{ij}=prod_{I containing i,j, |I|≥3} q_I. Then gcd(d_i,d_j)≤sqrt(2K) C_{ij}.

Cauchy–Schwarz applied to the two matched pairs, using Section 1, gives for the full-period expectation
    |E F_d1 F_d2 F_d3 F_d4|
      ≪_ε K^ε sqrt[(U²+U g_ij)(U²+U g_kl)] / sqrt(d1 d2 d3 d4)
      ≪_ε K^ε (U²+U√K) sqrt(C_ij C_kl) / sqrt(d1 d2 d3 d4).
Here C_ij,C_kl≥1. A triple index subset contains at most one of the matching edges, so its contribution to the numerator sqrt(C_ij C_kl) is at most q_I^(1/2). The four-index subset contains both, giving at most q_I. These powers cancel exactly the extra exponents above 1 in the denominator product. The pair-only factors have denominator exponent 1. Consequently,
    |E F_d1 F_d2 F_d3 F_d4| ≪_ε K^ε (U²+U√K) / prod_I q_I.

Summing over all admissible tuples is bounded by the sum over all q_I≤2K (even ignoring consistency), which costs at most (log(2K))^11 by the harmonic series. With α_d≪1, this proves
    E |D_U|⁴ ≪_ε K^ε (U²+U√K).
For U≥√K the right-hand side is K^ε U². This matching argument is needed; a crude count of denominator tuples or primitive harmonics alone would not yield the required power.

## 3. Restriction to a finite interval and maximal window lengths

Expand D_U(x)^2 into its exact reduced rational frequencies modulo 1. Each has denominator at most (2K)^2, so any two distinct frequencies are separated on the circle by ≫K^(-4). If their coefficients are A_θ, the classical additive large sieve for an interval of N integers gives
    sum_{x∈I} |D_U(x)^2|² ≪ (N+K^4) sum_θ |A_θ|².
By Parseval over a full common period, the last sum is E|D_U|⁴. Thus
    sum_{x∈I} |D_U(x)|⁴ ≪_ε (N+K⁴) K^ε (U²+U√K).
This is valid for shifted integer intervals with the same bound.

For the maximal version, replace L by the next dyadic integer L'≤2L. Any window {1,...,U} with U≤L has a disjoint binary decomposition into at most one aligned dyadic subinterval of each dyadic length V≤L'. Thus
    max_{U≤L}|D_U(x)| ≤ sum_{V dyadic≤L'} max_{0≤j<L'/V}|D_V(x−jV)|.
The fourth norm of each maximum is bounded by the fourth root of the sum of the fourth moments of its L'/V shifts. Section 3's finite-interval bound gives at most
    [ (N+K⁴)K^ε (L'/V)(V²+V√K) ]^(1/4)
    = [ (N+K⁴)K^ε L'(V+√K) ]^(1/4).
Since L≥√K, this is O(((N+K⁴)K^ε L²)^(1/4)) uniformly. Minkowski and the O(log(2L)) lengths prove the maximal claimed bound with an extra (log(2L))^4, absorbed in K^ε for polynomial-height L.

In particular Abel summation also controls a local weighted discrepancy with weights of uniformly bounded total variation supported in a window of length ≤L, even if the weights depend on the center, by the same maximal result (prefix shifts can be included by extending the window).

## 4. Relevance and limits

For the harmonic weighted n=jk root sum at the balanced top, n-scale N≈K⁴, smooth stationary windows have length L≈sqrt(N/A)≈sqrt(K). This theorem controls the fourth moment of genuine restricted-divisor count fluctuations in those windows, not just arbitrary divisor-bounded coefficients. It is an exact arithmetic input at the natural scales. In the adjacent ray N may be smaller than K⁴ by a small fixed power; the stated N+K⁴ loss accounts for that.

There is still a serious analytic transfer problem. A weighted root sum is a sum over many stationary windows; the window coefficients vary with the frequency and the centers. The local maximal fourth moment does not independently control cross-window oscillation, and taking absolute values over windows would lose the desired bound. No diagonal high-frequency weighted root moment and no C3 endpoint is claimed.
