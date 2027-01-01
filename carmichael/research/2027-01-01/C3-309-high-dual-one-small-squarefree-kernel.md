# C3-309: High dual: any one small squarefree kernel by fractional-root spacing

January 1, 2027. Restricted unconditional signed-sector estimate for the exact high-dual transform of C3-307. This includes the ordinary-square sectors and, more generally, any one of the three radical kernels below a genuine power threshold. It uses the actual n=rk representations via a positive majorant, not a smooth divisor approximation. All three generic large-kernel distinct-squareclass modes remain open.

## 1. Setup and the exact a-sum

Retain the adjacent scales
    X=T²¹, A=T^(3−δ), B=T³, M=T^(4+δ/3),
    K≈M/A=T^(1+4δ/3), ρ=A/B≤1, 0≤δ≤.1.
Use the high dyadic Fourier block R≫B, R≲L=Bρ^(−1/3), n=rk≈N=RK, P=Nρ², and a≈A, k≈K. Fixed comparable changes to all ranges have no effect. C3-307 gives the leading stationary sum over u,v≈P with normalized amplitude B/P, exact action
    2√(rD)S−aS², D=1+a²k, S=√u+√v.
The integer terms of the action permit the exact chirp form
    −a(√n−S)²+C(a),   C(a)=2(√(rD)−a√n)S.                        (1)
The O(1) stationary expansion error per r,k,a is already negligible after summing; the present estimates concern selected terms of the leading expansion. Negative r are conjugate.

Fix actual r,k,u,v. Divide out B/P from the stationary amplitude, allowing the smooth normalized weight to be zero off the true stationary support. Its total variation as a varies across its dyadic interval is O(1), independently of the parameters. Indeed P_r=rD/B² is comparable to P and varies on the A scale. The explicit stationary point Q_*=√(rD)−aS, b_*=Q_*/√u, c_*=Q_*/√v has Q_*≈√(rD) on support, and A∂_a Q_*=O(√(rD)); the normalized b_*,c_* and stationary determinant ratios vary smoothly on the A scale. Extend by zero using the original smooth compact weight and an auxiliary smooth cutoff excluding Q_*≤c√(rD), where the stationary support is already empty. The extra amplitude phase e(r a/E_*) has A-scaled derivative O(RA/B²)≪1, since E_*=b_*c_*+a(b_*+c_*)≈B². These are direct checks of the explicit weight in C3-307, not an assertion of smoothness in n.

The correction in (1) is retained:
    √(rD)−a√n = r/(√(rD)+a√n).
It has magnitude O(R/(A√N)) and derivative O(R/(A²√N)); multiply by S≈√P to get |C(a)|+A|C'(a)|≪R/B. Thus including the correction in the amplitude costs total variation O(Q), Q=1+R/B≲ρ^(−1/3). Partial summation of the remaining linear a phase gives the following bound for the sum over a of any fixed leading stationary term:
    ≪ (B/P) Q min(A, ||β||^(-1)),     β=(√n−√u−√v)².             (2)
The usual geometric sum convention applies at integral β. Whenever the term has any supporting a, √n−√u−√v≈√N>0, by the stationary support condition Q_*≈√(rD) and the small relative finite-D correction. Hence this same lower bound holds for the triple n,u,v independently of a. Terms having no supporting a may simply be omitted.

The bound after the a summation in (2) is a positive majorant. We may group actual r,k by n using only the divisor bound X^ε, without treating the n weights as smooth. Conditions on squarefree kernels of n,u,v and the stationary-support triple may remain as masks before this nonnegative aggregation.

## 2. Uniform elementary fractional-root spacing and L²

Let σ be a squarefree positive integer, 1≤σ≲Y, with all heights polynomial in X. For fixed comparable positive ranges m,n≈Y and 0<ε≤1/4, we have
    #{m,n: ||√(n/σ)−√(m/σ)||≤ε} ≪_ε0 X^ε0 (Y+ε Y²).           (3)
Here ε0 denotes the exponent-loss parameter, unrelated to the window ε.

Proof: choose an integer ℓ with
    √n−√m = ℓ√σ+e, |e|≤ε√σ.
There are O(√(Y/σ)) possible nonzero ℓ, and swapping m,n permits ℓ>0. For ℓ=0 the number of pairs is O(Y(1+ε√(σY)))≪Y+εY², since σ≲Y. For ℓ>0 put
    d=n−m−ℓ²σ,   j=d²−4ℓ²σm.
Then d=2ℓ√(σm)+O(ε√(σY)), so |j|≪ε ℓ σY and |d|≪ℓ√(σY). The integer congruence d²≡j mod 4ℓ²σ is necessary and d,j determine m and n uniquely if integral.

For j≠0, the elementary prime-power square-root count gives at most X^ε0 sqrt(gcd(j,4ℓ²σ)) roots modulo 4ℓ²σ, including the absolute factor at 2. The d interval gives O(1+√(Y/σ)/ℓ)=O(√(Y/σ)/ℓ) lifts per root, as ℓ≲√(Y/σ). For J_ℓ=Cε ℓ σY, the nonzero j sum of the gcd square roots is bounded by
    Σ_{0<|j|≤J_ℓ} sqrt(gcd(j,4ℓ²σ))
       ≤ Σ_{d0|4ℓ²σ,d0≤J_ℓ} sqrt(d0)·O(J_ℓ/d0)
       ≪ X^ε0 J_ℓ.
