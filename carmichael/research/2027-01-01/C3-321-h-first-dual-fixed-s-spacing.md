# C3-321: Fixed-s near-frequency energy for the h-first stationary dual

January 1, 2027, corrected version. Restricted rigorous energy calculation in the alternative h-first coordinate. The earlier draft erroneously identified (s h−D)(b+c) with N_b; the correct identity is (s h−D)E=N_b. This correction changes the frequency resolution and the lower cutoff on R. It does not establish a signed mean of the whole dual, and does not control inter-s spacing. The auxiliary Poisson stationarity below motivates the frequency resolution; the energy bound is a standalone arithmetic statement at that explicit resolution.

## 1. Exact coordinate and resolution

Fix positive comparable labels a~A≤B, b~B, k~K, and write s=a+b≈B, p=ab≈AB, D=1+a²k. The actual full core, with h=ak−m, in the b-fixed chart gives exactly
    (s h−D)(b+c)=h b²+a,
    (s h−D)E=D b²+ab+a²=:N_b.
Both follow immediately from E=s(b+c)−b². In particular a+b is the s used in this note, whereas b+c=b²/s+N_b/[s(s h−D)]. At fixed s the numerator has the exact cancellation
    N_b=k p²+s²−p.                                               (1)

In adjacent scales A=T^(3−δ), B=T³, K=T^(1+4δ/3), ρ=A/B, H≈A²K/B. A positive Fejér bound in the h-first chart uses frequencies ℓ up to Hρ^(-1/3)=B Kρ^(5/3). The exact phase ℓ c is ℓ b²/s+ℓ N_b/[s(s h−D)]−ℓ b; in particular the noninteger term ℓ b²/s must be retained. In the h-Poisson stationary calculation with positive opposite frequency j, the stationary equation is
    j=ℓ N_b/(s h−D)²,
so j≈R/(Kρ²) when ℓ≈R and h≈H. Its exact stationary action modulo integers is
    ψ=ℓ b²/s+jD/s+2 sqrt(ℓj) sqrt(N_b)/s,
with signature factor and amplitude separate. This motivates the corrected frequency x1=sqrt(N_b)/s, paired with y1=2sqrt(ℓj)≈R/(sqrt K ρ), and resolution Δ≈sqrt K ρ/R. No asymptotic estimate of the resulting h-Poisson remainder is needed for the following arithmetic result.

We prove for each fixed s≈B, in the dyads R≳A^(3/2)/sqrt K, the near-frequency energy of the pairs (a,k) in their original boxes, b=s−a~B:
    E_s(Δ):=#{(a,k),(a',k') : |sqrt(N_b)/s−sqrt(N_{b'})/s|≤CΔ}
       ≪_ε X^ε [AK+sqrt(A) K^(5/2)].                            (2)
Here b'=s−a', and C is any fixed constant. This is diagonal-scale at δ=0 and at general adjacent ratio costs at most X^ε AKρ^(-5/2).

