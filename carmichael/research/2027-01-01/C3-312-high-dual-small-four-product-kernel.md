# C3-312: Small squarefree kernel of the four-radical product

January 1, 2027. A follow-up to the four-product-square deletion. Unlike an exact square relation, the sector below may have four independent squareclasses. It is a restricted high-dual completed-a estimate only; no statement about the full generic contribution.

## 1. Near-integer reduction and kernel representation

Retain the high adjacent boxes and notation of the one-small-kernel and four-radical notes:
    A=T^(3−δ), B=T³, K=T^(1+4δ/3), M=AK, ρ=A/B,
    L=Bρ^(−1/3), 0≤δ≤.1, B≲R≲L, n=rk≈N=RK, u,v≈P=Nρ².

Let w be the nearest integer to β=(√n−√u−√v)², chosen uniquely in a tie, with true stationary support requiring √n−√u−√v≈√N>0. Thus w≈N. For any a-independent sector, the completed a estimate is bounded by the positive majorant (B/P) Q min(A,||β||^(-1)), with Q=1+R/B≲ρ^(-1/3) retaining the exact finite-D correction and BV of the weight. The Fejér coefficient is O(1/L), and n=rk has divisor-many representations after this positive majorant. As in the previous notes, it is enough to show

    W_sector := Σ min(A,||β||^(-1)) ≪_ε X^ε ANP ρ^(2/3),        (1)

because Q(B/P)/L times this gives the required MBρ^(1/3). In a near window ||β||≤η, 1/A≲η≤1/2, we have

    |√n−√w−√u−√v| ≪ η/√N,     √n−√w≈√P.

Squaring the two comparable-order √P sides gives, with z=n+w−u−v∈Z,

    |z−2(√(nw)+√(uv))| ≪ ηρ,     z≈N.                        (2)

Let σ=sf(n u v w), and write

    sf(nw)=g α,     sf(uv)=g β0,
    nw=g α t²,      uv=g β0 s²,

where αβ0=σ, α,β0 are coprime squarefree positive integers, and g is squarefree coprime to αβ0. (The symbol β0 denotes the kernel factor, not the stationary β.) This is the unique decomposition with g=gcd(sf(nw),sf(uv)). Exclude the previously treated relation sf(nw)=1, so gα>1 is nonsquare; the relation sf(uv)=1 can also be omitted by the previous squareclass sectors, although the estimates below do not need that exclusion.

For fixed α,β0 and a dyad g≈D, we have
    t≈N/sqrt(Dα), s≈P/sqrt(Dβ0).
On every nonempty dyad both are positive integers, so additive constants in these two lengths are harmless. Once g,t,s are given, the two products determine divisor-many possibilities for (n,w),(u,v). Equation (2) becomes

    |z−2√g(√α t+√β0 s)|≪ηρ.                                  (3)

We bound the near count C_{α,β0,D}(η) separately in two g ranges. Its dyadic weighted sum Σ_{η≈2^j/A} η^(-1) C(η), with a final fixed-width bin, majorizes the corresponding contribution to (1).

## 2. Small g: quadratic norm spacing at a translated target

For D≤N fix actual g and s. The coefficient 2√(gα) of t is irrational. For any nonzero t difference h of magnitude O(N/sqrt(Dα)), its distance to the integers is at least c/N, by the nonzero integer 4gα h²−q². Thus the fractional parts of these multiples of 2√(gα) have circular spacing ≫1/N. In (3) the contribution from s is a fixed translation of the arc. There are at most O(1+ηρ N) permitted t's. With O(D) choices of g and O(P/sqrt(Dβ0)) choices of s, divisor completion gives

    C_{α,β0,D}(η) ≪_ε X^ε (P sqrt D/sqrt β0)(1+ηρ N).         (4)

The estimate still holds if the η window is constant width: the list of t is no larger than the spacing bound. The non-square hypothesis on gα is essential here and was made explicitly.