There is no extra +1 here: the j are nonzero multiples of d0, so if J_ℓ<d0 there are no terms. Multiplying by the lift factor gives O(X^ε0 ε Y^(3/2)√σ) per ℓ, and summing ℓ costs at most O(X^ε0 ε Y²).

If j=0, then σm is a square, since d/(2ℓ) is a rational square root of that integer. With σ squarefree this forces m=σ z². There are O(√(Y/σ)) such m, and O(√(Y/σ)) choices of ℓ. The other integer n lies within O(ε√(σY)) of the integer σ(z+ℓ)². This contributes O((Y/σ)(1+ε√(σY)))≪Y+εY². This argument handles tiny ε and possible exact coincidences uniformly. Together these cases prove (3).

Put F_{Y,σ}(t)=Σ_{n≈Y} e(t√(n/σ)), with integer frequencies t. For frequency cutoff T_0≥1, Fejér completion gives
    Σ_{|t|≤T_0}|F_{Y,σ}(t)|² ≪_ε0 X^ε0 (T_0 Y+Y²).             (4)
For example dominate the finite square sum by twice a Fejér sum of length ≍2T_0, whose kernel is nonnegative and bounded by O(T_0 min(1,(T_0||x||)^(-2))). Using (3) on dyadic spacing windows up to a fixed positive width gives (4). The last fixed-width bin also follows trivially from Y², consistent with the same bound. Intervals of comparable Y and harmless constant factor changes in T_0 obey identical estimates.

For nonzero t the elementary second-derivative estimate on a range of positive n≈Y also gives
    |F_{Y,σ}(t)|≪ sqrt(|t|)Y^(1/4)σ^(-1/4)
                           +Y^(3/4)σ^(1/4)/sqrt(|t|).           (5)
Indeed the derivative of order two has magnitude ≍|t|/(√σ Y^(3/2)). These estimates do not assume independent fractional roots.

## 3. A small squarefree kernel in u or v

Write u=σ p² with σ squarefree, σ≤P, p a positive integer of order √(P/σ). For a window 0<η≤1/2, if ||β||≤η for a supporting triple, choose a nearest integer w≈N to β. Then
    |√n−√v−√w−p√σ|≪η/√N,
and therefore
    ||√(n/σ)−√(v/σ)−√(w/σ)||≪η/√(Nσ).                    (6)
For each n,v,w the integer p is unique (up to harmless small bounded scales); nearest w choices per original triple cost at most two. We may ignore the p interval in this upper bound. Thus a positive Fejér expansion of (6) with cutoff T_0≈√(Nσ)/η counts the near-β triples by
    C_σ(η)≪ T_0^(-1) Σ_{|t|≲T_0} |F_{N,σ}(t) F'_{N,σ}(t) F_{P,σ}(t)|,
where n and w may occupy different comparable N intervals; real signs do not affect absolute values.

The zero mode contributes O(η N^(3/2) P/√σ). For nonzero t, combine the two N-range L² bounds (4) and the P-range supremum from (5). This gives
    C_σ(η)≪_ε0 X^ε0 [
       η N^(3/2) P/√σ
       +(N+η N^(3/2)/√σ)(N^(1/4)P^(1/4)η^(-1/2)+P^(3/4)σ^(1/4))].             (7)
In (5), sqrt(T_0)P^(1/4)σ^(-1/4)=N^(1/4)P^(1/4)η^(-1/2). This is why no σ cost appears in that term.

Denote the sum of min(A,||β||^(-1)) over the selected n,v,p triples of this kernel by W_σ. Use the ordinary dyadic near-integer majorant with windows η_j≈2^j/A up to 1/2 and coefficients O(1/η_j); the last full-width bin can be included by the same near-count with a fixed width. Applying (7) gives, absorbing the number of dyadic bins into X^ε0,
    W_σ ≪_ε0 X^ε0 [
       N^(3/2)P/√σ
       +A^(3/2) N^(5/4) P^(1/4)
       +A N P^(3/4) σ^(1/4)
       +√A N^(7/4)P^(1/4)/√σ
       +N^(3/2)P^(3/4)/σ^(1/4)].                             (8)
For clarity the third and fifth terms come from the second-derivative λ^(-1/2) term in (5), not a conjectural equidistribution. The v-kernel sector is symmetric.

## 4. A small squarefree kernel in n

Write n=σ t² with σ≤N squarefree, and use a different letter for the Fourier frequency than the integer t. Now (2) near ||β||≤η with w≈N implies
    ||√(u/σ)+√(v/σ)+√(w/σ)||≪η/√(Nσ),
with integer t unique. Apply (4) to the two P ranges and (5) to the N range to obtain
    C_σ(η) ≪_ε0 X^ε0 [
       η P²√N/√σ
       +(P+η P²/√(Nσ))(√N η^(-1/2)+N^(3/4)σ^(1/4))].
