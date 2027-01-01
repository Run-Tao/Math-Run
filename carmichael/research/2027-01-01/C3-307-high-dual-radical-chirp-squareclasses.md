# C3-307: Exact high-dual radical chirp and all squareclass-overlap sectors

2027-01-01. Original analytic reduction of the smooth, unfiltered positive Fejér box majorant (as in the C3-302 continuation), with an unconditional aggregate estimate for the specified squareclass-overlap sector of its dual signed sum. No bound for the all-distinct-squareclass sector or full C3 endpoint.

## 1. Setup and uniform stationary transform

Work in adjacent boxes X=T^21, A=T^(3−δ), B=C=T³, M=T^(4+δ/3), K≈M/A, ρ=A/B≤1, 0≤δ≤.1. Put J=Kρ², and L=Bρ^(−1/3), up to fixed constants. The zero mode of the smooth Fejér majorant of the integral h criterion is O(MBρ^(1/3)); the signed nonzero-frequency sum uses coefficients |c_r|≪1/L, 1≤|r|≲L.

For each a≈A,k≈K, D=1+a²k, use the smooth sum over all integer b,c (with a fixed smooth nonnegative compactly supported majorant ω(b/B,c/B) on a fixed positive rectangle containing the actual box), since the original positive Fejér count permits dropping coprimality masks:
    S(r;a,k)=Σ_{b,c} ω(b/B,c/B) e(r[D w/(1+a w)+a/E]), 
    w=1/b+1/c, E=bc+a(b+c).
This note does not claim a signed sum estimate for arbitrary unsmooth masks. Negative r are conjugate (ω real). Take r>0 in a dyadic range r≈R≲L, set P_r=rD/B²≈P=RKρ² and T_r=B P_r.

Poisson in b,c, with sign chosen so the positive dual u,v add ub+vc to the phase, considers main phase
    φ(b,c)=rD w/(1+a w)+u b+v c.
Treat e(r a/E) as part of the amplitude: in b/B,c/B coordinates all positive-order derivatives of its inner phase are O(r A/B²)≪ρ^(2/3)≪1, uniformly even at the largest R. The rescaled main phase is T_r times the smooth function w₀/(1+(a/B)w₀)+(u/P_r)b/B+(v/P_r)c/B, w₀=(b/B)^(-1)+(c/B)^(-1). Its Hessian is positive definite with eigenvalues bounded above/below by fixed positive constants on every fixed enlarged positive rectangle; all derivatives of the non-linear part are uniformly bounded. This follows from the matrix identity
    Hess(φ)=2rD/(1+a w)^3 [(1+a w)diag(b^(-3),c^(-3))−a ξ ξᵀ],
    ξ=(b^(-2),c^(-2)),   ξξᵀ≼w diag(b^(-3),c^(-3)).
In particular the bounded central dual modes are u,v≈P_r. For a stationary point put S_rad=√u+√v and Q=√(rD)−a S_rad. Then
    b_* = Q/√u,  c_* = Q/√v,  1+a w_* = √(rD)/Q,
where Q>0 on support, Q≈√(rD). Its exact action is
    φ_* = 2√(rD) S_rad − a S_rad².                             (1)

Use the standard uniform nondegenerate stationary-phase expansion in dimension two on the rescaled positive rectangle. For completeness the uniform parameter choice is important: a/B ranges in [0,1] up to constants, normalized dual coordinates u/P_r,v/P_r range in a fixed compact set, and the convex Hessian lower bound holds on a slightly enlarged positive rectangle extending the smooth support by a fixed margin. The gradient image of this enlarged rectangle contains a fixed-size neighborhood of the gradient image of the support (uniform convex/inverse function estimate). A mode whose stationary point is outside the enlarged rectangle therefore has a fixed normalized gradient lower bound on the support, and repeated integration by parts gives O_N(B² T_r^(-N)). For the remaining modes the unique stationary point lies in the enlarged rectangle; the stationary expansion, extending amplitude smoothly by zero, is uniform even when the point is outside/near the boundary of actual support. All derivatives required are uniformly bounded, so the leading term has error O(B² T_r^(-2)). Far dual modes with max(|u|,|v|)≫P_r have derivative of order B max(|u|,|v|) in one direction, giving a summably rapid bound by repeated integration by parts. There are O(P_r²) central modes, and P_r≫1 in the adjacent boxes. The total error per r,k,a is O(1).

The stationary determinant is
    det Hess φ = 4(rD)² / [(1+a w)^5 b³ c³].
Thus the leading coefficient, including the 2D positive signature factor e(1/4)=i, equals
    i ω(b_*/B,c_*/B)e(r a/E_*) (rD)^(1/4) Q^(1/2) / [2(uv)^(3/4)].