After summing the near weights in (4), using D≤N, the ratio of this sector's W to ANP is at most

    X^ε (N^(-1/2)+ρ sqrt N/A)/sqrt β0.                         (5)

## 3. Large g: quadratic sum in the integer z

For D≥N, fix t,s and put

    θ=4(√α t+√β0 s)²≈N²/D.

Multiply (3) by z+√(θg)=O(N). A necessary condition is

    |z²−θg|≪ηρ N,   hence |g−z²/θ|≪ηρ D/N=:η'.

If η' has fixed positive size or greater, for each z≈N the O(1+η') possible integers g contribute O(ηρ D) choices in total. If η' is small, g is uniquely prescribed up to a fixed constant, and a positive Fejér majorant reduces to the count of z with ||z²/θ||≪η'. The ordinary second derivative estimate on the z interval, for frequency h>0, gives

    |Σ_{z≈N} e(hz²/θ)| ≪ sqrt(hD)+N/sqrt(hD),

because the second derivative has size ≍hD/N². Both the zero-mode contribution and the two summed terms of the Fejér bound of length ≍1/η' give

    # (g,z) ≪ N η' + sqrt(D)/sqrt(η') + (N/sqrt D)sqrt(η')
             ≪ ηρ D + sqrt(N/(ηρ)) + sqrt(ηρ N).

The same displayed bound includes the earlier large-window case. No distribution of the squarefree g is used; the count legitimately enlarges to all positive integers in its dyad.

There are O(NP/(D sqrt σ)) choices of t,s. Restoring divisor completion gives

    C_{α,β0,D}(η)
       ≪_ε X^ε (NP/(D sqrtσ))[ηρ D+sqrt(N/(ηρ))+sqrt(ηρ N)].  (6)

In particular after summing the dyadic η weights and using D≥N, the corresponding W/ANP ratio is at most

    X^ε [ρ/A + sqrt(A/(ρN)) + sqrt(ρ/(AN))]/sqrtσ.             (7)

For example the middle term is from η^(-3/2), maximized at η≈1/A, and before replacing D≥N it is sqrt(AN/ρ)/(D sqrtσ). The root-count argument is a genuine additional cancellation over the integer z, not the nonzero integer division from the exact product-square proof.

## 4. Sum all small product kernels

Choose the sector

    σ=sf(n u v w) ≤ S_* = sqrt(B/K) ρ^(5/6) = T^(1−3δ/2).

For the small-D bound (5), sum over αβ0≤S_*, dropping squarefree/coprime constraints for an upper bound:

    Σ_{αβ0≤S_*} β0^(-1/2) ≪ S_* Σ_{β0≥1} β0^(-3/2) ≪ S_*.

Consequently both terms in (5) together are ≪_ε X^ε ρ^(2/3), because N≫BK, N≲BKρ^(-1/3), A=Bρ and

    S_*/sqrt N ≪ ρ^(5/6)/K,
    S_* ρ sqrt N/A ≪ S_* sqrt(K/B) ρ^(-1/6) = ρ^(2/3).

For the large-D bound (7), summing divisor-many splits αβ0=σ≤S_* costs ≪X^ε sqrt(S_*). The critical term is at most

    sqrt(S_*) sqrt(A/(ρN)) ≪ sqrt(S_*/K) ≤ ρ^(2/3),

since S_*/K≈ρ^(17/6)≤ρ^(4/3) in these adjacent scales. The other two terms of (7) are much smaller and are absorbed (A,N grow by fixed powers). Summing O(log X) dyadic D and η bins costs only X^ε. Consequently (1) holds for the whole new sector.

This extends the exact four-product-square sector to every small squarefree kernel of the four-product up to T^(1−3δ/2), even when the four individual squareclasses are all independent: σ need not equal 1 or any of the individual kernels. The exact four-product-square case α=β0=1 is also encompassed whenever gα>1, and the excluded sf(nw)=1 relation belongs to the prior covered pair-square sectors. Every mask is fixed in (n,u,v,w), independent of a; the bound is a positive majorant after a completion, so overlapping former signed sectors may be combined by subtracting their new positive-majorant intersections.

