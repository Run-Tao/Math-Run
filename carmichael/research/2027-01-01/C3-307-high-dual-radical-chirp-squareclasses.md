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

## Addendum: Large-gcd sectors of the exact high-dual radical phase

January 1, 2027. Restricted aggregate deletion for the actual stationary dual sum of C3-307 (including its finite-D correction), extending beyond equal-squareclass coincidences. No estimate for the generic all-distinct, small-gcd dual triples, and no global exponent claim.

## 1. Setting and uniform amplitude

Use the adjacent hard boxes
    A=T^(3-delta), B=C=T^3, M=T^(4+delta/3),
    K~M/A, rho=A/B<=1, J=K rho^2, 0<=delta<=0.1.
The Fejer bandwidth is L~B rho^(-1/3). Consider a positive Fourier dyad r~R with R>=c B and R<=C L (negative frequencies are conjugate). Put N=R K, P=N rho^2. For a~A,k~K, D=1+k a^2, C3-307 gives the exact main stationary phase
    Phi=2 sqrt(rD)(sqrt(u)+sqrt(v)) - a(sqrt(u)+sqrt(v))^2,
with integers u,v~P_r=rD/B^2~P, a leading amplitude B/P_r~B/P, and a uniformly smooth weight W_{a,k,r}(u/P_r,v/P_r) compactly supported on the stationary rectangle. This weight includes exp(2 pi i r a/E_*) and the normalized determinant. The nonzero Fourier coefficient is O(1/L); stationary remainder handled in C3-307 separately is negligible.

On every occupied stationary point
    Q0=sqrt(rD)-a(sqrt(u)+sqrt(v))~sqrt(rD)~B sqrt(P)>0.
This support information will be used before applying one-dimensional estimates. All constants in the comparable ranges are fixed. Masks below group the positive integer n=r k~N, and each n has divisor-many representatives (r,k). We never treat that divisor weight as smooth: the one-dimensional sums in u,v,d are bounded at each actual a,r,k first, then regrouped.

The normalized endpoint budget for an R-dyad is O(X^epsilon M B rho^(1/3)), and there are only logarithmically many dyads.

## 2. Large gcd between n and u, or n and v

Set
    G1=sqrt(B P) rho^(-1/3)
up to a fixed constant factor. Consider the spectral tuples with gcd(n,u)>=G1. This mask is independent of v, so we may retain exact signed cancellation in v.

For each fixed a,r,k,u, integer phases -a(u+v) may be suppressed. The v phase is, up to a v-independent constant,
    2 (sqrt(rD)-a sqrt(u)) sqrt(v).
If the stationary weight is nonempty for these parameters, the coefficient sqrt(rD)-a sqrt(u) is positive and comparable to B sqrt(P), because its difference from Q0 is the nonnegative a sqrt(v), while Q0~sqrt(rD). If no support is occupied the sum is zero. Therefore the second derivative in v on the comparable P interval has absolute size ~B/P.

The classical second derivative bound for a v-subinterval of length O(P) gives
    O(P sqrt(B/P)+(B/P)^(-1/2)) = O(sqrt(BP)).
The normalized W as a function of v along each fixed u has uniformly bounded total variation (v/P_r ranges in a fixed interval, derivatives normalized in C3-307). Partial summation gives the same bound for the actual weighted v sum, including the true finite-D phase.

Number of (n,u) pairs with gcd>=G1:
    <= sum_{d>=G1} O(N/d) O(P/d)
    <= O(NP/G1).
Use only positive multiples in their dyadic ranges; d<=O(P) gives no extra boundary loss, and when a range cannot contain a positive multiple it contributes zero. Grouping (r,k) for each n costs X^epsilon.

Consequently the signed contribution across a,r,k and u,v, including B/P and 1/L, is
    <= X^epsilon A (B/P) L^(-1) (NP/G1) sqrt(BP)
     = X^epsilon A B N/L * sqrt(BP)/G1
     <= X^epsilon MB rho^(1/3),
as N=R K and R<=C L.

The sector gcd(n,v)>=G1 is identical with u,v interchanged. No pointwise phase estimate is claimed for a further restriction involving the free summation variable.

## 3. Large gcd between u and v

Set
    G2=P^(3/4) B^(1/4) rho^(-1/6)
up to fixed constants. In this sector write uniquely u=d p,v=d q with d=gcd(u,v)>=G2, gcd(p,q)=1. To keep this sector disjoint from the already bounded u-v equal-squareclass sector, require p/q not a rational square. This restriction depends only on p,q, not on d, and hence does not interfere with the signed d summation. One may also bound the full large-gcd u-v sector by the following argument if no disjointness is needed.