Equivalently, with a uniformly smooth compactly supported weight W=W_{a,k,r}(u/P_r,v/P_r),
    S(r;a,k)= i (B/P_r) Σ_{u,v≈P_r} W(u/P_r,v/P_r)e(2√(rD)(√u+√v)−a(√u+√v)²)+O(1).     (2)
Here weight W includes the amplitude phase and all normalized determinant factors; its partial derivatives of each fixed order are uniformly bounded in the named scale boxes. The O(1) error summed over r with |c_r|≪1/L and over a,k costs O(AK)=O(M), negligible.

Writing n=rk, integer phases in (1) vanish to express it as an exact chirp plus a correction:
    φ_* ≡ −a(√n−√u−√v)² 
           +2(√(rD)−a√n)(√u+√v) mod 1.                       (3)
On the actual stationary support, √n−√u−√v≈√n (since a w/(1+a w) bounded away from 1, and D/(a²k)→1). The correction is O(r/B), potentially ρ^(−1/3), not discarded. Grouping n=rk costs divisor-many representations, but does NOT permit treating n as a smooth summation variable for a second Poisson. In fact applying r-Poisson with k fixed returns a dual frequency of order D/B and the original near-Korselt harmonic equation; no gain from that self-dual step is claimed.

## 2. Absolute n-u and n-v squareclass coincidences

Two positive integers have the same squareclass iff their ratio is a rational square. Put N=RK, P=Nρ² (constant factor changes from a,k,r ranges are harmless). For n≈N,u≈P of the same squareclass, write n=d x²,u=d y² with d squarefree. Their number is O_ε(X^ε sqrt(NP)) by the harmonic sum over d; a free v≈P gives O_ε(X^ε ρ N P) triples. Grouping (r,k) by n is divisor-many, and the normalized leading amplitude in (2) is O(B/P). Thus the contribution across a,r,k with |c_r|≪1/L of either n-u or n-v coincidence is bounded absolutely by
    X^ε A (B/P) ρ N P /L ≪ X^ε M B ρ.
This is endpoint-compatible since M B ρ≤M Bρ^(1/3). In particular all-three coincidences obey this bound. The count is independent of (3)'s correction.

## 3. The u-v coincidence sector: exact linearization

For u,v of the same squareclass write uniquely
    u=d p², v=d q², (p,q)=1, d≥1,
where d=gcd(u,v) need not be squarefree. Because −a d(p+q)² is an integer, the exact phase (1) becomes
    2√(rD d)(p+q) mod 1.                                       (4)
This is linear in p,q separately for fixed d, no correction discarded. We prove its whole weighted contribution in each R-box is O_ε(X^ε M Bρ^(1/3)), allowing all n (not a discontinuous n-squareclass-exclusion mask). Inclusion-exclusion with §2 costs only already-bounded all-three overlaps.

The trivial row count for u-v coincidence is O(P log X): sum over d≤O(P) of O(P/d) pairs p,q. Thus if R≲B, summing r,k,a, normalizing by (B/P)/L gives
    X^ε A K R B/L ≪ X^ε M Bρ^(1/3).
It remains only R≫B. In this range P≫B J, and 1≤R/B≲ρ^(−1/3).

### Large d: cancellation in d

In dyadic d≈d₀ with d₀≳Pρ^(4/3), fix p,q, whose magnitudes on the stationary support are comparable to U=√(P/d₀). There are O(P/d₀) choices including the fixed coprime mask, independent of d. The one-dimensional phase 2√(rD)(p+q)√d has second derivative of size
    λ ≍ B P/d₀²
uniformly on this d interval. The classical second-derivative van der Corput bound for any subinterval is O(d₀ sqrt λ+λ^(-1/2))=O(√(BP)), since d₀≲P. Normalized W in (2) has bounded variation as d varies at fixed p,q (arguments d p²/P_r,d q²/P_r range over fixed bounded rectangles), so partial summation gives the same bound for the weighted sum. Hence this whole d-bin inner contribution per a,r,k, before the B/P amplitude, is
    ≪ X^ε (P/d₀) √(BP)
    ≪ X^ε P sqrt(B/P) ρ^(−4/3)
    ≪ X^ε P ρ^(1/3).
The last step uses P≫B J and J=T^(1−2δ/3)≳ρ^(−10/3) for δ≤.1. Summing a,r,k over the box and multiplying B/P and 1/L gives at most X^ε M Bρ^(1/3).

### Small d: average linear p,q sums over r,k

Now fix d≲Pρ^(4/3) and U=√(P/d)≳ρ^(−2/3). For fixed a,r,k, use Möbius inversion for the coprime mask in p,q. With ℓ up to O(U) and p=ℓ p₀,q=ℓ q₀, two-dimensional partial summation (all first and mixed derivatives on the fixed normalized rectangle uniformly bounded) gives the bound
    |weighted inner sum| ≪ Σ_{ℓ≤C U} min(V, ||2ℓ√(rD d)||^(-1))²,
    V≈U/ℓ,   V≥1 up to fixed constants.