The remaining generic high-dual sector with four large independent kernels and large product kernel is not controlled. No global C3 exponent or conjecture proof is claimed.

Independent audit: the geometry and harmonic reviewers passed the translated norm spacing, large-g quadratic near-integer count, divisor recovery and scale transfer; the coordinator independently checked the same steps. This estimate includes some fully independent four-kernel tuples, but not the generic large-product-kernel sector.

## 5. Complementary small kernels of three-factor products

The preceding four-product bound treats its near-integer coupling. For a three-factor product one can obtain broad separate sectors by an elementary harmonic count, strengthening the earlier exact three-product-square deletions.

Consider any three positive integer labels of sizes Y1,Y2,Y3, with squarefree parts d1,d2,d3 and product squarefree kernel σ=sf(d1d2d3). Split the primes appearing in the d_i according to their nonempty support among the three labels, and write

    d1=λ κ1 αβ0,   d2=λ κ2 αγ,   d3=λ κ3 β0γ,

where all seven factors are pairwise coprime squarefree. The common factor λ consists of primes appearing in all three labels, the κ_i are the primes appearing only in one, and α,β0,γ consist of the three pair-support patterns. Thus

    σ=λ κ1 κ2 κ3.

For fixed factors the three square multipliers have at most

    O(sqrt(Y1Y2Y3)/(λ sqrtσ αβ0γ))

choices; any empty range gives zero. For fixed σ there are only divisor-many allocations of its prime factors among λ,κ1,κ2,κ3, while the sum of the reciprocal pair factors is harmonic and bounded by X^ε. Hence the total number at fixed σ is

    ≪_ε X^ε sqrt(Y1Y2Y3)/sqrtσ.

Summing σ≤S, including σ=1, yields the useful uniform estimate

    ≪_ε X^ε sqrt(Y1Y2Y3 S).                                    (8)

For the product of the original three labels n,u,v, use (8) with scales N,P,P. The count is at most X^ε P sqrt(N S). This sector is independent of a, so absolute summation directly in the original stationary expansion, with divisor-many representations of n=rk, costs

    ≪_ε X^ε A B sqrt(N S)/L.

Since N≲K L, it is endpoint-compatible for the uniform cutoff S≤K L ρ^(2/3) (the more precise per-dyad cutoff is S≤(K L)²ρ^(2/3)/N). In the adjacent scales the uniform cutoff has exponent T^(4+δ). This is an absolute estimate, so it does not pay the extra Q of the a-completed bound.

For a triple product involving the auxiliary nearest integer w, use the exact near relation
    |√n−√u−√v−√w|≪η/√N
throughout the stationary support, with η≤1/2. Any specified three labels determine the missing square root to an interval of width O(1/√N). Since the missing label is O(N), its integer value lies in an interval of bounded length. Thus there are O(1) possibilities for that missing label, uniformly, and (8) bounds the number of original masked triples.

For n u w (or n v w) the three factor scales are N,P,N. The crude positive completed-a weight A gives
    W_sector ≪_ε X^ε A N sqrt(P S),
so the sufficient endpoint cutoff is S≤P ρ^(4/3). For u v w the scales are P,P,N, giving
    W_sector ≪_ε X^ε A P sqrt(N S),
and the sufficient cutoff is S≤N ρ^(4/3). Both statements use the positive normalization (1), and the nearest integer w and all kernel choices are independent of a. For a common uniform high-dyad threshold these can respectively be replaced by BK ρ^(10/3)=T^(4−2δ) and BK ρ^(4/3)=T⁴.

These are merely counting estimates on small product-kernel sectors; they allow all four individual kernels to be large. They do not show that an arbitrary triple product has small squarefree kernel, or control the generic high-dual signed sum.


Independent mathematical cross-check: two separate reviewers and the coordinating reviewer verified the harmonic count, missing-label multiplicity, and all scale cutoffs. No claim of a full endpoint estimate.