In each dyadic d~D0>=c G2, fix a,r,k,p,q. Here p,q~P/D0. The exact phase after discarding the integer -a d(p+q) is
    2 sqrt(rD)(sqrt(p)+sqrt(q)) sqrt(d) - 2a sqrt(pq) d .
Its second derivative in d has absolute size ~B P/D0^2: the second term is linear, and sqrt(rD)(sqrt(p)+sqrt(q))~BP/sqrt(D0). Thus the classical second derivative bound on any d-subinterval of length O(D0) is
    O(D0 sqrt(BP/D0^2)+(BP/D0^2)^(-1/2))=O(sqrt(BP)),
since D0<=O(P). The normalized weight W(d p/P_r,d q/P_r) has bounded total variation along this d interval (chain-rule derivatives O(1/D0)). This bound holds with the full actual weight and without smoothing or varying the coprime/nonsquare p,q mask in d.

The number of p,q is O((P/D0)^2). Hence the whole weighted inner contribution per a,r,k in this d-bin is
    <= X^epsilon (P/D0)^2 sqrt(BP)
    <= X^epsilon P rho^(1/3)
by D0>=c G2. Summing dyadic d (logarithmic), then a,r,k, and multiplying by B/P and 1/L costs
    <= X^epsilon A B N rho^(1/3)/L
    <= X^epsilon MB rho^(1/3).

The thresholds G1 and G2 are nontrivial in the named high R interval: P/B>=c J, J=T^(1-2delta/3)>>rho^(-2/3). Thus G1<P and G2<P by powers, and G2>=c G1 because
    G2/G1=(P/B)^(1/4) rho^(1/6).

## 4. Overlaps: legitimate union of spectral deletions

Having a bound for the signed sum on each sector does not alone permit arbitrary overlapping masks. We check the intersections using positive tuple counts.

The intersection gcd(n,u)>=G1 and gcd(n,v)>=G1 has at most
    X^epsilon N P^2/G1^2
triples (fix n, choose a large divisor for each gcd, and count positive multiples u,v). The intersection of the n-u sector and u-v sector has at most
    X^epsilon N P^2/(G1 G2)
triples (fix u, choose divisors of u and count n and v). The n-v version is symmetric. Since G2>=c G1, their ratios to NP rho^(1/3) are at most O(rho^(1/3)/B), using G1^2=B P rho^(-2/3). Triple intersections are included. All counts allow divisor-many (r,k) reps. Thus every intersection is negligible even absolutely after the B/P amplitude and 1/L coefficient. This justifies inclusion-exclusion of the three new signed sectors.

For combining with C3-307's prior squareclass deletions:
* The n-u and n-v equal-squareclass sectors were already bounded absolutely, so any of their intersections with a new sector is controlled by the same absolute bound.
* The new u-v large-gcd sector is disjoint from the old u-v equal-squareclass sector by the fixed nonsquare p/q mask in Section 3.
* For the intersection of the old u-v same-squareclass sector and the new n-u large-gcd sector, fix (n,u) with gcd>=G1 (O(NP/G1) choices). At most O(sqrt(P)) positive v~P share the squareclass of u, even ignoring gcd and other masks. Hence the triple count is O(X^epsilon NP sqrt(P)/G1), whose ratio to NP rho^(1/3) is O(B^(-1/2)). The n-v version is the same.

All required intersections are therefore bounded by positive counts and no oscillatory bound is silently used after imposing a new varying free-variable mask. The union of the old squareclass sectors and these three new large-gcd sectors is endpoint-compatible in the stationary dual sum.

## Scope

These estimates address a named arithmetic part of the signed high-dual phase, not a positive subset of actual Carmichael shapes. In particular they do not force a generic actual contribution into the deleted sectors. The complement permits all distinct squareclasses with gcd(n,u),gcd(n,v)<G1 and gcd(u,v)<G2, and is still unresolved.

For an individual sector and variable R one can weaken the thresholds by using min(P,sqrt(BP)) in Section 2 and min(D0,sqrt(BP)) in Section 3, and keeping the factor R/L. For example the n-u bound suffices at G1(R)>=(R/B)min(P,sqrt(BP)). This optional single-sector scaling is not used in the union proof at low R, where its sharper intersection bounds would need rechecking. The rigorous simultaneous union above is restricted to R>=c B. There is no full endpoint transfer or global C3 exponent improvement.

The arithmetic and geometry reviewers independently passed the one-dimensional derivative estimates, amplitude variation, thresholds, and every intersection estimate. The coordinator independently checked all steps. This is a signed dual-sector estimate, not a positive actual-shape counting bound.