Proof of the reduction: N_b≈A² K B², so x1≈A sqrt K. The displayed near-frequency condition implies
    |N_b−N_{b'}|≪ B³ Kρ²/R.
It is important not to bound the lower order differences by B²: (1) shows that at the fixed s their difference is exactly −(p−p'), of size O(AB). Consequently
    |k p²−k' p'²|≪ B³ Kρ²/R+AB,  |p sqrt k−p' sqrt(k')|≪sqrt K·η_0,             (3)
where η_0=A/R+1/K. Here p,p'~AB and k,k'~K, so the lower bound on the sum of the two square roots is ≍AB sqrt K. Thus at distinct squarefree kernels the necessary condition is
    ||λ a(s−a)|| ≪η_0,        λ=sqrt(k/k').                      (4)
The corrected higher-dyad condition R≳A^(3/2)/sqrt K implies Aη_0≪sqrt(AK) and η_0 sqrt K≪1 in adjacent ranges (K/sqrt A→0, K→∞). This range contains the top dyads R≈Hρ^(-1/3), since (Hρ^(-1/3))/(A^(3/2)/sqrt K)≈ρ^(-11/6).
For each a satisfying (4), the integer p' has O(1) possibilities (in fact unique for large K), and the equation a'(s−a')=p' gives at most two a'.

## 2. Quadratic discrepancy with a quadratic-irrational coefficient

Suppose k,k'≈K have distinct squarefree kernels, so λ=sqrt(k/k') is irrational. For any q≥1 its elementary norm bound is
    ||q λ|| ≫1/(Kq),
since kq²−k'v² is a nonzero integer for the nearest integer v to qλ. Choose the continued-fraction convergent r/q with largest denominator q≤A. The next denominator is >A; the preceding norm bound and standard convergent inequality imply
    q≳A/K,   |λ−r/q|≤1/(q A).
The adjacent ranges satisfy A≫K. We show uniformly throughout this range that
    #{a in an interval of length O(A): ||λ a(s−a)||≪η_0}
       ≪_ε X^ε (A η_0+sqrt(AK)).                                 (5)
The a interval may be translated and may also be restricted by b=s−a~B; an interval enclosure suffices.

For 1≤t≲K, approximate the coefficient tλ by tr/q. Divide the a interval into blocks of lengths at most
    L0≈min(A,sqrt(qA/t)).
The difference between tλ a(s−a) and tr a(s−a)/q is quadratic in a. On a block, subtract its constant and linear Taylor terms at the origin of the block. The remaining real quadratic has size and total phase variation O(1), since |tλ−tr/q| L0²≪1. Thus partial summation bounds the block by the supremum of the rational-quadratic sum with an arbitrary real linear twist on its subintervals.

Put g=(t,q), q0=q/g. The quadratic coefficient tr/q reduces to a unit numerator modulo q0. A periodic block of q0 terms with an arbitrary real linear phase, or a partial block, has bound ≪sqrt(q0) log(2q0) by discrete Fourier completion and elementary quadratic Gauss sums (absolute factor at 2 harmless). To spell out the completion, expand the real linear phase times the block indicator in the Fourier basis modulo q0; its normalized coefficients have total absolute sum O(log(2q0)) by the geometric-series bound. The complete quadratic Gauss sums are each O(sqrt(q0)) because the reduced quadratic coefficient is a unit. Splitting into complete blocks plus a remainder, an interval of length L0 thus has bound
    ≪ (L0/q0+1) sqrt(q0) log(2q0).

Summing the O(A/L0) a-blocks, absorbing logarithms and harmless roundings, gives
    |Σ_{a in interval} e(tλ a(s−a))|
       ≪_ε X^ε [A sqrt(g/q)+sqrt(A t/g)].                       (6)
If L0=A, the latter term still dominates the lone sqrt(q0) remainder, because q≤A and t≥1. At the other extreme L0≥c A/K≫1 in the named ranges, so rounding is harmless. This argument does not require a linear coefficient independent of the block.

A positive Fejér majorant of length Z≈1/η_0≲K, with a sufficiently small fixed scale constant to dominate the near window in (4), bounds the count by
    O(A η_0 + Z^(-1) Σ_{1≤t≲Z}|Σ_a e(tλ a(s−a))|).
The divisor expansion Σ_{t≤C Z} sqrt(gcd(t,q)) ≪_ε X^ε Z uses O(Z/d) positive multiples of each divisor d≤CZ, with no extra term. Thus the mean of the first term in (6) is ≪_ε X^ε A/sqrt q ≪_ε X^ε sqrt(AK); the second mean is bounded trivially by sqrt(AK) as Z≲K. This proves (5), whose first term is absorbed by sqrt(AK) in the stated higher-dyad range.

## 3. Energy and limitation

For same-kernel k=d r²,k'=d r'², the small difference in (3) is sqrt d times an integer. Since η_0 sqrt K tends to zero on the stated scales, it forces exact pr=p'r', hence k p²=k' p'². At fixed a,b,k the integer k p² has polynomial height; the possible p' are divisor-many, k' is then fixed, and a' is one of at most two roots with sum s and product p'. This gives at most X^ε AK same-kernel collision tuples.

For different kernels, sum (5) over O(K²) choices of k,k', using the O(1) possibilities of a' from (4). This gives
    E_s(Δ) ≪_ε X^ε [AK+sqrt(A) K^(5/2)],
as stated. The ratio sqrt(A) K^(5/2)/(AK)=K^(3/2)/sqrt A=T^(5δ/2)=ρ^(-5/2). At balance it is diagonal-scale.

No assertion is made for different s,s'. In particular one cannot infer an energy bound for the union over s from the sum of the fixed-s energies: the two dual frequencies (including jD/s) may have cross-s correlations, and the stationary phase weights and the second frequency require a separate signed treatment. This arithmetic observation is not a global C3 count or a completed Poisson transfer.

Independent mathematical cross-check: the corrected identity, resolution, continued-fraction estimate and same-kernel count were checked by two independent reviewers and the coordinating reviewer. No transfer across s is claimed.