The same dyadic weighted summation gives
    W_σ^{(n)} ≪_ε0 X^ε0 [
       P²√N/√σ
       +P√N A^(3/2)
       +A P N^(3/4)σ^(1/4)
       +P²√A/√σ
       +P² N^(1/4)/σ^(1/4)].                                (9)
This uses the actual n=rk only after the fixed-k,r a bound: the divisor multiplicity is absorbed in X^ε0 in the positive aggregation, so no distribution of divisors of square n is assumed.

## 5. Sum the kernels and normalize to the endpoint

Choose
    D_* = c √K ρ^(5/3) ≈ T^(1/2−δ),
where c is a fixed positive constant and integer floors are harmless. In adjacent boxes D_*≪P,N. Sum (8) over squarefree σ≤D_*, bounding by all positive integers up to D_*. The five summation factors are respectively O(√D_*), O(D_*), O(D_*^(5/4)), O(√D_*), O(D_*^(3/4)). Compare the resulting weighted sum to A N P. The ratios in (8) before summing σ are
    √N/(A√σ),    sqrt(A/N)ρ^(-3/2),    (σ/P)^(1/4),
    A^(-1/2)ρ^(-3/2)/√σ,    N^(1/4)/(A√ρ σ^(1/4)).
For R≫B, N≥c BK and N≲BKρ^(-1/3). The second after summing σ is bounded by
    D_* /(√K ρ) ≲ ρ^(2/3)
by definition of D_*. The first, third, fourth, fifth after summation are at most, in the explicit T scales, respectively
    T^(−3/4+4δ/3),
    T^(−3/8−13δ/12),
    T^(−5/4+3δ/2),
    T^(−13/8+7δ/6)
up to constants, all power-smaller than ρ^(2/3) for 0≤δ≤.1. Only the second term can saturate the desired ratio.

For (9), the corresponding ratios before summing σ are
    ρ²√N/(A√σ),    sqrt(A/N),    (σ/N)^(1/4),
    ρ²/(√A√σ),    ρ² N^(1/4)/(A σ^(1/4)).
They are termwise smaller than or equal to the preceding five ratios since ρ≤1, P=Nρ². Consequently either kernel choice, summed σ≤D_*, satisfies
    Σ W_σ ≪_ε0 X^ε0 A N P ρ^(2/3).

Multiply this bound by Q≲ρ^(-1/3) in (2), the normalized stationary amplitude B/P, and the original Fejér coefficient O(1/L). The contribution of any one of n,u,v having squarefree kernel ≤D_* in the high block is therefore
    ≪_ε0 X^ε0 (B/P)(1/L) A N P ρ^(1/3)
     ≪_ε0 X^ε0 M B ρ^(1/3),
since N=RK, R≲L, AK≈M. Dyadic blocks and finite union of the three choices cost only X^ε0. Because the estimate was an absolute majorant after a summation, further masks independent of a can be inserted in this sector, and overlaps with the prior squareclass-coincidence sectors can be handled by inclusion-exclusion without losing a signed bound.

At ρ=1 this already proves the entire one-kernel sector up to T^(1/2) at endpoint scale; elementary square cases are included as σ=1. At positive δ the stated threshold is T^(1/2−δ).

## 6. Extra absolute product-square sector

One can also remove the case n u v is a perfect square, even if none of the individual squarefree kernels is small and they are pairwise distinct. Their squarefree parts must be of the form αβ, αγ, βγ with α,β,γ pairwise coprime squarefree (each prime occurs in exactly two or zero kernels). The number of n≈N,u,v≈P in this sector is bounded by
    Σ_{α,β,γ} sqrt(N/(αβ)) sqrt(P/(αγ)) sqrt(P/(βγ))
       ≪_ε0 X^ε0 P√N
by the three harmonic sums; variables with no possible positive square contribute zero. The absolute sum over a and actual r,k representations, with normalized B/P and 1/L weights, is consequently
    ≪_ε0 X^ε0 A B√N/L ≪_ε0 X^ε0 M Bρ^(1/3).
No signed estimate is needed for this dependent-squareclass subspace.

## 7. Scope

This note controls the high-dual contribution when at least one radial squarefree kernel is ≤D_* or when the product n u v is a square. It is separate from the earlier pairwise squareclass-coincidence estimate; overlapping sectors can be removed by the positive a-completed majorant for small kernels and the absolute product-square count. Low Fourier blocks are the domain of the prior separate estimates. It does not control three generic large, distinct, independent squareclasses; no global C3 upper exponent is obtained here. All derivatives and near-integer bounds were for the unfiltered smooth positive Fejér setup, not arbitrary unsmooth masks.

## Independent audit

The harmonic reviewer independently passed the uniform fractional-root spacing proof, zero and nonzero integer norm branches, exact varying-a amplitude and correction, both small-kernel orientations, all dyadic and adjacent scale exponents, and the absolute product-square count. The coordinator independently checked those arguments. The estimate is a nonnegative majorant after summation in a, so it permits fixed radial masks, but not arbitrary a-dependent restrictions. It does not control the generic all-large independent-squareclass contribution or give a new global exponent.