Here geometric-series bounds hold for all subrectangles; V can be rounded up to max(1,U/ℓ), comparable in this range. This is an absolute majorant, so it can be averaged over actual (r,k) without requiring smooth divisor weights.

For n=rk≈N, compare the phase argument to Φ(n)=2ℓ a √(nd). The true argument differs by at most
    2ℓ(√(a²nd+r d)−a√(nd)) ≪ ℓ√(R d)/(A√K) ≪ Q₀/V,
    Q₀=max(1,R/B)≲ρ^(−1/3).
We do not neglect this correction: enlarge every near-integer interval by its size. The maximum number of (r,k) for any n is X^ε and the correction bound is uniform over those representations.

We need the following elementary near-integer bound for Φ. For 0<η≤1/4 a positive Fejér majorant of length ≍η^(-1) gives
    #{n≈N:||Φ(n)||≤η} ≪ Nη+η Σ_{1≤t≲1/η}|Σ_{n≈N} e(t Φ(n))|.
The second-derivative test for tΦ has λ≍t ℓ a sqrt(d) N^(-3/2). Summing its bound N sqrt λ+λ^(-1/2) yields
    ≪ Nη + sqrt(ℓ a sqrt d) N^(1/4) η^(-1/2)
           + N^(3/4)/sqrt(ℓ a sqrt d) η^(1/2).                (5)
Use the trivial N bound for enlarged windows of a fixed positive width.

Dyadically majorize min(V,||x||^(-1))² by O(V² Σ_{j≥0}2^(-2j) 1_{||x||≲2^j/V}) up to the last O(1)-width bin. For the true theta argument in the p,q sum, the corresponding Φ window has width ≲(2^j+Q₀)/V, capped at O(1). Apply (5) and divide by the trivial NV². The main term sums to O(min(1,Q₀/V)); the second term is at most
    sqrt(V) sqrt(ℓ a sqrt d) N^(-3/4) ≪ sqrt(aρ/N)
since U=ρ sqrt(N/d). The third term sums to
    sqrt(Q₀) N^(-1/4)/(sqrt(V) sqrt(ℓ a sqrt d)) ≪ sqrt(Q₀)/(sqrt(aρ N)).
Thus the averaged square bound over actual r,k is
    ≪_ε X^ε N (U/ℓ)² [min(1,Q₀ ℓ/U)+sqrt(aρ/N)+sqrt(Q₀)/sqrt(aρ N)].       (6)
The first min absorbs the trivial large-window bins; V rounded near 1 changes only constants.

Sum ℓ with weight ℓ^(-2): Σ ℓ^(-2) min(1,Q₀ ℓ/U) ≪ min(1,(Q₀/U) log(2U)), and the other two terms have a convergent ℓ sum. In the selected small-d sector Q₀/U≲ρ^(1/3); sqrt(aρ/N)≲ρ/sqrt(K) since R≫B; and sqrt(Q₀)/sqrt(aρ N)≪ρ^(1/3) in all named adjacent boxes. Therefore the whole Möbius-decomposed weighted inner sum, averaged over r,k for fixed a,d, is
    ≪_ε X^ε N U² ρ^(1/3)=X^ε NP ρ^(1/3)/d.
Sum d harmonically, multiply the leading normalized amplitude B/P (uniform within box), the Fejér coefficient O(1/L), and a≈A. The result is
    ≪_ε X^ε A B N ρ^(1/3)/L ≪_ε X^ε MBρ^(1/3).
All logarithmic losses from dyadic boxes and Möbius sums can be absorbed in X^ε. No dependence of the d or p,q weights on n has been frozen for the small-d argument: the linear-sum upper bound is pointwise in actual r,k and all normalized weights before nonnegative averaging.

## 4. Scope and open generic sector

The pairwise squareclass coincidences among n=rk,u,v in the exact stationary expansion of the smooth Fejér mean are endpoint-compatible unconditionally, with all-prime a and k allowed, and without dropping the finite-D phase correction. The n-u/n-v overlaps are counted absolutely; u-v overlap uses the exact (4) linearization and the preceding split. Inclusion-exclusion only involves already-controlled all-three coincidences. This addresses a structured spectral sector, not the full actual solution count. Signed contribution with all three distinct squareclasses is still unbounded at the required scale. There is no claim of a global exponent change or a new external novelty finding.

## Independent audit

The inspiration and arithmetic reviewers independently passed the exact stationary transform and uniform remainder, phase-correction control, absolute n-u/n-v overlaps, large-d second derivative estimate, small-d Fejér/vdC square-mean estimate, Möbius weights, and scale transfer. The coordinator independently checked those steps. The estimated sector includes all pairwise squareclass coincidences, not the all-distinct generic contribution. No global exponent change or external human review is claimed.